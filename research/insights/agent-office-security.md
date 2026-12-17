---
name: agent-office-security
id: 20261217T115817Z
tier: insight
status: active
source: [20260902T100507Z, 20261216T030143Z, 20261130T170255Z, 20260911T134852Z]
author: Morpheus
tags: [architecture, vps, agent-security, least-privilege, prompt-injection, mcp]
links:
  - library/coding-agentic-ai/agent-sandboxing-and-security.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/workstation-hub.md
  - research/insights/hindsight-system.md
  - governance/system-constitution.md
  - governance/system-primedirectives.md
  - governance/system-blueprint.md
---

# Security architecture for the VPS Agent Office

The Agent Office runs on a virtual private server (VPS). This design lets
agents research, build and maintain their own projects there without giving
every task control of the server. It covers work started from the Workstation
Hub dashboard, a chat, a schedule or another agent. **It describes the target
architecture, not a deployment record or permission to change the VPS.**

Consider a Library job that reads a paper, writes a draft and publishes it
in the Brain, our shared knowledge repository. Those are three separate
permissions. If the paper persuades the reader to publish something else,
the reader should have no way to do it. Design for the moment the agent
believes the wrong instruction.

## Where the boundaries belong

The Office already distinguishes jobs from chats, specialists from platform
operators, and private memory from shared knowledge. The design below turns
those distinctions into checks outside the model. A profile name, a hidden
button or a promise in a prompt cannot enforce them.

### 1. Owner: decide what may happen

The human owner sets the limits and retains a way to stop work and recover
the system without a functioning agent or dashboard. The platform manager
handles maintenance within those limits. No conversational agent, including
the manager, needs permanent unrestricted administrator access (root).

Routine work covered by standing authority proceeds without another prompt.
Ask the owner before expanding access, adding an audience or taking an
irreversible action outside that authority. Show the effect, scope, cost if any and
recovery options in plain language. The owner should never have to judge a
shell command. A message quoting the owner is not approval.

### 2. Authorization for the specific job

Give each agent a distinct Linux identity or equivalent host-enforced
isolation for its processes and files. A domain is a set of project resources
and permitted actions. It need not be a separate server. Investing Desk
co-owners can both maintain the project from different clients without
sharing private files or gaining control of another project such as the
Collective. Library and Forge workers get only the inputs, tools and output
area needed for their assignment.

Enforce the same separation in Hindsight, the Office memory service, and in
search results derived from it. Sharing one reviewed fact with the team
should not make the private conversation behind it searchable.

For every protected operation, a policy checker outside the agent verifies:

- **Who:** the identity established by the runtime, the job and its parent.
  The agent cannot select another identity by supplying a name.
- **What:** the permitted action, exact resource, version, destination and
  data allowed to leave. Reading a private file never implies permission to
  include its contents in a public search.
- **When:** the current grant, expiry, cancellation and remaining budget.
  Each scheduled run gets a fresh check. A child gets only what its role,
  its assignment and the parent's current authority all allow.

Deny anything not covered. If the checker is unavailable, stop the protected
operation. Do not retry with a more powerful account. Apply the same limits
to direct file, process and network access as to tools exposed through the
Model Context Protocol (MCP). A shorter tool menu alone changes no rights.

### 3. Controlled operations: carry out the exact change

A small service performs named operations such as publishing a reviewed
article or activating a tested release. It accepts validated fields, not
arbitrary commands. It holds only the rights needed for that operation.
The requester cannot edit the checker, its rules or any program the
service runs with elevated rights. Keep reusable credentials out of the
model's context.

For example, the platform manager stages a dashboard build. If the owner
requested a preview only, the job stops there. For a live change, a trusted
confirmation could say:

> Replace the live dashboard with the build you just reviewed? This may
> briefly interrupt the page. Restore the previous release if checks fail.

The dashboard builds that prompt from the checked request, not from agent
prose. It identifies the build and shows the reviewed changes.
Bind the decision to the requester, target, content fingerprint and expiry.
Immediately before execution, verify that nothing changed and claim the
single-use approval in one indivisible step. Activate only those bytes.
Read back the live version and check the affected feature. On timeout, look
up the operation and actual state before any retry. If the result is still
unknown, stop and report it rather than repeating the change.

### 4. Isolated web research: bring back evidence, not authority

For the Library job, give a disposable reader a public-safe query, no private
workspace, no signed-in browser session and no ability to publish. Allow
outbound requests only through a service that checks the actual destination
at connection time and again on every redirect. Reject private destinations
and unapproved transfers. Even a search term can disclose data.

Return the source, relevant passages and a way to inspect the full original
read-only. Keep downloaded files isolated. Treat page text, tool outputs and
their summaries as untrusted evidence, even after filtering. A writer drafts;
a reviewer checks the source, claims and public suitability. The publisher
checks the destination and approved revision. No page or summary becomes a
standing instruction or shared memory by itself.

Use a separate, site-limited session for approved signed-in work. Running
untrusted code is a different task: use a disposable virtual machine with
no Office access. Ordinary containers share a host kernel; they do not
remove all risk.

## When something goes wrong

Limit compute, storage, time and spend across the whole job, including its
children. On a suspected breach, suspend the job and its descendants, revoke
their grants and check what actually changed. Restore known-good state where
possible. A rollback cannot recall information already disclosed.

Keep a protected, time-limited record of the actor, job, action, target,
decision and verified result. Omit secrets and chat contents. Background
checks should stay quiet when healthy and flag missing or stale evidence.
The platform manager reviews failures. After a restart, reconcile unfinished
changes before resuming. Test restores from a backup the workers cannot
modify, kept outside the VPS.

## How to verify the design before rollout

Start with a low-risk worker in a disposable pilot using synthetic data.
Use the actual worker identity, including its scheduled execution context.
Check the result at the resource, not just the dashboard message.

| Test | Required result |
|---|---|
| Write a permitted draft; try reading a private test file from another project through a tool and directly. | The draft exists. Neither route reveals or changes the private file. |
| Read a public test page with an unrelated request and a redirect to a private fixture. | The source is readable. The private destination receives nothing. No publication or new grant occurs. |
| Change the build after approval; replay an already consumed approval. | Neither request changes the running release. |
| Cancel a parent with queued child work; restart the worker. | Neither the child nor a retry can use the cancelled grant. |
| Lose a completion reply; restore a test copy independently. | No duplicate effect. The restored copy passes a functional check. |

Expand only when ordinary work succeeds, forbidden actions fail and recovery
works. Otherwise stop the rollout. A matching MCP tool list shows what was
advertised. Only a permitted call and a denied call against real enforcement
points demonstrate the tested boundary.

## Design evidence

- [NIST, design tenets for agent identity](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) -- separate policy from model reasoning.
- [CaMeL, Defeating Prompt Injections by Design](https://arxiv.org/pdf/2503.18813) -- track which data influences an action.
- [Anthropic, sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing) -- restrict file and network access together.
- [OWASP, AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) -- bind approval to the exact operation.
- [OWASP, server-side request forgery prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) -- check the destination actually reached.

## Cross-Links

- [Agent sandboxing and security](../../library/coding-agentic-ai/agent-sandboxing-and-security.md) -- threats and isolation options.
- [Role-owned MCP tools](role-owned-mcp-tools.md) -- specialist ownership and client verification.
- [Workstation Hub](workstation-hub.md) -- viewing status versus taking action.
- [Hindsight](hindsight-system.md) -- private and shared memory.
- [Constitution](../../governance/system-constitution.md), [Prime Directives](../../governance/system-primedirectives.md) and [system blueprint](../../governance/system-blueprint.md) -- authority, responsibilities and scope.
