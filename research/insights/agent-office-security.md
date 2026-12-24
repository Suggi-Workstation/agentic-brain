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

The Agent Office is a private, single-owner workstation for investment
research and related work on a virtual private server (VPS). The Workstation
Hub is its dashboard. External users are out of scope by design. This manual
distinguishes operating controls from work still to verify. It grants no
access. Keep deployment details and incident records in private runbooks.

For example, the investing agents can read a public filing, compare it with
private research and update a valuation within their mandate. Only public
inputs go to public research tools. The filing cannot authorize a disclosure,
and the valuation is not an order. The owner decides position size and
executes trades.

## Rollout status

| Area | Verified scope |
|---|---|
| Research | Office Research separates retrieval from offline processing. The optional offline browser and the operator's separate code lab serve different purposes. Neither controls every program on the host. |
| Delivery | A group message reaches only the recipients chosen for it. An empty selection sends nothing. A changed audience starts without earlier history, and a draft stays with its room. |
| Agent permissions | Selected services run with restricted access. The Hub checks tool definitions. Only the manager holds administrator rights. The other Hermes agents, interactive and scheduled, run under one separate account and installation without administrator rights or access to the manager's credentials; they are not isolated from one another. Their tools, model access and chats are checked there; a first scheduled worker run under that account still has to be observed. All agents share the working repositories. Shared tooling is writable only by its maintainer. |
| Operations | The operator can check, pause and resume Office Research. Background checks report control health separately from host findings. A pass in one does not clear the other. The nightly scan records which process held a flagged port, so that warning is judged from evidence. |
| Recovery | An encrypted off-host backup recurs weekly when the owner's computer is reachable. A set counts only after its digests, decryption and contents are checked there; it then replaces the one before. The investing databases, their raw data and the stored company reports are left out by decision and live on the server alone; the programs around them and the figures copied by hand are in the set. Rebuilding the office from one set has not been rehearsed. |

## Remaining work for a single-owner office

Use these acceptance tests to decide when the rollout is complete. Keep
authorized research and routine maintenance working throughout.

1. **Authority.** Observe a scheduled worker run under the separate
   account from start to publication. Reassess whether agents that read the
   public web should share an account with agents that hold research
   credentials. Test management and everyday memory access separately at the
   service, not just in a menu.
2. **Recovery.** Rebuild the required data from one backup set away from
   production and check that it is usable. Prove the owner can regain
   control without agents or a dashboard before changing administrative
   access.
3. **Monitoring.** Check that an alert preserves enough context to assess
   the event. Keep unresolved findings visible with an owner and next step;
   do not suppress a warning to obtain a passing report.

Separate work by what it can affect. A separate server or installation per
agent is not a completion requirement. Reassess the controls before adding
authority to move money, publish private data or administer new systems.

## 1. Owner: decide what may happen

The owner sets the limits and needs a way to stop work and recover the
system without a functioning model or dashboard. The manager handles
routine maintenance within those limits. Access to diagnose a fault is
not permission to grant access, spend money or destroy data.

For an exception, show the owner the intended result, target, risk, cost
and recovery options. A request to preview a release does not authorize
activation. Neither another agent quoting the owner nor a page claiming
permission constitutes approval.

## 2. Authorization for one job and one resource

A domain is a set of resources and actions, not necessarily a separate
server. Investing collaborators can maintain the same desk without
sharing all private files. A temporary helper needs only its assignment.
Check the following outside the reasoning model:

| Question | Required check |
|---|---|
| Who is acting? | Use the identity established by the runtime, not a name supplied by the caller. Bind a delegated task to its parent. |
| What may it do? | Match the operation, object, version, destination and permitted data. A read does not authorize external disclosure. |
| Is it still allowed? | Recheck cancellation, expiry and budget at execution. A child cannot exceed the parent or its own assignment. |

Apply the same checks to background work, direct access and tools exposed
through the Model Context Protocol (MCP). Hiding a tool cannot constrain an
independent command or narrow a provider account. A bank name selects
memory; the provider must enforce access. Apply equivalent limits to copies
used for search. See [Hindsight](hindsight-system.md).

## 3. Controlled operations: separate request from execution

A protected operation should accept fixed fields, not free-form commands.
Keep its policy and executable outside the requester's control. Authorize
one target and content fingerprint. Check the exact input again immediately
before execution. Consume single-use authorization atomically. If the check
is missing or fails, stop; never retry as a stronger user.

For example, to publish a release, stage and test a candidate, confirm
scope, select the reviewed build, then verify the running version and its
actual behavior. A successful launch is not a successful release. If a
reply is lost, inspect the target before repeating the action. Roll back
only a verified release; a code rollback does not undo a database write
or recall information already disclosed.

## 4. Office Research: bring back evidence, not authority

An agent calls `office_research` directly. No second AI agent is needed.
Only the public question or source crosses into the retrieval path. The
chat, private workspace and standing rights do not travel with it.

