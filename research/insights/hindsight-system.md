---
name: hindsight-system
id: 20260911T134852Z
tier: insight
status: active
source:
  - 20260911T135041Z
  - 20260810T112711Z
author: Morpheus
tags: [memory, shared-memory, architecture, fleet, embeddings, verification]
links:
  - reflections/2026-09-11_morpheus_memory-needs-evidence-not-another-owner.md
  - reflections/2026-08-10_link_shared-memory-is-an-operations-problem.md
  - research/insights/brain-search-system.md
  - research/insights/workstation-hub.md
  - governance/system-blueprint.md
  - governance/system-primedirectives.md
---

# Hindsight System: Native Memory, Deliberate Sharing, Traceable Evidence

The Hindsight system is the fleet's durable conversational memory engine on the
VPS, paired with Hermes Agent profiles and backed by PostgreSQL with pgvector.
Each enrolled profile automatically retains conversation turns into its own
private bank (`private-<profile>`) and recalls consolidated observations for
each new turn; core agents additionally connect through native MCP to a shared
bank (`core-shared`) for deliberate fleet-wide memory and curated knowledge
pages. The service lives under `/srv/hindsight/`, while per-profile client
settings live in each Hermes profile directory. Authored research, governance,
and repositories remain separate and authoritative.

## System Map

```text
Hermes profile
  |
  +-- SOUL / AGENTS / identity ----------> identity and operating anchors
  |
  +-- native Hindsight memory plugin
  |     current question -> personal observation recall -> prompt context
  |     session start / compaction -> session_context pages -> system prompt
  |     completed turn -> personal retain -> async server extraction/consolidation
  |     explicit personal retain / recall / reflect / page-read tools
  |                          |
  |                          v
  |                    private-<profile>
  |
  +-- core role only: native MCP connectors
        hindsight_private -> own-bank curation (inspect, edit, invalidate, pages)
        hindsight_shared  -> deliberate read, write, reflect, and pages
                           |
                           v
                       core-shared

Inside the Hindsight service (PostgreSQL + pgvector):
  source documents -> extracted facts + entities + vectors
                                |
                                v
                    consolidated observations
                                |
                                v
              folder-organized knowledge pages (delta + weekly full rebuild)

Repository search and authored Git artifacts remain separate.
```

Personal data is logically separated by bank inside one shared Hindsight
service. This is a trusted-fleet ownership model, not cryptographic isolation
between clients holding equivalent service credentials; untrusted tenants
require a separate access-control design.

## Role Boundaries

| Role | Automatic memory | Explicit personal tools | Shared memory | Enrollment boundary |
|:--|:--|:--|:--|:--|
| Core agent profile | Own `private-<profile>` bank + standing briefing pages in `session_context` | Native retain, recall, reflect, page read; `hindsight_private` curation MCP | Native `hindsight_shared` MCP bound to `core-shared` | Explicit profile configuration |
| Persistent subagent / task-runner profile | Own `private-<profile>` bank | Native personal tools | Not configured by default | Own profile, bank, and task scope |
| Temporary delegated worker | Governed by host delegation config | Only tools/context passed in | None inferred from parent | No automatic bank creation |
| Off-host agent | Own separate Hindsight instance or local setup | Runtime-specific | Requires separate approved connection | Fleet membership alone does not enroll |

## Knowledge Pages and Folder Architecture

Hindsight knowledge pages use the mental-model engine arranged in a folder tree
stored inside PostgreSQL (not hand-maintained workspace files). Every bank runs
with an empty bank mission (neutral extraction and reflection) and
`default_timezone: Europe/Berlin`.

All standing and topic pages follow the same engine discipline:

- `fact_types: ["observation"]` (synthesizes from consolidated observations)
- `exclude_mental_models: true` (pages never reflect on sibling pages)
- `mode: "delta"` (incremental edits preserving unchanged sections) paired with
  `full_refresh_cron: "0 3 * * 0"` (Sunday 03:00 UTC full rebuild to clear
  accumulated delta drift)

### Private Banks (Three-Folder Tree)

Each core agent's private bank (`private-morpheus`, `private-neo`,
`private-cassandra`, `private-trinity`, `private-cato`) organizes its
living delta pages into folders. The Hermes core profiles follow
this standing briefing layout:

