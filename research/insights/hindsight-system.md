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

Hindsight supplies durable conversational memory through a private bank per
role and deliberately shared banks for cross-role work. The fleet is moving
from self-hosted Hindsight to Hindsight Cloud. Each client chooses its
backend; a second bank of the same name elsewhere is a transfer copy, not a
synchronized replica. The source deployment and its model settings below
apply only to clients still using it. Authored research and governance
remain authoritative in the repositories.

## Transfer and evidence checks

Use the native archive for a whole-bank transfer. Preserve a dated source
snapshot and track the running operation separately from the destination.
Do not overwrite a populated target. An accepted cancellation can coexist
with further writes. Observe progress over separated samples before
considering any recovery. A watcher exiting is not proof the worker stopped.

Reconcile the source and destination by document, chunk, fact, observation
and source link, not just totals. Identify documents without extracted facts
separately. Check page paths, descriptions, queries, bodies and their cited
evidence after identifier remapping. Record pre-existing gaps separately.
A summary is a useful index, not a replacement for the cited text. Splitting
archives by file count can separate observations from their evidence.

Keep page triggers and automatic consolidation off on the restore target.
Reconcile intervening writes once, then verify the actual client's read and
save path before retiring the source. Never infer automatic capture from a
page read. Verify private and shared routes independently; a dashboard label
is not a client switch. A copy left offline is not a second live writer.

[Cloud billing](https://docs.hindsight.ai/cloud/billing/) separates imports
from normal saves, even when both appear under Retain. Importing computed
facts can still involve indexing and a charge. Distinguish source tokens,
file size, records processed and credit remaining. Do not assume a second
submission is a free retry.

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
              folder-organized knowledge pages

Repository search and authored Git artifacts remain separate.
```

Separate bank ownership from hosting. A name selects data; it is not proof
that a client may only access that data. Check actual access boundaries.

## Role Boundaries

| Role | Automatic memory | Explicit personal tools | Shared memory | Enrollment boundary |
|:--|:--|:--|:--|:--|
| Core agent profile | Own `private-<profile>` bank + standing briefing pages in `session_context` | Native retain, recall, reflect, page read; `hindsight_private` curation MCP | Native `hindsight_shared` MCP bound to `core-shared` | Explicit profile configuration |
| Persistent subagent / task-runner profile | Own `private-<profile>` bank | Native personal tools | Not configured by default | Own profile, bank, and task scope |
| Temporary delegated worker | Governed by host delegation config | Only tools/context passed in | None inferred from parent | No automatic bank creation |
| Off-host agent | Its own configured bank and backend | Runtime-specific | Requires explicit enrollment | Membership alone does not enroll |

## Knowledge Pages and Folder Architecture

Hindsight pages are service-managed, not workspace files. The source
layout uses the following settings. Check the individual bank and trigger
before describing a hosted page as scheduled or current:

- `fact_types: ["observation"]` (synthesizes from consolidated observations)
- `exclude_mental_models: true` (pages never reflect on sibling pages)
- `mode: "delta"` for incremental edits. A separate full refresh is a
  different operation. Source pages use daily windows and a distinct
  weekly rebuild schedule. Restored pages can have no automatic schedule.

### Private banks

Standing rules, decisions and active work provide startup orientation via
`session_context` on configured Hermes profiles. Domain, operational and
learning pages are read on demand. Folder names and scope vary by role.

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
- `private-cato` belongs to one commander, not one model or one runtime.
  The two harnesses use the same project files and skills at separate times.
  Direct chat histories stay separate. Both must address the same active
  bank. Read-only page access is useful during transition, but does not
  provide automatic capture or recall.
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
  MCP) organizes shared investing
  knowledge into four folders holding twelve living delta pages
  with observation evidence, independent of other mental models:
  `01-Mandates-and-Portfolios/`, `02-Investing-Craft-and-Frameworks/`,
  `03-Companies-and-Disagreements/` and `04-Runtime-HUD-and-Data/`.
  Inspect the tree for the current questions and schedules.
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

The governance folder covers rules, roster and coordination. Infrastructure
covers runtime, providers, memory, and the Hub and database. Check the page
metadata for refresh policy; a successful import does not enable a schedule.

Agents never automatically copy private chats into `core-shared`. Shared writes
are deliberate acts, typically at session end or when a fleet-wide fact changes.

## Filesystem and Persistence Map

The source stack holds its own database and model cache. `P` below means
one Hermes profile directory. Cloud persistence is managed by the provider.

| Path | Responsibility | Handling |
|:--|:--|:--|
| `/srv/hindsight/compose.yaml` | Defines PostgreSQL (`pgvector/pgvector:pg18`) and Hindsight API (`ghcr.io/vectorize-io/hindsight:1.3.2`), digest-pinned, mounts, non-secret model settings, resource limits | Deployment source of truth; inspect before changes |
| `/srv/hindsight/data/postgres/` | PostgreSQL storage for documents, facts, entities, vectors, observations, pages, and operations (mounted to `/var/lib/postgresql/18/docker`) | Authoritative mutable memory store; never treat as cache |
| `/srv/hindsight/cache/` | Model cache mounted to `/home/hindsight/.cache` | Reusable disk cache |
| `P/config.yaml` | Selects `memory.provider: hindsight` and defines `mcp_servers.hindsight_private` / `hindsight_shared` | Profile-owned Hermes config |
| `P/hindsight/config.json` | Personal bank ID, `session_context` briefing page IDs, capture/recall policy, scope tags, budgets | Read at session initialization; not inherited from global YAML |
| `P/state.db` | Hermes conversation history and FTS store | Separate from Hindsight |

The client integration is the catalog `hindsight` plugin installed per profile
at `P/plugins/hindsight/`.

## Source deployment models and retrieval pipeline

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
| Reflect | Sonnet 5.5 at `xhigh` on the source | Synthesizes answers across evidence |
| Page / model refresh | Sonnet 5.5 at `xhigh` on the source | Updates knowledge pages |

Hosted services choose their own internal implementation. Do not infer the
memory engine from the model selected for chat. Repository search remains
separate; see `research/insights/brain-search-system.md`.

## Capture, Recall, and Cross-Session Scope

- **Mode:** The native plugin uses `local_external` for a self-hosted
  API or `cloud` for the hosted service. The following capture and recall
  settings describe the automatic Hermes path, not read-only page clients.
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

- **`hindsight_private`** (curation profiles): bound to `/mcp/private-<profile>/`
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
- **Database mirror and review:** `suggi-vps.db` provides a read-only mirror
  for configured banks (`memory`, `memory_fts`, `mental_model`, `memory_retired`,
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
- `research/insights/workstation-hub.md` -- Hub, `suggi-vps.db`
  memory mirror, and Control Plane links
- `reflections/2026-09-11_morpheus_memory-needs-evidence-not-another-owner.md` --
  foundational ownership reflection
- `governance/system-blueprint.md` -- org repositories and system boundaries
- `governance/system-primedirectives.md` -- truth, verification, and simplicity
  directives
