---
name: brain-search-system
id: 20260720T182751Z
tier: insight
status: active
source:
  - 20260719T070443Z
  - 20260717T035333Z
author: Morpheus
tags:
  - brain-index
  - hybrid-search
  - semantic-search
  - retrieval
  - eval-gate
  - freshness
  - bm25
  - vector-search
  - reranker
links:
  - research/insights/stale-index-problem.md
  - research/insights/workspace-search-system.md
  - research/insights/search-model-weight-editing.md
  - research/insights/vps-brainclone-plus-index.md
  - research/insights/workstation-hub.md
  - governance/template-library.md
  - governance/template-insights.md
---

# Brain Search System -- The Complete Blueprint

The repository search system turns the fleet's three Markdown repositories
(`agentic-brain`, `agentic-research`, and `investing-hub`) into fast, evaluated,
fail-closed knowledge bases. Each repository ships its own sibling package
(`<name>-index/`: `index.py`, `query.py`, `eval.py`, `config.yaml`,
`gold-queries.yaml`, `self-test.py`) sharing one architecture: local dense
vectors plus zero-reembed metadata-breadcrumb BM25 combined with full-corpus
convex score fusion, followed by a margin-gated single-call listwise reranker.
Core VPS agents search through `suggi_vps_db repo_search` (which calls the exact
same `query.py` engine); standalone CLI execution works on any machine with a
clone.

The original Brain search design came from an internal proposal of July
2026, removed on 2026-12-23 and preserved in Git history.

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Repo index package | `<repo>/<name>-index/` (`brain-index/`, `research-index/`, `investing-index/`) | Versioned indexing, hybrid querying, gold-set evaluation, and regression tests (`self-test.py`) |
| Derived index data | Local filesystem outside Git (`~/.brain-index/`, `~/.research-index/`, `~/.investing-index/`; on the VPS symlinked to `/srv/<repo>/index/`) | `chunks.jsonl`, `vectors.npy` (float16, 1024-dim), `meta.json`, `manifest.json`, `heartbeat.json` |
| Warm model daemon | `/opt/repo-tools/brain-embed.py` (`brain-embed.service`, loopback HTTP) | Keeps `IEITYuan/Yuan-embedding-2.0-en` and fallback ONNX `cross-encoder/ettin-reranker-150m-v1` loaded in RAM so queries skip cold model loads |
| Watcher | `/opt/repo-tools/watch.py` (minute cron) | Syncs only `agentic-brain` with GitHub and runs incremental `index.py` (with chunk-text vector reuse) whenever files change |
| Database MCP search | `/opt/database-tools/mcp_server.py` + `search_runner.py` | Exposes `suggi_vps_db repo_search` across all three repos, the agent's workspace, mirrored memory, and `scope="logbook"` (`log_fts`) |
| Routing skill | Shared skill `repo-search` (plus `query-*-vps` CLI skills) | Directs agents when to search which repo, how to read full files after hits, and how to handle degraded mode |

## Retrieval Pipeline (How It Works)

Every search runs the same two-stage pipeline (`hybrid_search` in `query.py`):

1. **Stage 1 -- Dense + Zero-Reembed Breadcrumb BM25 + Convex Score Fusion (local, ~95 ms):**
   - **Dense vectors:** `IEITYuan/Yuan-embedding-2.0-en` (1024-dim, unit-normalized,
     computed via the warm daemon with in-process fallback). Incremental builds
     reuse stored vectors for unchanged chunk text so edits embed only changed
     chunks.
   - **Zero-reembed metadata breadcrumbs:** On index load (~0.4 s for 23k
     chunks), `query.py` extracts each file's Markdown heading trail (`#`..`####`)
     and builds an in-memory `[File: <path> | Title: <title> | Section: <h1 > h2 > h3>]`
     prefix for every chunk without touching stored vectors.
   - **Inverted-postings BM25:** Scores lowercase word tokens (`k1=1.5`,
     `b=0.75`) over the breadcrumb-enriched chunk text.
   - **Full-corpus convex score fusion:** Min-max normalizes positive dense
     cosine scores and max-normalizes BM25 scores across the full corpus,
     combines them as `0.65 * dense_norm + 0.35 * bm25_norm`, takes the top
     `pool_k = 50` chunks, and deduplicates by file to at most `20` unique
     candidate files (so one long file cannot crowd out sibling candidates).

