#!/usr/bin/env python3
"""
Query the brain-index. Returns ranked file paths with snippets.

Usage:
    python query.py "your question" --top-k 20
    python query.py "your question" --no-dense      # BM25 only
    python query.py "your question" --no-sparse     # vector only
    python query.py --check-freshness               # verify index is current
"""

import fnmatch
import json
import hashlib
import math
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from collections import Counter

import yaml
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

with open(SCRIPT_DIR / "config.yaml") as f:
    cfg = yaml.safe_load(f)

DATA_DIR = Path(os.path.expanduser(cfg["index"]["data_dir"]))
CHUNKS_PATH = DATA_DIR / "chunks.jsonl"
VECTORS_PATH = DATA_DIR / "vectors.npy"
META_PATH = DATA_DIR / "meta.json"
MANIFEST_PATH = DATA_DIR / "manifest.json"


def load_index():
    """Load chunks and vectors from disk."""
    if not CHUNKS_PATH.exists() or not VECTORS_PATH.exists():
        sys.exit("ERROR: No index found. Run 'python index.py --force' first.")

    chunks = []
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                chunks.append(json.loads(line))

    vectors = np.load(str(VECTORS_PATH)).astype(np.float32)
    return chunks, vectors


def check_corpus_manifest(root: Path, manifest_path: Path,
                          exclude_dirs: set,
                          exclude_patterns: list = None) -> tuple[bool, str]:
    """Compare all live indexable Markdown hashes with the saved manifest."""
    if not manifest_path.is_file():
        return False, "index manifest missing"
    with open(manifest_path) as f:
        manifest = json.load(f)

    current = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if name not in exclude_dirs]
        for filename in sorted(filenames):
            if filename.startswith(".") or Path(filename).suffix.lower() != ".md":
                continue
            path = Path(dirpath) / filename
            relative = path.relative_to(root).as_posix()
            if any(fnmatch.fnmatch(filename, pat) or fnmatch.fnmatch(relative, pat)
                   for pat in (exclude_patterns or ())):
                continue
            current[relative] = hashlib.md5(path.read_bytes()).hexdigest()

    expected = {
        relative: details.get("hash") if isinstance(details, dict) else None
        for relative, details in manifest.items()
    }
    new = set(current) - set(expected)
    deleted = set(expected) - set(current)
    changed = {path for path in current.keys() & expected.keys()
               if current[path] != expected[path]}
    if new or changed or deleted:
        return False, ("live corpus differs from manifest "
                       f"(new={len(new)}, changed={len(changed)}, "
                       f"deleted={len(deleted)})")
    return True, "live corpus matches manifest"


def load_embedder():
    """Lazy-load the embedding model (in-process fallback)."""
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(cfg["embedding"]["model"],
                                device=cfg["embedding"]["device"])
    return model


# --- Warm daemon integration ---
# The brain-embed daemon keeps the embedding model loaded (127.0.0.1:8099),
# so queries skip the ~11s cold model load. If the daemon is down, we fall
# back to in-process loading (same behavior as before). Indexing (index.py)
# uses the daemon too, with its own in-process fallback.
_EMBED_DAEMON_URL = "http://127.0.0.1:8099/embed"
_DAEMON_DEAD = False


