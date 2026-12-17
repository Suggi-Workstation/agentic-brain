---
name: evolving-agentic-harness
id: 20261210T042629Z
tier: insight
status: active
source: []
author: Morpheus
tags: [harness-engineering, context-engineering, workspace, learning-loop, memory, skills, architecture]
links:
  - research/insights/agent-office-security.md
  - research/insights/harness-engineering.md
  - research/insights/context-engineering.md
  - research/insights/agent-evolution.md
  - research/insights/skill-bloat-and-pitfall-placement.md
  - research/insights/hindsight-system.md
  - research/insights/workstation-hub.md
  - library/coding-agentic-ai/agent-harness-design.md
  - governance/system-constitution.md
  - governance/system-primedirectives.md
---

# Evolving Agentic Harness -- Workspace and Learnings Architecture Blueprint

An agent harness is the software around a model: it supplies context,
tools, memory and checks. In the Agent Office the durable parts live in
versioned workspaces, reviewed skills and scoped memory. This blueprint
explains how an agent can learn across sessions without making every
prior suggestion a new rule. Research patterns are design inputs, not
permission to change the fleet.

## Core Principle: Agent = Model + Harness

Foundation model weights stay fixed during deployment; every persistent
improvement in reliability, domain judgment, or efficiency happens in
the harness (context layout, tools, memory, skills, verification gates,
and evaluation loops). Frontier lab results confirm that harness design
frequently outweighs prompt wording: OpenAI reported that retained
reasoning and context compaction raised GPT-5.6 Sol on ARC-AGI-3 from
13.3% to 38.3% while cutting output tokens 6x, and Recuris (2026) lifted
long-horizon task success by +15.6 to +32.2 points on frontier models by
coupling working memory with validation-gated skill memory.

## Lab and Research Convergence (2025-2026)

| Source | Key Finding | Architectural Requirement |
|:--|:--|:--|
| OpenAI (Harness Engineering, Feb 2026; Codex Customization; Self-Improving Tax Agents, May 2026) | Monolithic `AGENTS.md` files rot fast and turn guidance into non-guidance; production practitioner corrections become eval hills to climb. | Keep `AGENTS.md` lean (~100 lines) as a map/table of contents pointing to structured docs; enforce mechanical invariants rather than prose micromanagement; turn production failures into regression tests. |
| Anthropic (Effective Context Engineering, Sep 2025; Harness Design for Long-Running Apps, Mar 2026; Scaling Managed Agents, Apr 2026) | Harnesses encode assumptions that go stale as models improve; compaction alone suffers context anxiety; self-grading suffers confirmation bias. | Decouple stable interfaces from mutable scaffolding; use structured handoff artifacts + clean resets on long runs; separate planner, generator, and independent evaluator. |
| LangChain (Anatomy of an Agent Harness, Mar 2026; Better Harness, Apr 2026; Deep Agents Remember, Oct 2026) | Context rot degrades accuracy as windows fill; hill-climbing overfits without holdouts. | Combine five context-rot defenses (tool-output offloading, compaction, progressive-disclosure skills, isolated subagents, plain-file long-term memory); validate harness edits on optimization + holdout splits, one scoped change at a time. |
| VaG -- Verifier-as-Gatekeeper (arXiv 2608.05810, Sep 2026) | Ungated skill growth hits a capability-contamination tipping point `k*` where performance drops; post-hoc rollback recovers only 17% because later skills inherit flawed reasoning. | Gate skill admission BEFORE commit with three orthogonal checks (structural validity, behavioral harmlessness, semantic consistency) plus marginal-gain pruning; small gated pools (~5x smaller) outperform ungated accumulation and transfer across backbones. |
| Recuris (arXiv 2608.24876, Aug 2026) | Long histories obscure task state and trigger wrong skills; patching whole memory files causes collateral regressions. | Couple explicit Working Memory (verified task state) to Experiential/Skill Memory; localize each failure to one component and apply a scoped, validation-gated patch. |
| HarnessEvolve (arXiv 2609.00829, Sep 2026) and HCL (arXiv 2608.19013, Aug 2026) | Naive self-evolution causes credit-assignment failure, shortcut learning, and harness-level forgetting. | Separate execution from evaluation/evolution; enforce a Quality Gate (no prompt bloat, no leakage) and Performance Gate (no regression on recent/held-out tasks) before committing updates. |
| Google DeepMind + Mila (arXiv 2610.25858, Oct 2026) | Global edits to shared prompts/workspaces interfere with unseen tasks; surface embedding similarity causes retrieval collision across workflows. | Isolate task-specific updates into scoped skills/files; condition memory retrieval on explicit tags, scopes, and task state rather than raw similarity alone. |
| ReHarness (MIT + Meta, arXiv 2610.12668, Oct 2026) | Append-only memories accumulate stale or overgeneralized claims under distribution shift. | Pair forward read/write with backward revision: use each new trajectory to edit or invalidate stale retrieved facts in place. |
| KEEL (arXiv 2610.34043), AEL (EMNLP 2026), MemEvolve (ICML 2026), BAVAR (2026) | Mixing procedures with raw lessons bloats prompts; solo reflection endorses ~11% of execution mistakes; checking everything exhausts context. | Separate reusable Expertise (`frameworks/`, skills) from Corrective Lessons (`LEARNINGS.md` -> `knowledge/`); diagnose before prescribing; concentrate strict verification on high-failure-risk claims and persistent-state writes. |