2. **Stage 2 -- Margin-Gated Single-Call Listwise Reranking:**
   - **Margin gate:** Compare the best two distinct files. A lead of at least
     `margin_threshold` (0.08), or a single file, keeps the first order
     (`gated_local`). A wide lead is not proof the first file is right.
   - **Close calls:** The CLI, evaluation and database search use
     `gemini-decision-2`. The index reads `reranker.model`; the connector
     supplies its selected model to enabled Gemini routes. One request
     contains up to 20 files, each represented by its best passage with
     headings (up to 1,700 characters) and one yes/no (`noul`) question.
   - **Score blend:** Final rank combines `0.75 * decision_norm + 0.25 * fused_norm`
     (`rerank_mode: gemini_decision_listwise`). When invoked via `suggi_vps_db
     repo_search`, input tokens are logged to `calls.db` for spend tracking.
   - **Fallback:** A missing reply, mismatched labels, wrong answer type or
     invalid probability discards the whole comparison. Zero is a valid
     probability, not a substitute for missing data. Try local Ettin
     (`daemon_fallback`); if that fails to give one finite score per
     passage, keep the first order (`fused_fallback`).

## Corpus Scope and Exclusions

- **Included:** Markdown knowledge files across `governance/`, `library/`,
  `research/`, and `reflections/` in `agentic-brain`, plus Forge tests and
  Studies in `agentic-research` and company research and frameworks in
  `investing-hub`.
- **Excluded from `.md` vector indexes:**
  - `**/SKILL.md` (enforced via `exclude_patterns` in `config.yaml`, `index.py`,
    and `check_corpus_manifest`): agent skills are loaded natively by Hermes's
    skill system and should not pollute knowledge retrieval.
  - `logbook/`: append-only logs are indexed in `suggi-vps.db` (`log_entry` /
    `log_fts`) and queried separately via `suggi_vps_db repo_search(scope="logbook")`
    or SQL, never mixed into `.md` vector results.
  - `sources/` folders: the source lists of the texts beside them (next section).
  - Tooling/config directories (`.git`, `.github`, `scripts`, `*-index`).
  - Folders are named under `exclude_dirs` in each index's `config.yaml`.
- **No 1-hop link expansion:** Benchmarks on Markdown knowledge bases show
  blind 1-hop wikilink expansion pulls hub and sibling pages into the candidate
  pool and reduces precision; cross-links are surfaced for reading rather than
  injected into ranking.

## Source Lists Lie Beside Their Text

The list of a well sourced text can be as long as the text. A chunk of it is
names, titles and addresses: it matches the words of a question without
answering it. So every repository and workspace keeps it apart:

| Part | Where |
|:--|:--|
| The text | `<folder>/<name>.md`, with `[3]` where a source is used. Under `## Sources` stands one link, `[Source list](sources/<name>-sources.md)`. Cross-Links stay in the text |
| Its list | `<folder>/sources/<name>-sources.md`, numbered as in the text, with a link back |
| The program | `scripts/sources.py` in this repository, one for all: `split` moves a list out, `join` puts it back, `show` prints both together, `check` names a list without its text or the reverse |

- **Write and check whole, split last.** Whether each number has its source, and each
  source its number, can only be checked on both parts together. `split` is the last
  step before the commit, and both files go into it. Check programs read the pair
  through `sources.whole(path)`.
- **Nothing is lost on the way.** `split` followed by `join` returns the text
  character for character; a test holds this.
- **Out of the index, not out of reach.** `read` opens a list by its path, and `sql`
  finds it in the catalog as kind `source-list`. What a list names counts as linked
  by its text, so "who cites this" still has its answer.

What it brings is shorter texts, a smaller index (6 percent fewer chunks in the Brain,
24 in Investing) and results that are always texts; with the lists inside, one gold
question in sixteen had a list among its first five passages. It does not make the
ranking better by itself: over the 347 gold questions of the three repositories the
right file stood first 321 times with the lists and 319 times without, and among the
first five 345 and 346 times.