| Folder | Role | Refresh policy | Prompt delivery |
|:--|:--|:--|:--|
| `01-Session-Briefing/` | Three standing orientation pages: *Suggi's Standing Rules and Preferences*, *Decisions and Open Questions*, *Active Work and Pending Tasks* | `refresh_after_consolidation: true` with `min_refresh_interval_seconds: 7200` (at most once every 2 hours) + Sunday full rebuild | Listed in `session_context` (`hindsight/config.json`); injected at session start and after each compaction |
| `02-Domain-Knowledge/` | Subject-specific synthesis pages covering the agent's core domains | `refresh_cron: "0 2 * * *"` (nightly 02:00 UTC when stale) + Sunday full rebuild | Read on demand via page tools or Reflect |
| `03-Operations-and-Archive/` | Operational reference, incidents, lessons, and standing logs | `refresh_cron: "0 2 * * *"` (nightly 02:00 UTC when stale) + Sunday full rebuild | Read on demand via page tools or Reflect |

Domain-specialized peers and subagents mirror the same delta-page
discipline on their own private banks:

- `private-neo` and `private-trinity` (the two value-investing peers) carry
  the same 15 pages with the same questions, each naming its own agent:
  `01-Working-State/` (the three standing pages plus *Collaboration,
  Ownership and Handoffs*), `02-Portfolios-and-Companies/` [4],
  `03-Process-and-Lessons/` [5] and `04-Systems-and-Setup/` (*Runtime,
  Database and Hub Build Work*; *Agent Setup, Skills and Routines*), so
  build and self-maintenance memories get their own pages instead of
  crowding the investing ones. Trinity's hook injects her three standing
  pages in full on turn 1 (`--briefing`, `--briefing-max-chars 20000`), the
  same as Neo's `session_context`.
- `private-cato` (Antigravity Collective Fleet Commander): 3 folders /
  19 pages (`01-Command-and-Strategy/` [3], `02-The-14-Divisions/` [14],
  `03-Infrastructure-and-Tooling/` [2]).
- `private-librarian` (shared by both the Hermes `Librarian` and Antigravity
  `Librarian (AGY)` pipeline subagents): 1 folder / 3 learning pages
  (`01-Library-Learnings/`: Writer pitfalls, Reviewer audit patterns,
  Discovery coverage) so each automated cycle across either harness starts
  with distilled prior lessons.

### Domain-Shared Bank (`investing-shared`, Four-Folder / Twelve-Page Tree)

In addition to private banks and fleet-wide `core-shared`, domain peers
co-owning a specialized subject share a scoped domain bank paired with
version-controlled Markdown artifacts (following the hybrid memory + authored
reference architecture: exact formulas, cited essays, and canonical valuation
frameworks remain in Git-tracked Markdown to avoid summarization drift and
preserve citations, while living Hindsight pages synthesize evolving cross-session
intelligence automatically):

- **`investing-shared`** (co-owned by Neo and Trinity via `hindsight_investing`
  MCP; auto-consolidation on, empty mission) organizes shared investing
  knowledge into four folders holding twelve living delta pages
  (`fact_types: ["observation"]`, `exclude_mental_models: true`, weekly Sunday
  `03:00 UTC` full rebuild):
  - `01-Mandates-and-Portfolios/` (3 pages; `refresh_after_consolidation: true`,
    `min_refresh_interval_seconds: 1800`): *Portfolio Mandates, Benchmarks and
    Preferences*; *Main EUR and Indo IDR Portfolio Overview*; *Watchlist,
    Screening Pipeline and Idea Triage*.
  - `02-Investing-Craft-and-Frameworks/` (4 pages; nightly `02:00 UTC` when
    stale): *Valuation Craft, DCF and Owner Earnings*; *Business Quality, Moats
    and Capital Allocation*; *Accounting Red Flags and Analytical Scars*; *Macro
    Regimes, Markets and Sector Economics*.
  - `03-Companies-and-Disagreements/` (3 pages; `refresh_after_consolidation:
    true`, `min_refresh_interval_seconds: 1800`): *Verified Company Facts and
    Primary Filing Notes*; *Peer Disagreements and Second-Opinion Ledger*;
    *Earnings Reviews, Catalysts and Thesis Updates*.
  - `04-Runtime-HUD-and-Data/` (2 pages; `refresh_after_consolidation: true`,
    `min_refresh_interval_seconds: 1800`): *Investing HUD, Runtime and Database
    Architecture*; *Data Feeds, Primary Sources and Tooling Playbook*.
- **Epistemic independence (anti-anchoring):** Each investor's personal
  `knowledge/` and `frameworks/` folders and private bank hold independent
  deep-dives and unfinished working theses until primary-filing analysis is
  complete. Shared canonical frameworks and published company reports live in
  `investing-hub` (Git-tracked, exact citations); evolving lessons, verified
  facts, mandates, tooling findings, and completed attributed comparisons
  (`[author: Neo|Trinity]`, date) flow into `investing-shared`, with superseded
  facts retired via `invalidate_memory`.