def _daemon_embed(texts, is_query):
    """Try the warm daemon; returns list of vectors or None on failure."""
    global _DAEMON_DEAD
    if _DAEMON_DEAD:
        return None
    try:
        import urllib.request

        payload = json.dumps({"texts": texts, "query": is_query}).encode("utf-8")
        req = urllib.request.Request(
            _EMBED_DAEMON_URL, data=payload,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["embeddings"]
    except Exception:
        # Daemon unreachable once -> don't hammer it every query
        _DAEMON_DEAD = True
        return None


def embed_query(query: str):
    """Embed a query via the warm daemon, falling back to in-process."""
    vecs = _daemon_embed([query], is_query=True)
    if vecs is not None:
        import numpy as _np
        v = _np.array(vecs[0], dtype=_np.float32)
        n = _np.linalg.norm(v)
        return v / n if n > 0 else v
    model = load_embedder()
    return model.encode_query(query, normalize_embeddings=True)


def dense_search(query: str, model, chunks: list, vectors: np.ndarray,
                 top_k: int) -> list:
    """Semantic (vector) search."""
    q_vec = embed_query(query)
    scores = np.dot(vectors, q_vec)
    top_idx = np.argsort(scores)[-top_k:][::-1]
    results = []
    for idx in top_idx:
        if scores[idx] > 0:
            results.append({
                "file": chunks[idx]["file"],
                "chunk_id": chunks[idx]["chunk_id"],
                "score": float(scores[idx]),
                "snippet": chunks[idx]["text"][:cfg["search"]["snippet_chars"]],
                "title": chunks[idx].get("title", ""),
                "domain": chunks[idx].get("domain", ""),
                "tags": chunks[idx].get("tags", []),
            })
    return results


# --- Inline BM25 implementation (no external deps) ---

_WORD = re.compile(r"[a-z0-9]+")

def tokenize(text: str) -> list:
    """Lowercase word tokens; punctuation and Markdown marks separate words."""
    return _WORD.findall(text.lower())


class BM25:
    """Inverted-postings BM25 implementation. k1=1.5, b=0.75 default."""

    def __init__(self, corpus: list, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.n = len(corpus)
        self.doc_len = [len(doc) for doc in corpus]
        self.avgdl = sum(self.doc_len) / max(self.n, 1)
        self.df = Counter()
        self.postings = {}
        for i, doc in enumerate(corpus):
            counts = Counter(doc)
            for term, tf in counts.items():
                self.df[term] += 1
                self.postings.setdefault(term, []).append((i, tf))

    def _idf(self, term: str) -> float:
        df = self.df.get(term, 0)
        if df == 0:
            return 0.0
        return math.log((self.n - df + 0.5) / (df + 0.5) + 1.0)

    def score(self, query_tokens: list) -> np.ndarray:
        scores = np.zeros(self.n)
        for term in query_tokens:
            idf = self._idf(term)
            if idf == 0:
                continue
            for i, tf in self.postings.get(term, ()):
                doc_len_norm = 1.0 - self.b + self.b * (self.doc_len[i] / self.avgdl)
                scores[i] += idf * (tf * (self.k1 + 1)) / (tf + self.k1 * doc_len_norm)
        return scores

# --- Zero-reembed metadata breadcrumbs ([File | Title | Section]) ---

_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
_BREADCRUMB_CACHE = None  # (chunks list, dict[chunk_id -> breadcrumb_text])


def _extract_heading_offsets(root: Path, rel_paths: set) -> dict:
    """For each markdown file on disk, return (h1_title, body, [(char_offset, trail), ...])."""
    out = {}
    for rel in rel_paths:
        path = root / rel
        if not path.is_file():
            out[rel] = ("", "", [])
            continue
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            out[rel] = ("", "", [])
            continue
        body = (raw.split("---", 2)[2].strip()
                if raw.startswith("---") and raw.count("---") >= 2 else raw)
        h1 = ""
        stack = []
        offsets = []
        pos = 0
        for line in body.splitlines(keepends=True):
            m = _HEADING_RE.match(line.strip())
            if m:
                lvl = len(m.group(1))
                htxt = m.group(2).strip()
                if lvl == 1 and not h1:
                    h1 = htxt
                stack = [(l, h) for l, h in stack if l < lvl]
                stack.append((lvl, htxt))
                offsets.append((pos, " > ".join(h for _, h in stack)))
            pos += len(line)
        out[rel] = (h1, body, offsets)
    return out


def _breadcrumb_map(chunks: list, root: Path) -> dict:
    """Build chunk_id -> '[File | Title | Section]\\n<text>' once per loaded chunks list."""
    global _BREADCRUMB_CACHE
    if _BREADCRUMB_CACHE is not None and _BREADCRUMB_CACHE[0] is chunks:
        return _BREADCRUMB_CACHE[1]
    hmap = _extract_heading_offsets(root, {c["file"] for c in chunks})
    out = {}
    for c in chunks:
        rel = c["file"]
        h1, body, offsets = hmap.get(rel, ("", "", []))
        title = str(c.get("title") or h1 or "").strip()
        trail = ""
        if body and offsets:
            anchor = c["text"][:80]
            pos = body.find(anchor) if anchor else -1
            if pos >= 0:
                for off, tr in offsets:
                    if off <= pos:
                        trail = tr
                    else:
                        break
        parts = [f"File: {rel}"]
        if title:
            parts.append(f"Title: {title}")
        if trail:
            parts.append(f"Section: {trail}")
        out[c["chunk_id"]] = "[" + " | ".join(parts) + "]\n" + c["text"]
    _BREADCRUMB_CACHE = (chunks, out)
    return out


_BM25_BUILT = None  # (chunks list, its BM25): one build per loaded index


def _bm25_for(chunks: list) -> BM25:
    """Return the keyword statistics for this chunk list, building them once."""
    global _BM25_BUILT
    if _BM25_BUILT is None or _BM25_BUILT[0] is not chunks:
        if cfg.get("fusion", {}).get("breadcrumbs", False):
            bc = _breadcrumb_map(chunks, REPO_ROOT)
            corpus = [tokenize(bc.get(c["chunk_id"], c["text"])) for c in chunks]
        else:
            corpus = [tokenize(c["text"]) for c in chunks]
        _BM25_BUILT = (chunks, BM25(corpus, k1=cfg["bm25"]["k1"], b=cfg["bm25"]["b"]))
    return _BM25_BUILT[1]


def sparse_search(query: str, chunks: list, top_k: int) -> list:
    """BM25 keyword search using inline implementation."""
    bm25 = _bm25_for(chunks)
    tokenized = tokenize(query)
    scores = bm25.score(tokenized)

    # Normalize to [0,1] for display
    if scores.max() > 0:
        scores = scores / scores.max()

    top_idx = np.argsort(scores)[-top_k:][::-1]
    results = []
    for idx in top_idx:
        if scores[idx] > 0:
            results.append({
                "file": chunks[idx]["file"],
                "chunk_id": chunks[idx]["chunk_id"],
                "score": float(scores[idx]),
                "snippet": chunks[idx]["text"][:cfg["search"]["snippet_chars"]],
                "title": chunks[idx].get("title", ""),
                "domain": chunks[idx].get("domain", ""),
                "tags": chunks[idx].get("tags", []),
            })
    return results


def deduplicate_files(results: list, top_k: int = 20) -> list:
    """Preserve rank order while returning at most one chunk per file."""
    unique = []
    seen = set()
    for result in results:
        path = result["file"]
        if path in seen:
            continue
        seen.add(path)
        unique.append(result)
        if len(unique) == top_k:
            break
    return unique


def fuse_chunks(dense_results: list, sparse_results: list, k: int = 60) -> list:
    """Reciprocal Rank Fusion of dense + sparse results, best chunk first."""
    scores = {}
    info = {}

    for rank, r in enumerate(dense_results):
        cid = r["chunk_id"]
        scores[cid] = scores.get(cid, 0) + 1.0 / (k + rank + 1)
        info[cid] = r

    for rank, r in enumerate(sparse_results):
        cid = r["chunk_id"]
        scores[cid] = scores.get(cid, 0) + 1.0 / (k + rank + 1)
        info[cid] = r

    ranked = []
    for cid in sorted(scores, key=lambda x: scores[x], reverse=True):
        result = dict(info[cid])
        result["rrf_score"] = round(scores[cid], 4)
        ranked.append(result)
    return ranked


# --- Reranker (stage 2) ---
# The warm daemon also keeps the reranker loaded. It scores each of the
# first candidates against the question on the candidate's full chunk text.
# Without an answer from the daemon the fused order is returned unchanged.

def _daemon_rerank(query: str, texts: list):
    """Score (query, text) pairs with the daemon's reranker; None on failure."""
    try:
        import urllib.request

        payload = json.dumps({"query": query, "texts": texts}).encode("utf-8")
        req = urllib.request.Request(
            _EMBED_DAEMON_URL.rsplit("/", 1)[0] + "/rerank", data=payload,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            scores = json.loads(resp.read().decode("utf-8"))["scores"]
            if not isinstance(scores, list) or len(scores) != len(texts):
                return None
            if not all(type(s) in (int, float) and math.isfinite(s) for s in scores):
                return None
            return scores
    except Exception:
        return None


_TEXT_BUILT = None  # (chunks list, chunk_id -> full text): one build per loaded index


def _full_text(chunks: list) -> dict:
    """Return the chunk_id -> full text lookup for this chunk list, building it once."""
    global _TEXT_BUILT
    if _TEXT_BUILT is None or _TEXT_BUILT[0] is not chunks:
        _TEXT_BUILT = (chunks, {c["chunk_id"]: c["text"] for c in chunks})
    return _TEXT_BUILT[1]



# --- Convex score fusion + margin-gated single-call listwise reranking ---

_DECISIONS_URL = "https://generativelanguage.googleapis.com/v1beta/decisions"
_DEFAULT_DECISION_MODEL = "gemini-decision-2"
LAST_RERANK_USAGE = {"tokens": 0, "mode": "none", "model": ""}


def _resolve_google_api_key() -> str:
    """Return GOOGLE_API_KEY/GEMINI_API_KEY from env or active HERMES_HOME .env."""
    key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY") or ""
    if key:
        return key.strip()
    hermes_home = os.environ.get("HERMES_HOME")
    if hermes_home:
        env_path = Path(hermes_home) / ".env"
        if env_path.is_file():
            try:
                for line in env_path.read_text(encoding="utf-8", errors="replace").splitlines():
                    line = line.strip()
                    if line.startswith(("GOOGLE_API_KEY=", "GEMINI_API_KEY=")):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val
            except OSError:
                pass
    return ""


def fuse_convex(dense_results: list, sparse_results: list, alpha: float = 0.65) -> list:
    """Convex combination of min-max normalized dense + sparse scores, best chunk first."""
    d_raw = {r["chunk_id"]: float(r.get("score", 0.0)) for r in dense_results}
    s_raw = {r["chunk_id"]: float(r.get("score", 0.0)) for r in sparse_results}
    info = {}
    for r in sparse_results:
        info[r["chunk_id"]] = r
    for r in dense_results:
        info[r["chunk_id"]] = r

    d_vals = [v for v in d_raw.values() if v > 0]
    d_lo, d_hi = (min(d_vals), max(d_vals)) if d_vals else (0.0, 0.0)
    s_hi = max(s_raw.values()) if s_raw else 0.0

    scores = {}
    for cid in info:
        dv = d_raw.get(cid, 0.0)
        dn = ((dv - d_lo) / max(d_hi - d_lo, 1e-6)) if (dv > 0 and d_hi > d_lo) else (1.0 if dv > 0 else 0.0)
        sv = s_raw.get(cid, 0.0)
        sn = (sv / s_hi) if (sv > 0 and s_hi > 0) else 0.0
        scores[cid] = alpha * dn + (1.0 - alpha) * sn

    ranked = []
    for cid in sorted(scores, key=lambda x: scores[x], reverse=True):
        result = dict(info[cid])
        result["fused_score"] = round(scores[cid], 6)
        result["rrf_score"] = round(scores[cid], 4)
        ranked.append(result)
    return ranked


def _gemini_listwise_noul(query: str, texts: list, model: str = _DEFAULT_DECISION_MODEL,
                          max_chars: int = 1700):
    """Single-call listwise noul reranking over <=25 candidate passages.

    Return scores or None, plus known input tokens even for an unusable reply.
    """
    url = os.environ.get("SUGGI_VPS_DB_DECISIONS_URL") or _DECISIONS_URL
    # A configured helper owns authentication; never send it a caller credential.
    key = _resolve_google_api_key() if url == _DECISIONS_URL else ""
    if not texts or (not key and url == _DECISIONS_URL):
        return None, 0
    import random
    import time
    import urllib.error
    import urllib.request

    blocks = []
    questions = {}
    n = len(texts)
    for i, txt in enumerate(texts, 1):
        tag = f"D{i:02d}"
        blocks.append(f"=== {tag} ===\n{txt[:max_chars]}")
        questions[tag] = {
            "type": "noul",
            "instructions": (
                f"Comparing all candidates D01-D{n:02d}, is {tag} the exact primary target "
                f"document that directly answers: {query}"
            )[:2000],
            "criteria": {
                "true_description": f"Yes, {tag} is the direct primary target document/section for this question.",
                "false_description": f"No, {tag} is unrelated or a weaker/wrong sibling compared to another candidate.",
            },
        }
    doc = f"User question: {query}\n\n" + "\n\n".join(blocks)
    body = json.dumps({"model": model, "input": doc, "questions": questions}).encode("utf-8")
    for attempt in range(4):
        req = urllib.request.Request(
            url, data=body,
            headers={"Content-Type": "application/json", **({"x-goog-api-key": key} if key else {})},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if not isinstance(data, dict):
                return None, 0
            usage = data.get("usage") or {}
            tokens = usage.get("total_input_tokens") or usage.get("total_tokens") or 0
            if type(tokens) is not int or tokens < 0:
                tokens = 0
            answers = data.get("answers")
            if not isinstance(answers, dict) or answers.keys() != questions.keys():
                return None, tokens
            scores = []
            for tag in questions:
                answer = answers[tag]
                if not isinstance(answer, dict) or answer.get("type") != "noul":
                    return None, tokens
                score = answer.get("noul")
                if type(score) not in (int, float) or not 0 <= score <= 1:
                    return None, tokens
                scores.append(float(score))
            return scores, tokens
        except (ValueError, AttributeError):
            return None, 0
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(0.5 * (2 ** attempt) + random.random() * 0.3)
                continue
            return None, 0
        except Exception:
            if attempt < 3:
                time.sleep(0.5 * (2 ** attempt))
                continue
            return None, 0
    return None, 0


def rerank(query: str, ranked: list, chunks: list) -> list:
    """Reorder the first reranker.top_k candidates by reranker score.

    When reranker.provider is 'gemini-decision', applies margin-gated single-call
    listwise noul reranking over unique-file breadcrumb passages with a 0.75/0.25
    blend, falling back cleanly to the local daemon reranker or fused order.
    """
    global LAST_RERANK_USAGE
    LAST_RERANK_USAGE = {"tokens": 0, "mode": "none", "model": ""}
    rc = cfg.get("reranker", {})
    if not ranked or not rc.get("enabled", False):
        return ranked
    provider = rc.get("provider", "daemon")
    depth = rc.get("top_k", 20 if provider == "gemini-decision" else 25)

    if provider == "gemini-decision":
        head = deduplicate_files(ranked, top_k=depth)
        head_files = {r["file"] for r in head}
        tail = [r for r in ranked if r["file"] not in head_files]
        margin = float(rc.get("margin_threshold", 0.08))
        fused_vals = [float(r.get("fused_score", r.get("rrf_score", r.get("score", 0.0)))) for r in head]
        gap = (fused_vals[0] - fused_vals[1]) if len(fused_vals) >= 2 else 999.0
        if gap >= margin:
            LAST_RERANK_USAGE = {"tokens": 0, "mode": "gated_local", "model": ""}
            return [dict(r, rerank_score=round(fv, 4), rerank_mode="gated_local")
                    for r, fv in zip(head, fused_vals)] + tail

        bc = _breadcrumb_map(chunks, REPO_ROOT) if cfg.get("fusion", {}).get("breadcrumbs", True) else _full_text(chunks)
        texts = [bc.get(r["chunk_id"], r.get("snippet", "")) for r in head]
        model = rc.get("model", _DEFAULT_DECISION_MODEL)
        max_chars = int(rc.get("max_chars_per_doc", 1700))
        scores, tokens = _gemini_listwise_noul(query, texts, model=model, max_chars=max_chars)
        if scores is not None and len(scores) == len(head):
            LAST_RERANK_USAGE = {"tokens": tokens, "mode": "gemini_decision_listwise", "model": model}
            w = float(rc.get("blend_weight", 0.75))
            d_lo, d_hi = min(scores), max(scores)
            f_lo, f_hi = min(fused_vals), max(fused_vals)
            out = []
            for r, ds, fv in zip(head, scores, fused_vals):
                dn = (ds - d_lo) / max(d_hi - d_lo, 1e-6) if d_hi > d_lo else ds
                fn_ = (fv - f_lo) / max(f_hi - f_lo, 1e-6) if f_hi > f_lo else 1.0
                out.append(dict(r, rerank_score=round(w * dn + (1.0 - w) * fn_, 4),
                                decision_score=round(ds, 4), rerank_mode="gemini_decision_listwise"))
            out.sort(key=lambda r: (r["rerank_score"], r.get("fused_score", 0.0)), reverse=True)
            return out + tail

        # Graceful fallback: local daemon reranker -> convex fused order
        d_scores = _daemon_rerank(query, texts)
        if d_scores is not None and len(d_scores) == len(head):
            LAST_RERANK_USAGE = {"tokens": tokens, "mode": "daemon_fallback", "model": model if tokens else "local"}
            out = [dict(r, rerank_score=float(s), rerank_mode="daemon_fallback")
                   for r, s in zip(head, d_scores)]
            out.sort(key=lambda r: r["rerank_score"], reverse=True)
            return out + tail
        LAST_RERANK_USAGE = {"tokens": tokens, "mode": "fused_fallback", "model": model if tokens else ""}
        return [dict(r, rerank_score=round(fv, 4), rerank_mode="fused_fallback")
                for r, fv in zip(head, fused_vals)] + tail

    # Legacy daemon path (preserves exact behavior for unit tests and daemon-only configs)
    head, tail = ranked[:depth], ranked[depth:]
    text = _full_text(chunks)
    scores = _daemon_rerank(
        query, [text.get(r["chunk_id"], r.get("snippet", "")) for r in head])
    if scores is None or len(scores) != len(head):
        print("reranker unavailable: results are in fused order", file=sys.stderr)
        return ranked
    LAST_RERANK_USAGE = {"tokens": 0, "mode": "daemon", "model": "local"}
    head = [dict(r, rerank_score=float(s)) for r, s in zip(head, scores)]
    head.sort(key=lambda r: r["rerank_score"], reverse=True)
    return head + tail



def hybrid_search(query: str, chunks: list, vectors: np.ndarray, top_k: int = 20) -> list:
    """Full-corpus hybrid retrieval: exact convex score fusion (dense + breadcrumb BM25),
    then margin-gated single-call listwise reranking."""
    fc = cfg.get("fusion", {})
    alpha = float(fc.get("alpha", 0.65))
    pool_k = max(top_k, int(fc.get("pool_k", 50)))
    q_vec = embed_query(query)
    d_scores = np.dot(vectors, q_vec)
    bm25 = _bm25_for(chunks)
    s_scores = bm25.score(tokenize(query))

    d_pos = d_scores[d_scores > 0]
    if len(d_pos):
        d_lo, d_hi = float(d_pos.min()), float(d_pos.max())
        d_norm = np.clip((d_scores - d_lo) / max(d_hi - d_lo, 1e-6), 0.0, 1.0)
    else:
        d_norm = np.zeros_like(d_scores, dtype=np.float32)
    s_hi = float(s_scores.max()) if len(s_scores) else 0.0
    s_norm = (s_scores / s_hi) if s_hi > 0 else np.zeros_like(s_scores, dtype=np.float32)

    comb = alpha * d_norm + (1.0 - alpha) * s_norm
    top_idx = np.argsort(comb)[-pool_k:][::-1]
    snippet_chars = cfg["search"]["snippet_chars"]
    ranked = []
    for idx in top_idx:
        i = int(idx)
        if comb[i] <= 0:
            continue
        c = chunks[i]
        ranked.append({
            "file": c["file"],
            "chunk_id": c["chunk_id"],
            "score": float(comb[i]),
            "fused_score": float(comb[i]),
            "rrf_score": round(float(comb[i]), 4),
            "snippet": c["text"][:snippet_chars],
            "title": c.get("title", ""),
            "domain": c.get("domain", ""),
            "tags": c.get("tags", []),
        })
    return deduplicate_files(rerank(query, ranked, chunks), top_k=top_k)


def combine(query: str, dense_results: list, sparse_results: list,
            chunks: list, top_k: int) -> list:
    """Fuse both result lists, rerank the first candidates, return one result per file."""
    if dense_results and sparse_results:
        fc = cfg.get("fusion", {})
        if fc.get("mode") == "convex" and cfg.get("reranker", {}).get("provider") == "gemini-decision":
            ranked = fuse_convex(dense_results, sparse_results, alpha=float(fc.get("alpha", 0.65)))
        else:
            ranked = fuse_chunks(dense_results, sparse_results, k=cfg["rrf"]["k"])
    else:
        ranked = dense_results or sparse_results
    return deduplicate_files(rerank(query, ranked, chunks), top_k=top_k)


def _nonnegative_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _valid_timestamp(value) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None


def _valid_git_sha(value) -> bool:
    return (isinstance(value, str) and len(value) == 40
            and all(char in "0123456789abcdef" for char in value.lower()))


def metadata_matches_config(meta: dict, config: dict) -> bool:
    """Return whether stored build-sensitive metadata matches config."""
    try:
        model_matches = meta["model"] == config["embedding"]["model"]
        dim_matches = meta["dim"] == config["embedding"]["dim"]
    except (KeyError, TypeError):
        return False
    if not model_matches or not dim_matches:
        return False
    return meta.get("chunking") == config.get("chunking", {})


def validate_index_state(root: Path, data_dir: Path, config: dict,
                         check_head: bool = True,
                         check_corpus: bool = True) -> tuple[bool, str]:
    """Validate artifacts, schemas, build config, corpus, and optional HEAD."""
    import subprocess

    heartbeat_path = data_dir / "heartbeat.json"
    chunks_path = data_dir / "chunks.jsonl"
    vectors_path = data_dir / "vectors.npy"
    meta_path = data_dir / "meta.json"
    manifest_path = data_dir / "manifest.json"
    if not heartbeat_path.is_file():
        return False, "NO INDEX -- run 'python index.py --force' first"

    required_paths = (chunks_path, vectors_path, meta_path, manifest_path)
    missing_data = [path.name for path in required_paths if not path.is_file()]
    if missing_data:
        return False, "STALE -- index data missing: " + ", ".join(missing_data)

    try:
        with open(heartbeat_path) as f:
            heartbeat = json.load(f)
        with open(meta_path) as f:
            meta = json.load(f)
        with open(manifest_path) as f:
            manifest = json.load(f)
    except (OSError, ValueError) as exc:
        return False, f"UNVERIFIED -- unreadable index metadata: {exc}"
    if not isinstance(heartbeat, dict) or not isinstance(meta, dict):
        return False, "UNVERIFIED -- index metadata must be JSON objects"
    if not isinstance(manifest, dict):
        return False, "UNVERIFIED -- index manifest must be a JSON object"

    heartbeat_fields = {
        "schema_version", "last_run_utc", "status", "built_at_head",
        "count", "files", "model",
    }
    missing = sorted(heartbeat_fields - heartbeat.keys())
    if missing:
        return False, "UNVERIFIED -- heartbeat missing: " + ", ".join(missing)
    heartbeat_types_ok = (
        _nonnegative_int(heartbeat["schema_version"])
        and heartbeat["schema_version"] == 1
        and heartbeat["status"] == "ok"
        and _valid_timestamp(heartbeat["last_run_utc"])
        and _valid_git_sha(heartbeat["built_at_head"])
        and _nonnegative_int(heartbeat["count"])
        and _nonnegative_int(heartbeat["files"])
        and isinstance(heartbeat["model"], str)
        and bool(heartbeat["model"])
    )
    if not heartbeat_types_ok:
        return False, "UNVERIFIED -- heartbeat schema, status, or types invalid"

    meta_fields = {
        "format_version", "model", "dim", "count", "files", "built_at",
        "mode", "chunking",
    }
    missing = sorted(meta_fields - meta.keys())
    if missing:
        return False, "UNVERIFIED -- index metadata missing: " + ", ".join(missing)
    meta_types_ok = (
        _nonnegative_int(meta["format_version"])
        and meta["format_version"] == 1
        and isinstance(meta["model"], str) and bool(meta["model"])
        and _nonnegative_int(meta["dim"]) and meta["dim"] > 0
        and _nonnegative_int(meta["count"])
        and _nonnegative_int(meta["files"])
        and _valid_timestamp(meta["built_at"])
        and meta["mode"] in {"full", "incremental"}
        and isinstance(meta["chunking"], dict)
    )
    if not meta_types_ok:
        return False, "UNVERIFIED -- index metadata schema or types invalid"
    if not metadata_matches_config(meta, config):
        return False, "STALE -- index metadata and build config disagree"
    if heartbeat["model"] != meta["model"]:
        return False, "STALE -- heartbeat and index model disagree"
    if (heartbeat["count"] != meta["count"]
            or heartbeat["files"] != meta["files"]):
        return False, "STALE -- heartbeat and index metadata disagree"
    if len(manifest) != meta["files"]:
        return False, "STALE -- manifest and index file count disagree"

    try:
        chunk_count = 0
        chunk_files = set()
        with open(chunks_path, encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                chunk = json.loads(line)
                chunk_count += 1
                chunk_files.add(chunk["file"])
        vectors = np.load(str(vectors_path), mmap_mode="r", allow_pickle=False)
    except (OSError, ValueError, KeyError) as exc:
        return False, f"UNVERIFIED -- unreadable index data: {exc}"
    if chunk_count != meta["count"]:
        return False, "STALE -- chunks and index metadata disagree"
    if not chunk_files.issubset(manifest):
        return False, "STALE -- chunk files are absent from manifest"
    if vectors.shape != (meta["count"], meta["dim"]):
        return False, "STALE -- vector shape and index metadata disagree"
    if vectors.dtype != np.dtype(np.float16):
        return False, "STALE -- vector dtype is not float16"

    if check_corpus:
        corpus_ok, corpus_message = check_corpus_manifest(
            root, manifest_path, set(config["index"]["exclude_dirs"]),
            config["index"].get("exclude_patterns", []))
        if not corpus_ok:
            return False, "STALE -- " + corpus_message

    if check_head:
        try:
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=str(root), text=True
            ).strip()
        except Exception:
            return False, "UNVERIFIED -- git HEAD unavailable"
        if heartbeat["built_at_head"] != head:
            return False, (f"STALE -- index at {heartbeat['built_at_head'][:8]}, "
                           f"HEAD at {head[:8]}")

    return True, (f"OK -- {meta['count']} chunks, "
                  f"built {heartbeat['last_run_utc'][:19]}")


def check_freshness():
    """Return whether the complete index state matches the repository."""
    return validate_index_state(REPO_ROOT, DATA_DIR, cfg, check_head=True)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", help="Search query")
    ap.add_argument("--top-k", type=int, default=cfg["search"]["top_k"])
    ap.add_argument("--no-dense", action="store_true",
                    help="Disable semantic search (BM25 only)")
    ap.add_argument("--no-sparse", action="store_true",
                    help="Disable keyword search (vector only)")
    ap.add_argument("--check-freshness", action="store_true",
                    help="Check index freshness only")
    args = ap.parse_args()

    if args.check_freshness:
        ok, message = check_freshness()
        print(message)
        sys.exit(0 if ok else 1)

    if not args.query:
        ap.print_help()
        sys.exit(1)

    chunks, vectors = load_index()

    results_dense = []
    results_sparse = []

    if not args.no_dense and not args.no_sparse:
        results = hybrid_search(args.query, chunks, vectors, top_k=args.top_k)
    else:
        pool_k = max(args.top_k, cfg.get("fusion", {}).get("pool_k", 50))
        if not args.no_dense:
            results_dense = dense_search(args.query, None, chunks, vectors, pool_k)
        if not args.no_sparse:
            results_sparse = sparse_search(args.query, chunks, pool_k)
        results = combine(args.query, results_dense, results_sparse, chunks, top_k=args.top_k)

    if not results:
        print("No results found.")
        sys.exit(0)

    for i, r in enumerate(results):
        score = r.get("rerank_score", r.get("rrf_score", r.get("score", 0)))
        domain_str = f" [{r['domain']}]" if r.get("domain") else ""
        title_str = f" -- {r['title']}" if r.get("title") else ""
        print(f"\n[{i + 1}] {r['file']}{domain_str}{title_str}")
        print(f"    score: {score:.4f}")
        print(f"    {r['snippet'][:200]}...")