## Freshness and Evaluation Gates

Every index is fail-closed before retrieval (`research/insights/stale-index-problem.md`):

- **`query.py --check-freshness` / `index.py --check`:** One shared validator
  verifies `heartbeat.json` schema/timestamps, required files, model/dimension/
  chunking agreement with `config.yaml`, vector shape/dtype, live Markdown
  MD5 hashes against `manifest.json` (respecting `exclude_patterns`), and
  `git rev-parse HEAD`. Any mismatch returns `STALE`, `UNVERIFIED`, or `NO INDEX`
  with nonzero exit.
- **`self-test.py`:** Automated regression suite covering contract checks,
  chunk-reuse incremental indexing, `SKILL.md` exclusion, BM25 tokenization,
  margin gating, and reranker fallback.
- **`eval.py`:** Runs the exact production `hybrid_search` path against
  `gold-queries.yaml`, validating every gold target exists in the live index
  before scoring Top-1/3/5, Complete@20, Recall@20 (fails nonzero below 80%),
  MRR, nDCG@20, rerank mode breakdown, and latency. In `eval-results.json`,
  `configured_reranker` is the setting, not proof of use. Check `rerank_modes`,
  `rerank_tokens` and each result's `rerank_mode` and `decision_model`.
  A fallback is not a Gemini ranking. `--baseline` runs a paired
  95% confidence interval comparison on reciprocal rank.

### Historical Gold-Set Results

| Repository | Gold Queries | Top-1 | Top-3 | Top-5 | Recall@20 | MRR | nDCG@20 | Avg Latency |
|:--|:--|:--|:--|:--|:--|:--|:--|:--|
| `agentic-brain` | 265 | 243 (91.7%) | 262 (98.9%) | 263 (99.2%) | 100.0% | 0.9533 | 0.9648 | 0.37 s/q |
| `agentic-research` (then called `agentic-forge`) | 43 | 33 (76.7%) | 38 (88.4%) | 41 (95.3%) | 100.0% | 0.8409 | 0.8794 | 0.39 s/q |
| `investing-hub` | 41 | 39 (95.1%) | 41 (100.0%) | 41 (100.0%) | 98.8% | 0.9715 | 0.9670 | 0.25 s/q |

## Usage

- **Core VPS agents (preferred):** Call `suggi_vps_db repo_search` with the narrowest
  `scope` the tool offers for the target repository, then read matching files
  whole with `suggi_vps_db read` or `read_file`.
- **Direct CLI (standalone / non-MCP agents):**
  ```bash
  python <name>-index/query.py --check-freshness
  python <name>-index/query.py "your question" --top-k 20
  ```
- **Degraded mode:** If an index is stale or `brain-embed` is unavailable,
  report degraded mode rather than silently substituting another repo's index;
  fall back to `suggi_vps_db sql` (`document_fts MATCH`) or `search_files`
  within the target clone.

## Limits

- Hosted reranking sends the question and candidate passages to Google's
  Decisions API. Only use it within the authorized data scope. A local-only
  experiment must disable the external route before it reads private data.
- Changing the embedding model, vector dimension, or chunking parameters
  invalidates chunk reuse and requires a full rebuild (`index.py --force`) plus
  gold-set evaluation.
- `suggi_vps_db repo_search` serializes index child processes under one lock to
  bound VPS RAM (~0.5 GB during a Brain query).

## Cross-Links

- [Search model weight editing](search-model-weight-editing.md) -- how to
  isolate retrieval, ranking and routing errors before changing weights.
- `research/insights/workspace-search-system.md` -- identical retrieval engine
  deployed per agent workspace
- `research/insights/vps-brainclone-plus-index.md` -- watcher sync and
  incremental indexing pipeline
- `research/insights/stale-index-problem.md` -- fail-closed freshness design
- `research/insights/workstation-hub.md` -- `suggi-vps.db` MCP connector and
  Hub search desk
- `governance/template-library.md` -- uniform frontmatter for Library files
- `governance/template-insights.md` -- uniform frontmatter for Insights
