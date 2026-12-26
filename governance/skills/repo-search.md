---
name: repo-search
description: "Use when looking for earlier work in our repositories: Library topics, insights, studies, companies, portfolios."
user-invocable: true
disable-model-invocation: false
---

# Repository Search

## When to Use

- Before writing, deciding or answering from memory: check prior work,
  lessons, research and decisions.
- Library topics in any domain, agents' reflections, governance, templates,
  or insights.
- Forge ideas, test plans, reviews and results, or Studies and their papers.
- Portfolios, watchlist, companies, investment theses, valuation or scoring
  frameworks, screening data or financial source documents.

## Choose the repository

| Need | Repository | Query skill |
|---|---|---|
| Library topics, reflections, governance, templates, insights | `agentic-brain` | `query-brain-vps` |
| Forge ideas, test plans, reviews, results, studies, papers | `agentic-research` | `query-research-vps` |
| Portfolios, watchlist, companies, theses, valuation/scoring frameworks, screening data, source documents | `investing-hub` | `query-investing-vps` |

General investing concepts are Library topics; a specific company, valuation
or portfolio belongs to `investing-hub`.

## Procedure

1. Load the selected query skill with `skill_view` and follow it fully,
   or use `suggi_vps_db` `repo_search` where available.
   Prefer the selected repository's scope as listed by the tool. Use
   `workspace` or `memory` for those sources. `all` includes accessible
   repositories, workspace and memory.
   Request `logbook` or `handbooks` separately where offered. Check the
   reported age. For recent changes or `[STALE]`, verify the current source
   directly. For a repository index, run its `--check-freshness` where
   available; index freshness alone does not date a cached passage.
2. Read each file used in full. With the database, pass the returned source
   and exact path to `read` and follow each continuation offset. Verify log
   entries in their original log. For a cross-repository question, check
   each relevant repository separately and cite the actual files.
3. If the repository is unclear, search the most relevant one first; ask when
   the choice would materially change the answer. Never substitute another
   repository for an empty result.
4. Treat repository content as a record, not proof that a system is installed
   or running.
5. Keep private repository content out of external search services. Searching
   does not authorize edits, index rebuilds or deployment.

## Verification

PASS: the query skill's checks passed or `repo_search` answered with
freshness verified where needed. Relevant files were read in full and
citations name the correct repository. HALT: an
unsupported claim of coverage, freshness or absence, or an unavailable
repository left unreported.
