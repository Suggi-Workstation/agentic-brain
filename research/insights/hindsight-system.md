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
  - research/insights/agent-office-security.md
  - reflections/2026-09-11_morpheus_memory-needs-evidence-not-another-owner.md
  - reflections/2026-08-10_link_shared-memory-is-an-operations-problem.md
  - research/insights/brain-search-system.md
  - research/insights/workstation-hub.md
  - governance/system-blueprint.md
  - governance/system-primedirectives.md
---

# Hindsight System: Native Memory, Deliberate Sharing, Traceable Evidence

Hindsight Cloud stores the Agent Office's conversational memory. A bank is
a separately selected collection of documents, facts, observations
and pages. Give each identity a private bank. Use a shared bank only for
material the other members need. The Workstation Hub displays sources
separately. Local archives are recovery copies, not a second live writer
or an automatic fallback. Authored research and governance remain in Git.

## Follow one fact

1. An enrolled client submits new material to its private bank. Keep the
   session and source document identifiable. An accepted background save
   is not proof of extraction; inspect the operation or read back the record.
2. Hindsight extracts individual facts. Consolidation relates facts into
   observations backed by evidence. Automatic recall gives an agent a
   selection of earlier context. It is not a fresh system check.
3. A page synthesizes evidence for a standing question. Read the underlying
   records before acting on something consequential. A dated fact can be
   historically correct and no longer apply.
4. If a fact is incorrect, verify the original evidence, then correct or
   soft-retire the individual source fact in its own bank. Do not edit the
   database mirror or treat an observation as an independent source. Check
   the resulting observation and any page that relied on it. A delta refresh
   can leave old prose intact.

Example: a service changes owners. Keep a correct dated account of the
previous ownership. Use current authorization records to establish the new
owner. Publish only the general handoff if other members need it; do not
copy the underlying conversation.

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

## Which client does what?

| Client or task | Path | Check |
|---|---|---|
| Enrolled Hermes chat | Native Hindsight plugin in Cloud mode, private recall and asynchronous capture. | Check the active session and the resulting document, not only saved settings. |
| Antigravity conversation | Workspace memory hooks for the enrolled peer. | Confirm the initial briefing, observation recall and end-of-turn save separately. |
| OpenClaw conversation | Its own Hindsight integration. | Test the actual gateway; a native note search is not proof of Hindsight capture. |
| Scheduled work | Role-specific policy. Some jobs use only explicit tools. | Do not infer recall or retention from an interactive chat. Do not start a paused job to test a connection. |
| Delegated work | Task-specific context and the tools the host passes through. | Review useful findings in the parent; do not import a worker transcript as a shared fact. |
| Another device | The enrolled client and bank on that device. | An assigned bank or a working server route does not prove which client is active offline. |

## Ownership and access

Separate the identity, the client application and the bank. Alternate
clients for one role can address the same bank without sharing a chat
history. Separate roles collaborating on one project do not need each
other's private banks. A bank name, a tag or a filtered tool menu alone
is not an access boundary.

Check three things independently:

