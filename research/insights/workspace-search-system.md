---
name: workspace-search-system
id: 20260819T102238Z
tier: insight
status: active
source:
  - 20260817T123124Z
  - 20260810T112709Z
author: Morpheus
tags: [workspace-search, semantic-search, brain-index, agent-architecture, per-agent, embeddings, reranker]
links:
  - governance/system-blueprint.md
  - research/insights/agent-office-security.md
  - research/insights/brain-search-system.md
  - research/insights/hindsight-system.md
  - research/insights/vps-brainclone-plus-index.md
  - research/insights/workstation-hub.md
---

# Per-Agent Workspace Search -- Semantic Search Inside Agent Workspaces

Workspace search finds an agent's own Markdown notes on the Office VPS.
Each participating workspace has a separate index and a configured list
of folders. Start with `suggi_vps_db.repo_search` using `scope="workspace"`.
Read the result with `read`, `source="workspace"` and its exact path. Use
an agent's workspace query skill when a native index check is required.
This is not a public web search or conversational memory lookup.

An internal proposal from August 2026 set out the original design for
per-agent workspace search. It was removed on 2026-12-23 and remains
in Git history.

## Scope and separation

Workspace search is per-entity. Do not merge the following collections:

- **Hindsight** remembers conversations, decisions, and consolidated
  observations (`research/insights/hindsight-system.md`).
- **Repository search** looks through the repositories the client may use
  (`research/insights/brain-search-system.md`).
- **Workspace search** indexes configured Markdown from that role. The
  database also keeps a separate, derived catalog for file reads.

| Workspace | Engine | Indexed folders | Native reader or connector |
|:--|:--|:--|:--|
| Morpheus | In workspace | `memory/`, `identity/` | `query-workspace-morpheus` |
| Neo | In workspace | `knowledge/`, `frameworks/`, `identity/` | `query-workspace-neo` |
| Cassandra | In workspace | `knowledge/`, `frameworks/`, `identity/` | `query-workspace-cassandra` |
| Trinity | Role-managed | `knowledge/`, `memory/`, `frameworks/`, `identity/` | `query-workspace-trinity` |
| Ava | Role-managed | `memory/`, `identity/`, `knowledge/` | `repo_search` |

An ordinary workspace request resolves to the registered caller. A separate
administrative inspection can name a different workspace. Check the actual
scope on both search and read; a path returned to one client conveys no
permission to another. Connector checks do not establish isolation of the
underlying operating-system accounts.

## Parts

Hermes engines live under `scripts/workspace-search/`. For a managed engine
use its registered tool folder rather than assuming it is inside the Git
workspace. The common parts are:

| File | Role |
|:--|:--|
| `config.yaml` | `source_root`, `include_dirs` whitelist, `exclude_dirs`, `fusion`, and `reranker` settings |
| `index.py` | Incremental Markdown indexer walking only `include_dirs`, reusing vectors for unchanged chunks |
| `query.py` | Hybrid retrieval (`hybrid_search`), freshness check (`--check-freshness`), and CLI |
| `eval.py` | Gold-set evaluation harness (`gold-queries.yaml` -> `index-data/eval-results.json`) |
| `tests/` where present | Isolated checks on the retrieval implementation |
| `index-data/` | Gitignored derived artifacts (`chunks.jsonl`, `vectors.npy`, `meta.json`, `manifest.json`, `heartbeat.json`) |

## How It Works

1. **Build.** The workspace watcher checks freshness with the engine's
   `query.py --check-freshness`. On a change, `index.py` updates the local
   chunks and embeddings. Unchanged chunks can reuse vectors. An index
   refresh is not a Git push or a memory save.
2. **Find.** The engine matches the question to dense vectors and to a
   keyword index including file, title and section. It combines scores
   according to the engine configuration and deduplicates results by file.
   Source lists in `sources/` folders are left out (`exclude_dirs`); the note
   links to its list, and `read` opens it
   (`research/insights/brain-search-system.md`, Source Lists Lie Beside Their Text).
3. **Order.** A clear local winner can skip the second pass. On a close
   result, the configured ranker can compare candidates. If a hosted
   comparison is unavailable the engine can fall back to a local ranker
   or the combined scores. Check the actual mode before reporting a cost.
4. **Read.** Inspect the matched file and heading. A passage is not the
   whole file. For a changing source, compare the catalog revision, working
   copy and freshness receipt before acting on a discrepancy.

## Operations and Verification

- Use the engine's own environment for `query.py --check-freshness`. A
  stale, unverifiable or missing index is not evidence that the note does
  not exist. Check the watcher and source scope first.
- Test a known note and a note left outside the configured folders. Check
  that an ordinary client cannot request a different role's test workspace.
  Stop on a scope mismatch or on an unexpected disclosure.
- After changing the engine, run its tests where provided and evaluate the
  same reviewed question set with `eval.py`. Compare ranking, recall,
  fallback use and latency. Evaluation questions are not indexed answers.

## Limits

- The index is derived, not a backup. Root handbooks can be present in
  the database catalog even when the workspace engine does not scan them.
- A hosted reranker can send candidate passages outside the machine.
  Only use it within the authorized data scope. Check this index's actual
  configuration; it is separate from public search ranking.

## Cross-Links

- `governance/system-blueprint.md` -- repository and workspace roles.
- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- `research/insights/brain-search-system.md` -- shared repository search engine
  and retrieval design
- `research/insights/hindsight-system.md` -- durable conversational memory
  (complements workspace file search)
- `research/insights/vps-brainclone-plus-index.md` -- watcher that keeps repo
  and workspace indexes fresh
- `research/insights/workstation-hub.md` -- workspace catalog
  and MCP search tool