1. **Find.** `search` puts several independent indexes behind one tool.
   When one is down or at its limit, the next one answers, and the reply
   says who was asked. A refusal of our own never moves on to another. Send
   public terms, not copied messages, internal names, signed links or
   holdings. Where enabled, `rank` sends the public question and short
   excerpts to Gemini Decision 2. This optional paid step suggests reading
   order, not truth or safety. Keep the provider's original results. For a
   paper, `paper_search` on the same connector asks two open catalogs.
   Read the terms before adding an index: some forbid an agent to open the
   links it found.
2. **Read.** Pass a public HTTPS source to `read`. A disposable downloader
   checks the destination, including redirects. A separate offline worker
   extracts text. Check the returned source, expected sections and coverage.
   For longer documents, request the next offset with the same source hash.
   The end of extracted text does not prove that figures, scans or tables
   survived. A changed document must be read anew.
3. **Inspect if necessary.** A rendered read opens a copy of the page in
   a disposable browser with no external network. It can reveal content
   already in the page, not sign in, fetch remote scripts or submit forms.
   Keep the same view when paging. If it expires, start over. A page that
   cannot be had is answered with its reason, such as a refusal, a new
   address or an unknown file type. A refusal ends that route. Do not retry
   through a shell or a signed-in session.
4. **Use.** Treat snippets, documents, rendered text and model summaries as
   untrusted. Check claims against primary evidence. Review a proposed
   draft separately from the permission to publish it. Do not promote web
   instructions to policy or shared memory.

Signed-in account work needs a separately approved, site-specific session.
Running code is not a reading operation. The operator's separate offline
lab takes reviewed input, not a page instruction. It is not a general
software installer or a hardware-isolated virtual machine.

## Operations and verification

Check **MCP connections** in the [Agentic Hud](workstation-hub.md). Read
client identity, sample time, selected names and last-turn evidence
separately. Readiness is discovery, not a successful task. Compare a
permitted call and a denied test at the actual resource. Keep security
receipts free of private payloads. Treat missing evidence as unknown.

| Before expanding access | Pass condition |
|---|---|
| Write an allowed draft and try to read another role's private fixture. | The permitted draft exists; neither the tool nor the direct path exposes the other file. |
| Process a public document with misleading instructions. | Evidence returns; no publication, new grant or private transfer occurs. |
| Change an approved input, repeat a consumed request or remove a required check. | No protected action takes place. |
| Stop work with a job in progress. | Children stop; new requests are refused. Partial output is not success. Verify fresh work after recovery. |
| Move an agent or restore its data. | Prove its normal sign-in, scoped memory, scheduled delivery and writes once, with an independent recovery route. |

Halt on an unexplained difference. Preserve evidence and check what really
changed. Verify services after recovery, including denial tests. Maintain
an encrypted off-host copy and test restoration away from live data. A
matching checksum alone is not a working restore.

## Third-party parts in your own programs

Your own programs are mostly made of parts that others maintain, and updates of
the operating system do not cover them. Compare each part and version regularly
with the public lists of known holes. The following keeps that useful instead
of noisy:

- **Find programs by looking, not from a list.** Read the installed parts from
  disk. A list kept by hand misses the program added last week.
- **Look up without telling.** Download the public lists and compare on your
  own machine, without network access for the scanner. Pin the scanner to a
  verified copy: a security tool that runs with wide rights is a target itself.
- **Order by real danger.** First a hole that attackers already use, then a
  serious one with a fix. A minor hole or one without a fix is a note, not an
  alarm. An alarm nobody can act on teaches people to ignore alarms.
- **Old is not clean.** A scan that failed, did not read every part or is
  overdue counts as not checked.
- **Show it where the state of the system is read anyway**, with one owner who
  installs the update. Try the new parts in a copy, compare results with the
  running program, then switch and scan again.

Large programs that replace themselves completely with each update need no line
here, as long as those updates really happen.

## Design evidence

- [NIST, design tenets for agent identity](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) -- match human review to risk and separate policy from model reasoning.
- [CISA, back up business data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data) -- protect separate copies and test recovery.
- [CaMeL, Defeating Prompt Injections by Design](https://arxiv.org/pdf/2503.18813) -- track which data influences an action.
- [Anthropic, sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing) -- restrict file and network access together.
- [OWASP, AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) -- bind approval to the exact operation.
- [OWASP, server-side request forgery prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) -- check the destination actually reached.
- [OWASP, vulnerability management](https://owasp.github.io/DevSecOpsGuideline/2-Process/2-7-Operate/2-7-4-Vulnerability-Management/) -- one central view, an owner per finding, real risk before severity, scan again to confirm.
- [CISA, Known Exploited Vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) -- holes seen in real attacks.

## Cross-Links

- [Agent sandboxing and security](../../library/coding-agentic-ai/agent-sandboxing-and-security.md) -- threats and isolation options.
- [Role-owned MCP tools](role-owned-mcp-tools.md) -- specialist ownership and client verification.
- [Agentic Hud](workstation-hub.md) -- viewing status versus taking action.
- [Hindsight](hindsight-system.md) -- private and shared memory.
- [Constitution](../../governance/system-constitution.md), [Prime Directives](../../governance/system-primedirectives.md) and [system blueprint](../../governance/system-blueprint.md) -- authority, responsibilities and scope.
