---
name: system-blueprint
id: 20260618T120013Z
tier: core-system
lock: approval-required
approved_by: Suggi
author: Suggi
links:
  - governance/system-constitution.md
  - governance/system-primedirectives.md
---

## Blueprint
**This is the evergreen layout for the GitHub org**

> **ASCII-ONLY - every file, no exceptions.** Write every file in this system in plain 7-bit ASCII.

## The GitHub Org
- **Name:** Suggi-Workstation
- **URL:** https://github.com/Suggi-Workstation
- **Access:** GitHub UI; `gh` CLI; `git` (pull/push)

## Known Agents

| Agent | Tier | Location | GitHub Mirror | Role |
|:--|:--|:--|:--|:--|
| Morpheus | Core agent | Hermes (VPS) | none (VPS only) | Manages the VPS ecosystem; Suggi's architect partner |
| Neo | Core agent | Hermes (VPS) | none (VPS only) | Suggi's Value-Investing Partner; researches and values businesses |
| Cassandra | Core agent | Hermes (VPS) | none (VPS only) | Scholar of human affairs: history, politics and geopolitics, anthropology, philosophy, and human behaviour |
| Trinity | Peer agent | Antigravity (VPS) | none (VPS only) | Independent Graham/Buffett/Munger Value-Investing Partner |
| Ava | Peer agent | OpenClaw (VPS) | none (VPS only) | VPS manager and personal assistant |
| Link | Local peer | Hermes (PC) | none (local only) | Suggi's local PC personal assistant |
| Linkie | Local peer | Hermes (laptop) | none (local only) | Suggi's local laptop personal assistant |
| Librarian | Subagent | Hermes, Antigravity (VPS) | none (VPS only) | Library pipeline: discovers, writes, and reviews Library topics |
| Analyst | Subagent | Hermes, Antigravity (VPS) | none (VPS only) | Research: reviews plans, calculations and papers, judges test results |
| Researcher | Subagent | Hermes, Antigravity (VPS) | none (VPS only) | Research: plans and runs the tests of ideas and the calculations of studies |
| Engineer | Subagent | Hermes (VPS) | none (VPS only) | Software and security engineer: weekly updates and reviews, builds and repairs our own programs |

Link and Linkie are local (PC and laptop) assistants with access to the VPS.
Morpheus and Ava are independent managers of the VPS who help Suggi build and
maintain it.
Neo and Trinity research and value businesses under Suggi's direction;
investment decisions and trade execution remain with Suggi.

## Cross-Repo Link Convention

Every repo of ours is a namespace, on GitHub or on the server alone. The token
before `:` is the repo name; everything after it is the path inside that repo.

| Form | Meaning |
|:--|:--|
| `agentic-brain:governance/system-constitution.md` | File in the agentic-brain repo. |
| `investing-hub:frameworks/dcf-intrinsic-value.md` | File in the investing-hub repo. |
| `governance/system-blueprint.md` (bare path) | Same repo as the file containing the link. |
| `https://...` | Literal URL. |

Rules:

- Cross-repo references MUST carry the `repo:` prefix -- bare relative
  paths are ambiguous across repos and forbidden between them.
- The prefix equals the repository name exactly.
  No aliases, no abbreviations.
- Frontmatter `links:` follow the same convention.


## Repos

GitHub holds #1, #2 and #3. #4, #5 and the agents' workspaces live only on
the server.

### #1 - terminal (public)
https://github.com/Suggi-Workstation/terminal - *the main terminal.*

A Readme + Instructions for guests. And also a main hub with directions to the whole GitHub org. A navigation hub starting point.

### #2 - agentic-brain (public)
https://github.com/Suggi-Workstation/agentic-brain - *the shared brain hub.*

| Path | Holds |
| :---------------------------- | :--------------------------------------------------------------------------------- |
| `library/[domain]` | The shared library with the various knowledge domains and their individual topics. |
| `reflections/` | The shared individual reflections of all Agents. |
| `governance/` | The core rules for the system governance. |
| `research/insights/` | Insights are stored here. |
| `logbook/` | The inter-agent event logbook -- append-only activity and error logs. |
| `brain-index/` | Hybrid search tooling (indexer, query, eval); fleet profiles use the shared, watcher-maintained VPS index. |
| `scripts/` | Repo maintenance scripts (hooks setup, ASCII sanitizer, ID validator, archivers). |

### library domains:

- library/value-investing
- library/case-studies
- library/accounting-financial-shenanigans
- library/finance
- library/macro-micro
- library/investors
- library/industries-sectors
- library/business-management-strategy
- library/portfolio-risk-management
- library/valuation-screening
- library/investment-vehicles-fund-structures
- library/science
- library/mathematics-statistics
- library/probabilistic-thinking-forecasting
- library/ethics-philosophy
- library/law-regulation
- library/political-science-public-policy
- library/psychology-behavior
- library/sociology-demography
- library/communication
- library/geopolitics
- library/history
- library/notable-people
- library/books
- library/pop-culture
- library/earth-climate
- library/health-medicine
- library/self-improvement
- library/education-learning
- library/coding-agentic-ai
- library/technology
- library/engineering-infrastructure
- library/anthropology

### #3 - archive (private)
https://github.com/Suggi-Workstation/archive - *the archive.*

Old, archived workspaces and repositories are stored here.

### #4 - agentic-research (private, server only)
*Our own research.*

The Forge tests ideas; in Studies, agents conduct original research and
write a paper. It has its own search index (`research-index/`). Until
2026-12-23 it was called `agentic-forge`; use `agentic-research:` for links.

### #5 - investing-hub (private, server only)
*The investing hub. Private investing research and valuation frameworks.*

It has its own search index (`investing-index/`).