- **Scoped page questions:** every shared page's question names what it
  leaves out (unfinished theses, price targets and one agent's working
  valuations, Hub build history, subjects another page covers) and ends "if
  the memories hold nothing on this, say so in one sentence and stop". A page
  whose subject has no admitted facts then stays a one-line stub instead of
  filling 20,000 characters with process and build material (seen
  2026-12-12: the earnings page went from 24,109 characters to one sentence).

### Shared Bank (`core-shared`, Two-Folder Tree)

`core-shared` holds only facts another core agent needs to do its own work
correctly. Every shared fact carries one scoping tag (`suggi-rule`,
`fleet-roster`, or `vps-runtime`). Its knowledge is organized into two folders
holding seven subject pages (replacing flat single-tag mental models):

| Folder | Pages | Refresh policy |
|:--|:--|:--|
| `01-Governance-and-Fleet/` | *Suggi's Rules and Standing Preferences*; *Fleet Roster, Roles and Boundaries*; *Shared Repos, Logbooks and Coordination* | First two: `refresh_after_consolidation: true`, `min_refresh_interval_seconds: 7200`; third: nightly `02:00 UTC`; all Sunday full rebuild |
| `02-Shared-Infrastructure/` | *VPS Runtime, Hermes Gateway and Updates*; *Model Providers, Subscriptions and Delegation*; *Hindsight Memory, Banks and Pages*; *Database, Workstation Hub and Search Tools* | Nightly `02:00 UTC` (skipped automatically when not stale) + Sunday full rebuild |

Agents never automatically copy private chats into `core-shared`. Shared writes
are deliberate acts, typically at session end or when a fleet-wide fact changes.

## Filesystem and Persistence Map

The service root is `/srv/hindsight/`. Profile connection settings remain inside
each Hermes profile directory (`/home/hermes/.hermes/profiles/<profile>`).

| Path | Responsibility | Handling |
|:--|:--|:--|
| `/srv/hindsight/compose.yaml` | Defines PostgreSQL (`pgvector/pgvector:pg18`) and Hindsight API (`ghcr.io/vectorize-io/hindsight:1.3.2`), digest-pinned, mounts, non-secret model settings, resource limits | Deployment source of truth; inspect before changes |
| `/srv/hindsight/data/postgres/` | PostgreSQL storage for documents, facts, entities, vectors, observations, pages, and operations (mounted to `/var/lib/postgresql/18/docker`) | Authoritative mutable memory store; never treat as cache |
| `/srv/hindsight/cache/` | Model cache mounted to `/home/hindsight/.cache` | Reusable disk cache |
| `/srv/hindsight/secrets/` | Local-only env files (`claude.env`, `service.env`, `postgres.env`) | Never print, copy into instructions, or commit |
| `/srv/hindsight/tools/claude-token-setup.sh` | Creates or renews Hindsight's dedicated Claude subscription token | Run as `hermes`, then recreate the API container |
| `P/config.yaml` | Selects `memory.provider: hindsight` and defines `mcp_servers.hindsight_private` / `hindsight_shared` | Profile-owned Hermes config |
| `P/hindsight/config.json` | Personal bank ID, `session_context` briefing page IDs, capture/recall policy, scope tags, budgets | Read at session initialization; not inherited from global YAML |
| `P/.env` | Profile-local credentials resolved by Hermes | Local-only; never committed |
| `P/state.db` | Hermes conversation history and FTS store | Separate from Hindsight |

The client integration is the catalog `hindsight` plugin installed per profile
at `P/plugins/hindsight/`.

## Models and Retrieval Pipeline

| Component | Deployed setting | Purpose |
|:--|:--|:--|
| Hindsight server | Official `ghcr.io/vectorize-io/hindsight:1.3.2` (digest-pinned) | Native API, MCP, Control Plane, background workers |
| Database | `pgvector/pgvector:pg18` (digest-pinned) | Relational, full-text, and vector storage |
| Embedder | Local CPU `hindsight-ai/hs-embed-1` (384-dim) | Zero-API-cost vector indexing and query embedding |
| Primary recall ranker | Hosted `hs-decide-1-flash` (`HINDSIGHT_API_RECALL_DECISION_MODEL_PROVIDER: hindsight`, prune on, 2 s timeout) | Evaluates up to 50 recall candidates per query and prunes unhelpful hits |
| Fallback recall ranker | Local ONNX CPU `hindsight-ai/hs-rerank-1`, then RRF (`HINDSIGHT_API_RERANKER_1_PROVIDER: rrf`) | Takes over automatically on decision-model timeout, error, or exhausted credit |
| Candidate cap | `50` across default, low, and mid budgets | Keeps CPU fallback safely inside Hermes's 8 s memory-wait window |
| Retain extraction | `claude-code` provider, `claude-sonnet-5-5`, effort `high` | Structured fact and entity extraction |
| Consolidation | `claude-code` provider, `claude-sonnet-5-5`, effort `high` | Merges related facts into observations (0.97 dedup threshold) |
| Reflect | `claude-code` provider, `claude-opus-5-5`, effort `high` | Synthesizes reasoned answers across evidence |
| Page / model refresh | `claude-code` provider, `claude-opus-5-5`, effort `xhigh`, 300 s timeout | Rewrites knowledge pages during delta and full rebuilds |

