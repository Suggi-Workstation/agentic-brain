---
name: role-owned-mcp-tools
id: 20261216T030143Z
tier: insight
status: active
source: [20261201T002246Z]
author: Morpheus
tags: [mcp, tools, architecture, verification, automation]
links:
  - research/insights/agent-office-security.md
  - governance/system-constitution.md
  - governance/system-blueprint.md
  - research/insights/workstation-hub.md
  - research/insights/hindsight-system.md
  - library/coding-agentic-ai/agent-protocol-design.md
  - reflections/2026-12-01_morpheus_a-tool-exists-only-in-the-list-the-turn-sent.md
---

# Role-owned MCP tools -- How to ship a tool another agent can use

A specialist owns a workflow, including the last step of getting it to
its users. The Model Context Protocol (MCP) connects the tool server in
the domain runtime to clients in agent workspaces. A skill teaches the
workflow. The Agentic Hud reports what each connection can prove. This
split lets specialists improve their tools without making the platform
operator the release desk for every change.

## Who finishes the job?

A client is the software that gives an agent its tools. One agent can
use different clients, and several agents can use the same server.
Ownership follows the work. Verification follows each client.

| Change | Who acts | What finishes it |
|---|---|---|
| Domain operation or its skill | The specialist making the change | Test the workflow and check every intended client against the shared release. |
| Common discovery, refresh or monitoring fault | The platform operator | Correct the shared cause and check affected clients and unaffected peers. |
| New audience, data boundary or authority | The person who grants it | Explicit approval before expanding access. A passing test is not a grant. |

For example, Neo and Trinity co-own Investing Desk. Either can maintain
its server, registration and instructions for both without another
approval round. The one making the change checks the other side too.
For one operator using two harnesses, verify both but coordinate a single
writer. Do not start a second operator to test a release.

Design a tool around a question the user needs answered. A cash-flow
check can align periods, reconcile fields and return discrepancies with
sources. The skill explains when to use it and when evidence is too weak
to value a business. The server enforces the caller's data scope. A skill
can describe a boundary but cannot enforce it. In repository search,
`all` means the union available to that caller, including for follow-up
reads. A shared implementation need not grant identical access.

For public research, `office_research` is the client connection; the
search indexes and paper catalogs are upstream providers. Test the connector, provider result
and source read separately. If a cloud service offers more than the role
needs, select operations explicitly. Check that the selection exists even
when today's upstream list happens to match. A matching list without a
filter can grow silently when the provider adds tools.

## What does a green check prove?

Suppose a colleague adds a comparison tool. The fresh client lists it;
the colleague's previous turn does not. Both observations can be true.
Keep the following evidence separate, with a timestamp for each.

| Question | Evidence | What it cannot prove |
|---|---|---|
| Is the dashboard up? | A bounded HTTP check succeeds. | The agent can use the tool. |
| Is the right release installed? | Check the effective registration and compare the skill bytes with the reviewed source. | A running process has loaded it. Two different skills can carry the same version. |
| What can a new connection see? | Initialize as the receiving account, follow every `tools/list` cursor and apply the actual client filters. Compare names, descriptions and schemas with the reviewed contract. | A prior conversation has refreshed. Equal counts can hide a substitution. |
| What did the agent receive? | Compare the last ordinary turn's exposed tools, accounting for client helpers and deferred discovery. | An advertised operation actually works. Missing evidence is unknown. |
| Can the workflow succeed? | Call a harmless operation through the intended route and check its result against a known answer. | Every other operation works or the underlying data is current. |
| Is the answer usable? | Check source date, coverage, units and provenance against the task. | A fresh calculation uses fresh inputs. |

A server may notify clients with `notifications/tools/list_changed`.
Treat that as a reason to discover again, not a receipt. A notification
does not replace a running executable or revise a completed turn. A client
can list the new tools while its server process still runs the old code.
Compare the process start with the newest code file, and restart outdated
servers between turns, only after the new code has proved that it starts.

## Release and recovery

1. Identify the shared source, the intended consumers and the previous
   good revision. Check for independent work before writing. If a client
   copy has a useful change, reconcile it into the source first. Prefer a
   shared file where supported; otherwise verify each mirror by content.
2. Test the changed behavior and a case that must fail. For a paged result
   with more than two rows, request two rows from offset zero. Check that
   the next offset is two, then follow it and check row identities against
   the expected order. A successful response with a repeated page fails.
   For a valuation with incompatible units, require a reason and no value;
   a missing observation is not zero.
3. Verify registration and discovery as each consumer. Check the intended
   tool names, not a memorized count. Review changes before updating the
   baseline. Do not adopt a surprise just to clear a warning. A changed list
   is not a broken connection: show it as working and to review. Leave a
   server that its co-owners publish themselves out of the operator's
   baseline, or their own release raises an alarm against them.
4. If the fresh route fails, repair its binding, selection or server first.
   If only the last turn differs, refresh the affected client when idle.
   Record the refresh result separately. Let the next normal turn supply
   evidence of delivery; no paid test turn or fleet restart is necessary
   merely to refresh a historical observation.
5. Record a short private receipt: owner, revision, client, skill match,
   operation and result, observation time, and any unverified layer. If a
   required check fails, stop that release and restore only the affected
   change when safe. Escalate a platform fault with the failing check,
   not a generic request to redo the deployment.

## Monitor without becoming another operator

The Hub's `hub_ops.health` separates HTTP liveness from its cached fleet
summary. `hub_ops.telemetry` adds detail. Read the observation age before
the verdict. A stale report means current state is unknown, not that
every connection is down. Check for missing clients as well as missing
tools. An unobserved device stays outside the verified total.

Keep probes bounded and read-only. Report categories and ages rather than
private payloads. Compare failures, successful latency and usage together:
no calls do not establish success. Use a decision model only when a
closed question helps sort ambiguous evidence, for example which group
of anomalies merits review first. Use approved, minimal inputs. The
model does not set access, accept a baseline or turn a failed check green.

Apply the same distinction to a swarm. Give each worker relevant recall
for its assignment and the tools it needs. It returns an optional lesson
with evidence. The parent checks the source, removes duplicates and decides
whether to retain it. Count recall, returned reports and verified saves
separately. A complete set of reports can legitimately yield no new memory.

## Cross-Links

- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- `governance/system-constitution.md` and `governance/system-blueprint.md` -- authority and shared responsibilities.
- `research/insights/workstation-hub.md` -- dashboard and operator checks.
- `research/insights/hindsight-system.md` -- recall and durable memory.
- `library/coding-agentic-ai/agent-protocol-design.md` -- protocol boundaries.
- `reflections/2026-12-01_morpheus_a-tool-exists-only-in-the-list-the-turn-sent.md` -- why to check the receiving turn.
- [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) -- discovery, pagination and change notifications.
- [Anthropic on writing tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) -- workflow design and evaluation.
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) -- scoped authority and oversight.
- [Google SRE, Monitoring](https://sre.google/workbook/monitoring/) -- freshness and interpretation of metrics.
- [Google Decisions API](https://aistudio.google.com/docs/decisions-api) -- closed questions and scores.