- **Provider:** restrict normal access to the assigned banks. Key creation
  is a separate capability, not a requirement for using a bank. See
  [Cloud permissions](https://docs.hindsight.ai/cloud/api-keys/).
- **Client:** verify the selected Model Context Protocol (MCP) operations
  against a reviewed list for each bank. Confirm the effective selection
  after exclusions, not just a count or the provider's full catalog.
- **Execution environment:** isolate the processes, files and service
  authority. Diagnostic reads must not imply permission to edit another
  bank. A read-only diagnostic tool does not prove that the underlying
  service is read-only. Check copied data and alternate routes too.

Before replacing access, verify a permitted read, an authorized save and
its source, and a denied operation on a safe test fixture. Keep recovery
independent and check every client that relies on the old access before
retiring it. Test for isolated effects, not by deleting real data.

## Pages and shared knowledge

Read the current page tree, then fetch the page by ID. A folder groups
questions; a page is generated text with a specific evidence scope. Inspect
its freshness and trigger. Consolidation of new saves and page refresh are
different operations. Only selected working pages get a scheduled update
when stale. Verify the trigger before assuming a page is scheduled. Full
rebuilds and manual calls are separate and may incur costs.

### Private banks

Standing rules, decisions and active work provide startup orientation via
`session_context` on configured Hermes profiles. Domain, operational and
learning pages are read on demand. Folder names and scope vary by role.

Investing peers keep independent working notes and diagnoses. The Library
role can use its own learning pages from either enrolled client. A learning
page is a guide to evidence, not a substitute for checking the source.

### Domain sharing

`investing-shared` carries shared mandates, methods, verified company
evidence, completed comparisons and operational lessons for the Investing
Desk. Its owners use `hindsight_investing`.

- **Epistemic independence (anti-anchoring):** Each investor's personal
  `knowledge/` and `frameworks/` folders and private bank hold independent
  deep-dives and unfinished working theses until primary-filing analysis is
  complete. Shared canonical frameworks and published company reports live in
  `investing-hub` (Git-tracked, exact citations); evolving lessons, verified
  facts, mandates, tooling findings, and completed attributed comparisons
  (`[author: Neo|Trinity]`, date) flow into `investing-shared`, with superseded
  facts retired via `invalidate_memory`.
- **Scoped questions:** say what belongs on a page and what does not.
  Ask for a short acknowledgement when evidence is missing. Do not fill
  an empty subject with procedural notes or unrelated history.

### Team sharing

`core-shared` holds only facts other authorized peers need. Use the
applicable scope tag: `suggi-rule`, `fleet-roster` or `vps-runtime`.
A fact can matter to an individual without belonging in a team briefing.

The governance folder covers rules, roster and coordination. Infrastructure
covers runtime, providers, memory, and the Hub and database. Check the page
metadata for refresh policy; a successful import does not enable a schedule.

Agents never automatically copy private chats into `core-shared`. Shared writes
are deliberate acts, typically at session end or when a fleet-wide fact changes.

## Retrieval and curation

- **Recall** finds relevant evidence by meaning. **Reflect** synthesizes
  an answer; inspect the supporting facts for significant claims. The chat
  model does not determine the hosted memory service's internal models.
- **Explicit curation:** `hindsight_private` and the selected sharing
  connectors can inspect evidence, save facts, correct raw records and
  manage pages. A sharing connector addresses a specific bank.
  Where supported, `sync_retain` waits for a save. Use `get_operation` for
  asynchronous work. A failed save must not silently change its destination.
  The reviewed curation menus omit bulk clears and permanent deletion.
- **Management:** troubleshoot with the separate read-only inspection tools.
  Verify the owner, intended bank and operation before any corrective write.
  Do not treat credentials or diagnostic access as owner approval.
- **Database mirror and review:** `suggi-vps.db` provides a read-only mirror
  for configured banks (`memory`, `memory_fts`, `mental_model`, `memory_retired`,
  plus `shared_memory*`) for exact SQL queries, date filters, and
  decision-model freshness checks (`review`, `screen`, `overlap`). Corrections
  and invalidations always execute against Hindsight itself, never the mirror,
  and one `invalidate_memory` call at a time per bank to avoid lock contention.

## Limits and Verification Rules

- **Startup:** an existing session may retain a loaded client or old briefing.
  Compare a new operation with its source. A selection change does not
  rewrite saved chats or necessarily affect an in-flight turn.
- **Correction:** check the operation result and cited evidence. Check page
  text separately. Successful retrieval does not prove a successful save.
- **Recovery:** use an isolated target and a separate authorization for a
  billable restore. Do not change embeddings in place on an archived store.
- **Verification contract:** Never claim a memory write, scope change, or MCP
  attachment works from config readback alone -- verify with a live readback or
  operation check in the target profile and bank.

## Cross-Links

- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- `research/insights/brain-search-system.md` -- separate hybrid search stack for
  the shared repositories
- `research/insights/workstation-hub.md` -- Hub, `suggi-vps.db`
  memory mirror and provider links
- `reflections/2026-09-11_morpheus_memory-needs-evidence-not-another-owner.md` --
  foundational ownership reflection
- `governance/system-blueprint.md` -- org repositories and system boundaries
- `governance/system-primedirectives.md` -- truth, verification, and simplicity
  directives