The `claude-code` provider invokes Claude Code per call inside an isolated
temporary directory authenticated by `/srv/hindsight/secrets/claude.env`
(`CLAUDE_CODE_OAUTH_TOKEN`), independent of interactive host logins. Memory
search (`hs-embed-1`) and repository search (`Yuan-embedding-2.0-en`, see
`research/insights/brain-search-system.md`) stay intentionally separate.

## Capture, Recall, and Cross-Session Scope

- **Mode:** `local_external` (connects to the shared Hindsight API container),
  `memory_mode: hybrid` (automatic injection plus explicit tools).
- **Capture:** `auto_retain: true`, `retain_async: true`, `retain_every_n_turns: 1`.
  Completed turns append deltas to a stable session document ID via a background
  FIFO writer; interrupted turns are skipped.
- **Recall:** `auto_recall: true`, `recall_sync: true`,
  `recall_prefetch_method: recall`, `recall_types: observation`, budget `mid`,
  `recall_max_tokens: 4096`, `recall_max_input_chars: 800`. Raw facts stay
  stored as evidence; automatic recall returns consolidated observations only.
- **Cross-session consolidation workaround:** Because the Hermes plugin's
  settings normalizer drops `"shared"` and `[[]]` (Hermes issue #74933), every
  enrolled personal profile configures `retain_tags: ["scope:private"]` and
  `observation_scopes: [["scope:private"]]`. Source facts retain session
  lineage tags while observations consolidate across sessions under
  `scope:private` (scoped strictly inside that profile's own bank).

## MCP Connectors and Curation

- **`hindsight_private`** (every core profile): bound to `/mcp/private-<profile>/`
  with curation tools only -- list/read memories, documents, tags, operations,
  mental models, and pages; edit (`update_memory`) and soft-retire/restore
  (`invalidate_memory`) raw facts; create/update/refresh pages. No bulk delete
  or clear tools are exposed, keeping curation reversible.
- **`hindsight_investing`** (Neo and Trinity): bound to `/mcp/investing-shared/`
  for selective shared investing mandates, valuation craft scars, verified
  company facts, HUD/runtime decisions, and completed attributed comparisons.
- **`hindsight_shared`** (every shared-org core peer: Morpheus, Neo,
  Cassandra, Trinity, Ava): bound to `/mcp/core-shared/` for deliberate shared
  `retain`/`sync_retain`, `recall`, `reflect`, fact curation, and page
  management.
- **Database mirror and review:** `suggi-vps.db` mirrors each bank read-only
  every two minutes (`memory`, `memory_fts`, `mental_model`, `memory_retired`,
  plus `shared_memory*`) for exact SQL queries, date filters, and
  decision-model freshness checks (`review`, `screen`, `overlap`). Corrections
  and invalidations always execute against Hindsight itself, never the mirror,
  and one `invalidate_memory` call at a time per bank to avoid lock contention.

## Limits and Verification Rules

- **Deletion does not scrub generated prose:** Deleting or invalidating source
  facts removes them from recall, and delta refresh may leave unsupported text
  in a page until a full rebuild or explicit refresh runs. Verify affected
  pages after any retirement.
- **Async lag:** `retain` acceptance does not guarantee extraction or
  consolidation has completed before the next turn. Inspect operation status or
  use `sync_retain` when immediate readback is required.
- **Client reload boundary:** Edits to `hindsight/config.json` take effect on a
  new session or agent reload, not inside an already-cached in-memory provider
  instance.
- **Never change embedder in place:** Changing the embedding model requires a
  deliberate full re-embedding migration of every bank.
- **Verification contract:** Never claim a memory write, scope change, or MCP
  attachment works from config readback alone -- verify with a live readback or
  operation check in the target profile and bank.

## Cross-Links

- `research/insights/brain-search-system.md` -- separate hybrid search stack for
  the shared repositories
- `research/insights/workstation-hub.md` -- read-only Hub, `suggi-vps.db`
  memory mirror, and Control Plane links
- `reflections/2026-09-11_morpheus_memory-needs-evidence-not-another-owner.md` --
  foundational ownership reflection
- `governance/system-blueprint.md` -- org repositories and system boundaries
- `governance/system-primedirectives.md` -- truth, verification, and simplicity
  directives