## The Ideal Six-Layer Workspace and Harness Architecture

Every persistent agent runs cleanly on six strictly separated layers,
portable across harnesses (Hermes, Antigravity, OpenClaw, Codex) because
the durable state lives in plain text files, git history, SQLite
registers, and external structured memory rather than model weights.

```text
Layer 1: Stable Principles & Identity (rarely changed, human-approved)
  SOUL.md              -- Voice, Prime Directives, Special Directive
  IDENTITY.md          -- Immutable Purpose + 5-lens versioned capability log
  identity/            -- Archived prior IDENTITY.md versions (append-only)

Layer 2: Operating Map & Live Authority (small, always loaded at start)
  AGENTS.md            -- Concise map (~100-160 lines): precedence, hard gates,
                          layout, retrieval pointers, R-series invariants
  suggi_decision (SQL) -- Live human standing decisions (level 2 authority;
                          append-only replacement, never silent edit)
  agent_decision (SQL) -- Scoped self-decisions with expiry/review_by

Layer 3: Working Memory & Task State (mutable per session / handoff)
  TASKS.md             -- Active queue, priorities, and handoff state
  memory/YYYY-MM-DD.md -- Concise dated Schoen Loop (A)-(E) episodic record

Layer 4: Curated Domain Knowledge vs. Reusable Expertise (KEEL split)
  LEARNINGS.md         -- Staging inbox ONLY for unpromoted lessons
  knowledge/           -- Permanent, deduplicated domain notes (updated in place)
  frameworks/          -- Reusable checklists, templates, and analytical methods

Layer 5: Progressive-Disclosure Skills (loaded on demand, pre-commit gated)
  skills/ or .agents/skills/ -- Short trigger first; put the repeatable
                                procedure in the skill and deep recipes in
                                references/

Layer 6: External Consolidated Memory & Hybrid Search
  Hindsight private    -- Eligible turns -> observations -> scoped pages
                          refreshed according to each page's trigger
  Hindsight shared     -- Deliberate, single-tag fleet-wide facts only
  suggi_vps_db         -- Exact SQL, read-only memory mirror, hybrid search,
                          overlap/contradiction/staleness decision checks
```

### Layer Separation Rules

- **Map, not encyclopedia:** `AGENTS.md` stays a navigational map plus
  non-negotiable invariants (WHAT must hold). Multi-step workflows
  (WHEN and HOW) belong in progressive-disclosure skills, never copied
  into `AGENTS.md` (contract-procedure separation, R8).
- **Plain files over hidden state:** Keeping identity, tasks, knowledge,
  and frameworks in git-tracked 7-bit ASCII Markdown guarantees model
  and harness portability, clean diffs, and mechanical linting.
- **Expertise vs. corrective lessons:** Reusable procedures live in
  `frameworks/` or `skills/`; verified domain facts and scar lessons
  enter `LEARNINGS.md` and promote into `knowledge/` (or edit an
  existing note in place via `overlap` check) only after primary
  evidence verification.
- **Living summaries over raw transcripts:** Use observations and narrow
  briefing pages for orientation. Recheck a stale summary against primary
  evidence. Scheduled refresh is selective, not blanket recomputation.

## The Ideal Four-Phase Learnings and Evolution Cycle

### Phase 1 -- Preflight (Ground Working Memory Before Acting)

1. Verify workspace integrity, git cleanliness, and un-truncated core
   anchors (`SOUL.md`, `AGENTS.md`).
2. Load live authority from `suggi_decision` (and own unexpired
   `agent_decision`) so standing rules win over stale memory.
3. Orient via external memory briefing pages (`session_context` or
   `get_page_tree`) and recent fleet logbook entries since cursor.
4. Scan recent `errors.log` for recurring rule violations (`>=3x`) so
   active failure classes stay in Working Memory before task execution.

### Phase 2 -- Grounded Execution (Working Memory + Offloading)

1. Maintain explicit task state (`todo_list` / `TASKS.md`) so skill and
   tool selection is grounded in current verified state (Recuris), not
   drifting conversation length.
2. Offload large tool outputs to scratch files; delegate noisy parallel
   work to isolated subagents returning concise verified summaries.
3. Verify external side effects against real tool receipts, test runs,
   or readbacks before claiming completion (R23).

