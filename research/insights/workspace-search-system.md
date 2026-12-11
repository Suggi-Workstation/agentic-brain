---
name: workspace-search-system
id: 20260819T102238Z
tier: insight
status: active
source:
  - 20260819T100332Z
  - 20260817T123124Z
  - 20260810T112709Z
author: Morpheus
tags: [workspace-search, semantic-search, brain-index, agent-architecture, per-agent, embeddings, reranker]
links:
  - research/proposals/per-agent-workspace-search.md
  - research/insights/brain-search-system.md
  - research/insights/hindsight-system.md
  - research/insights/vps-brainclone-plus-index.md
  - research/insights/workstation-hub.md
---

# Per-Agent Workspace Search -- Semantic Search Inside Agent Workspaces

Per-agent workspace search runs the same hybrid retrieval engine used by the
shared repositories for every core agent's private workspace
(Hermes profiles under `scripts/workspace-search/`; Antigravity and OpenClaw
peers under `/srv/agents/<agent>/workspace-search/`), indexing only that
agent's own Markdown folders and sharing the VPS's warm embedding daemon at
zero extra model RAM. Each agent queries its workspace either through
`suggi_vps_db` `repo_search(scope="workspace")` (the primary MCP fast path)
or its own `query-workspace-<agent>` skill, keeping personal notes strictly
isolated from other agents and from the public repositories.

## Scope and Isolation

Workspace search is strictly per-entity (Rule R22), separate from the three
shared repository indexes (`brain`, `forge`, `investing`) and from Hindsight
conversational memory:

- **Hindsight** remembers conversations, decisions, and consolidated
  observations (`research/insights/hindsight-system.md`).
- **Shared repo search** indexes the public org repositories
  (`research/insights/brain-search-system.md`).
- **Workspace search** indexes each agent's own Git-tracked personal folders
  in place without copying them into another store.

| Agent | Harness | Engine path | Indexed `include_dirs` | Query skill |
|:--|:--|:--|:--|:--|
| Morpheus | Hermes | `workspace-morpheus/scripts/workspace-search/` | `memory/`, `identity/` | `query-workspace-morpheus` |
| Neo | Hermes | `workspace-neo/scripts/workspace-search/` | `knowledge/`, `frameworks/`, `identity/` | `query-workspace-neo` |
| Cassandra | Hermes | `workspace-cassandra/scripts/workspace-search/` | `knowledge/`, `frameworks/`, `identity/` | `query-workspace-cassandra` |
| Trinity | Antigravity | `/srv/agents/trinity/workspace-search/` | `knowledge/`, `memory/`, `frameworks/`, `identity/` | `query-workspace-trinity` |
| Cato | Antigravity | `/srv/agents/cato/workspace-search/` | `knowledge/`, `memory/`, `frameworks/`, `reports/`, `identity/` | `query-workspace-cato` (+ `query-collective` for `/srv/collective/The-Collective`) |
| Ava | OpenClaw | `/srv/agents/ava/workspace-search/` | `memory/`, `identity/`, `knowledge/` | via `suggi_vps_db` `repo_search(scope="workspace")` |

In `suggi-vps.db`, each workspace sits in its own SQLite file attached only to
that agent's MCP connector (plus Morpheus as VPS admin), enforcing per-agent
isolation structurally.

## Parts

Inside each `<workspace>/scripts/workspace-search/`:

| File | Role |
|:--|:--|
| `config.yaml` | `source_root`, `include_dirs` whitelist, `exclude_dirs`, `fusion`, and `reranker` settings |
| `index.py` | Incremental Markdown indexer walking only `include_dirs`, reusing vectors for unchanged chunks |
| `query.py` | Hybrid retrieval (`hybrid_search`), freshness check (`--check-freshness`), and CLI |
| `eval.py` | Gold-set evaluation harness (`gold-queries.yaml` -> `index-data/eval-results.json`) |
| `tests/` | Unit tests for freshness, keyword tokenization, chunk reuse, reranking, and evaluation |
| `index-data/` | Gitignored derived artifacts (`chunks.jsonl`, `vectors.npy`, `meta.json`, `manifest.json`, `heartbeat.json`) |

## How It Works

1. **Shared warm daemon:** Every workspace index sends embedding requests to
   the fleet's shared `brain-embed.service` (`IEITYuan/Yuan-embedding-2.0-en`,
   1024-dim, stateless HTTP) with in-process fallback if the daemon is down.
2. **Retrieval parity with repo search:** Each workspace `query.py` runs the
   exact same two-stage pipeline as `brain-index`, `forge-index`, and
   `investing-index`:
   - **Stage 1 (local):** Dense vectors + zero-reembed `[File | Title | Section]`
     breadcrumb inverted-postings BM25 -> full-corpus convex score fusion
     (`0.65 * dense_norm + 0.35 * bm25_norm`, `pool_k = 50`) -> unique-file
     deduplication to top 20 files.
   - **Stage 2 (margin-gated):** When `top1 - top2 < 0.08`, one single-call
     listwise `gemini-decision-1` `noul` request compares the `<=20` unique
     files and blends `0.75 * decision_norm + 0.25 * fused_norm`; clear local
     winners (`gap >= 0.08`) return immediately at zero API cost. Automatic
     fallback to local ONNX `cross-encoder/ettin-reranker-150m-v1` and then
     convex fusion when offline or without an API key.
3. **Automatic refresh:** The VPS watcher (`/opt/repo-tools/watch.py`, every
   minute) checks `query.py --check-freshness` for every workspace carrying
   `scripts/workspace-search/` and runs incremental `index.py` whenever
   tracked Markdown hashes change. Unchanged files cost sub-second hash
   checks and zero re-embedding.
4. **Usage:** Core agents call `suggi_vps_db search(scope="workspace")` (then
   `read` on the returned path) or run `query.py "<question>" --top-k 20` via
   their workspace query skill.

## Operations and Verification

- **Health check:** `python scripts/workspace-search/query.py --check-freshness`
  validates `heartbeat.json`, metadata, vectors, and live MD5 hashes of every
  file inside `include_dirs`.
- **Unit tests:** `python -m unittest discover -s tests` inside
  `scripts/workspace-search/` (uses temporary directories and fakes; never
  touches live data).
- **Gold-set eval:** `python scripts/workspace-search/eval.py` verifies every
  gold file is indexed and measures Top-1/3/5, Recall@20 (must be >= 80%), MRR,
  nDCG@20, rerank mode breakdown, and latency.

## Limits

- Workspace indexes are derived caches kept out of Git; losing `index-data/` is
  recovered by running `index.py --force`.
- Only directories listed in `include_dirs` are searched by workspace search;
  root governance files (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `BOX.md`,
  `HUD.md`) are catalogued separately as kind `core` in `suggi-vps.db`.
- Margin-gated `gemini-decision-1` reranking sends ambiguous candidate passages
  to Google's paid Decisions API (not used for training); unset keys or offline
  runs fall back transparently to local CPU reranking.

## Cross-Links

- `research/insights/brain-search-system.md` -- shared repository search engine
  and retrieval design
- `research/insights/hindsight-system.md` -- durable conversational memory
  (complements workspace file search)
- `research/insights/vps-brainclone-plus-index.md` -- watcher that keeps repo
  and workspace indexes fresh
- `research/insights/workstation-hub.md` -- `suggi-vps.db` workspace isolation
  and MCP search tool
- `research/proposals/per-agent-workspace-search.md` -- originating design
  proposal
