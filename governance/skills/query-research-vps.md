---
name: query-research-vps
description: "Use when searching the shared agentic-research index on the VPS."
user-invocable: true
disable-model-invocation: false
---

# Query-Research-VPS -- Search the Agentic-Research

## Purpose

Searches `agentic-research` with the watcher-maintained VPS index. The engine runs
embedding-based semantic search and BM25 keyword search in parallel and adds
their scaled scores with the weight set in the tool's `config.yaml`. When no file
leads clearly, a reranker compares the first files and reorders them. The result
is one ranked entry per file. The agent reads the best files for full context.

Gold questions are an offline quality test. They never influence live ranking.

## Use When

- The answer may exist in our studies and papers, tested ideas (Forge), records of papers by others, the rules or the method lessons.
- Conceptual retrieval is needed because exact keyword search is insufficient.
- Prior repository work must be checked before writing or deciding.

## Paths

| Item | Path |
|:--|:--|
| Repository | `/srv/research/agentic-research` |
| Search tool | `research-index/` |
| Index data | `~/.research-index` (`/srv/research/index`) |
| Index log | `/srv/research/logs/research-index.log` |

Run repository commands as your own Linux user, never root. VPS-connected agents
use their own established key door to run the same commands; this skill does not
duplicate connection details or credentials.

Every Python invocation below MUST clear `PYTHONPATH` only for that child
process, keeping Hermes packages out of the watcher's own environment.
Do not unset it globally, change the watcher interpreter, or reinstall packages
to mask an inherited-package mismatch.

## Procedure

### 1. Verify watcher ownership

```bash
find /srv/research/logs/research-index.log -mmin -5
```

The watcher (`/opt/repo-tools/watch.py`) writes to this log every minute while
it serves `/srv/research/agentic-research`.
Do not run the watcher or rebuild the index during a normal query.

PASS: the command prints the log's path. HALT: no output.

### 2. Verify freshness

```bash
cd /srv/research/agentic-research
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/query.py --check-freshness
```

PASS: exit code 0 and output begins `OK --`. HALT: nonzero, `STALE`,
`NO INDEX`, or `UNVERIFIED`; inspect `/srv/research/logs/research-index.log` and report the fault.
Never hide a freshness failure by rebuilding first.

### 3. Query

```bash
cd /srv/research/agentic-research
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/query.py "<question>" --top-k 20
```

Use the default hybrid mode. Use `--no-dense` or `--no-sparse` only for a
specific diagnostic comparison, not routine retrieval.

PASS: ranked repository paths and snippets returned. HALT: command failure.

### 4. Read results

Read the top 3-5 relevant files from `/srv/research/agentic-research/<returned-path>`. Snippets
select candidates; they are not enough for understanding or citation.

PASS: full files read before using their claims. HALT: conclusions drawn from
snippets alone.

### 5. Cite and stop

Cite exact repository-relative paths. A read-only query makes no repository,
index, config, or runtime changes.

## Same-Repository Fallback

If the index tool is unavailable but the repository is readable, use
`search_files` against `/srv/research/agentic-research` with an appropriate Markdown filter, then
read the matching files. This is keyword-only and has no semantic ranking.

If the repository itself is unavailable, HALT and report it. Never substitute
another repository's query skill; that silently searches the wrong corpus.

## Evaluation and Maintenance

These commands are maintenance gates, not part of each query:

```bash
cd /srv/research/agentic-research
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/index.py --check
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/eval.py --validate-only
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/eval.py --verbose
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/eval.py --baseline <earlier eval-results.json>
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/eval.py --rerank on|off
env -u PYTHONPATH /opt/repo-tools/venv/bin/python research-index/self-test.py
```

Run evaluation after model, chunking, fusion, or ranking changes and when the
corpus grows materially. Relevance judgments may name multiple `gold_files`.
Judge a change with `--baseline` against the `eval-results.json` saved before
it: Top-1/3/5 and MRR decide, and only `clear gain` or `clear loss` is a real
difference. `--rerank on|off` runs with or without the reranker, whatever the
config says.

## Hard Gate

- [ ] Watcher wrote the index log within five minutes (PASS / HALT)
- [ ] Python commands use the watcher venv with child-only `PYTHONPATH` removal; HALT unisolated invocations (PASS / HALT)
- [ ] Freshness command returned exit 0 and literal `OK --` (PASS / HALT)
- [ ] Query returned ranked paths from `agentic-research` (PASS / HALT)
- [ ] Top 3-5 relevant files read in full (PASS / HALT)
- [ ] No manual rebuild or write occurred during retrieval (PASS / HALT)

## Pitfalls

- `STALE` is a watcher/index problem, not permission to rebuild manually.
- Root lacks the agent users' index symlink and can report a false `NO INDEX`.
- Gold questions test retrieval after ranking; they are not query expansion,
  training data, or a runtime answer key.
- The shared `brain-embed.service` name is historical; it serves embedding
  and reranking for all three repository indexes.
- A query takes several seconds. The reranker is Google's decision model; without
  a key or an answer the local one decides, and without that the fused order
  stands. No message says so; the results are valid either way.
- A snippet is candidate evidence, never the complete source.

## Related

- `agentic-research:research-index/README.md` -- engine and evaluation commands
- `agentic-brain:research/insights/brain-search-system.md` -- retrieval design
- `agentic-brain:research/insights/vps-brainclone-plus-index.md` -- watcher design