### Phase 3 -- Evidence-Gated Capture and Backward Revision

At session-end or cycle completion:

1. **Schoen Loop (`memory/YYYY-MM-DD.md`):** Record facts (A), R5 root
   causes (B), surprises (C), structural gate added or `no gate
   warranted` (D), and read-proof (E).
2. **Anti Self-Confirmation Gate:** Never promote a hunch or self-rated
   success into `knowledge/`, `frameworks/`, or a skill. Every promoted
   lesson requires a primary source, test output, git diff, or
   independent evaluator check (defeating solo reflection's ~11% error
   endorsement rate).
3. **Deduplicate and Revise Backward (ReHarness):** Before writing a new
   note or retaining a new fact, run `overlap` / `review` against
   existing notes and mirrored memories. Update contradicted notes in
   place and soft-retire (`invalidate_memory`) superseded raw facts with
   a dated reason rather than appending conflicting twins.
4. **Honest Identity Versioning:** Re-read the five evolution lenses in
   `IDENTITY.md`; archive and bump ONLY on a real capability, scar, or
   domain expansion -- absence of a version bump is signal, not failure.

### Phase 4 -- Pre-Commit Gated Harness and Skill Evolution (VaG / HarnessEvolve)

Never allow ungated background rewriting of skills or governance:

1. **Failure Localization:** Trace a concrete failure to one specific
   skill, gate, or retrieval rule (diagnose before prescribing).
2. **Three-Critic Pre-Commit Gate (before any skill/harness change):**
   - *Structural validity:* ASCII, valid frontmatter, clear trigger and
     compliance with the current inline skill budget. Put deep recipes in
     `references/`.
   - *Behavioral harmlessness:* Does not break unrelated tasks, widen
     blast radius, or duplicate an existing rule (`R8`).
   - *Semantic & regression check:* Verified on a real test cycle or
     held-out example (one scoped change at a time; R12).
3. **Scope-Locked Rollout:** Shared skills require explicit approval.
   Verify the exact deployed copies, restore their read-only state and
   check that the receiving client can still use the procedure. File
   permissions against accidental edits are not a complete trust boundary.
4. **Periodic Simplification (Anthropic Managed Agents lesson):** When
   frontier models upgrade, audit workarounds and bloated guardrails and
   delete scaffolding that the model now handles natively.

## Applying the design in the Agent Office

Separate the parts of a change that need different evidence:

| Work | What to check |
|---|---|
| Agent operating map | Keep `AGENTS.md` lean without dropping authority, lifecycle, retrieval or safety checks. Retain the approved workspace layout. |
| New learning | Require a primary receipt and compare it with prior knowledge before promotion. Revise overlapping advice instead of cloning it. |
| Skill change | Apply the current skill size limit and run the harness checks. Try a related task that should not change. Check the actual role and client, not just the author's copy. |
| Retrieved record | Distinguish an active decision from a memory of a discussion. Check the register or the primary artifact. A model's confidence cannot grant authority. |
| External document | Use Office Research for public material. A result is input to a task, never permission to install software, share memory or publish. |
| Another client | Test the same authorized task and an expected refusal through that client. Sharing a workflow does not confer administrator access. |

For instance, if a research procedure starts returning incomplete articles,
keep the source URL and identify the failing stage. Check discovery,
extraction and display limits separately. Test a known article and one
with missing content. Promote a change only if the first works and the
second reports its gap rather than presenting a partial extract as a full
read. A safety refusal is not an invitation to add another retrieval path.

## Limits

- This blueprint covers non-parametric harness evolution around frozen
  models; it does not cover fine-tuning or RL weight updates.
- Automated eval gates cannot replace human judgment on value, taste,
  or irreversible authority boundaries -- Suggi remains the approval
  gate for governance, shared skills, and architectural direction.
- Any scaffolding added to compensate for a model limitation should be
  re-evaluated when switching to a stronger backbone and retired if no
  longer needed.

## Cross-Links

- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- `research/insights/harness-engineering.md` -- safety guarantees come
  from the harness, not the model alone.
- `research/insights/context-engineering.md` -- token-budget and prompt
  curation principles.
- `research/insights/agent-evolution.md` -- versioned, archived
  `IDENTITY.md` capability tracking.
- `research/insights/skill-bloat-and-pitfall-placement.md` -- keeping
  inline skills lean and routing deep recipes to `references/`.
- `research/insights/hindsight-system.md` -- external memory banks,
  observations, and living delta pages.
- `research/insights/workstation-hub.md` -- unified multi-harness Hub,
  `suggi-vps.db`, and decision-model review tools.
- `library/coding-agentic-ai/agent-harness-design.md` -- foundational
  Library reference on harness design.
- `governance/system-constitution.md` -- fleet authority hierarchy.
- `governance/system-primedirectives.md` -- Eternal Anchors and Special
  Directives.
