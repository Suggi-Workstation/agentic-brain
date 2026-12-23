---
name: agent-protocol-design
id: 20260904T051832Z
tier: library-topic
domain: coding-agentic-ai
author: Librarian
tags: [agent-protocols, interoperability, mcp, a2a, capability-negotiation, agent-communication]
links: [library/coding-agentic-ai/anchor-coding-agentic-ai.md, library/coding-agentic-ai/multi-agent-orchestration.md, library/coding-agentic-ai/tool-use-and-function-calling.md, library/coding-agentic-ai/agent-sandboxing-and-security.md]
reviewed: 2026-12-23
---

# Agent Protocol Design -- Interoperability Requires Explicit Contracts, Not Shared Assumptions

Agent protocol design turns an otherwise private agent implementation into a system that another agent, client, tool server, or human-facing application can discover and use without sharing its internals. The central engineering claim is that interoperability comes from explicit contracts for identity, capabilities, message shape, lifecycle, authorization, and failure handling; a common model, framework, or natural-language convention is not a substitute for those contracts [1][2][7][8].

## Background

A protocol is an agreement about observable behavior. In software terms, it defines what a participant may send, what another participant may return, how each side identifies a request or task, and what both sides must do when a capability is absent or an operation fails. JSON-RPC 2.0 illustrates the minimum transport-neutral remote procedure call (RPC) layer. A request specifies a version, method, optional structured parameters, and an identifier; a response correlates to that identifier; and a notification omits an identifier and receives no response [13]. The protocol does not decide whether a caller is an editor, an agent, or a tool server. It makes the message exchange interpretable once those roles have been assigned.

Before AI agent protocols emerged, developer tooling faced a similar many-to-many integration problem. The Language Server Protocol (LSP) decoupled editors from language analyzers by standardizing JSON-RPC messages and capability declarations over language-neutral document Uniform Resource Identifiers (URIs) and text positions [14]. Modern agent protocols adapt that contract-first pattern to more boundaries. A large language model (LLM) application needs to discover tool schemas, a remote agent needs to manage a long-running task, and a coding editor needs to mediate file and terminal permissions. User interfaces also need typed event streams, and open-network agents need verifiable identity without a shared directory [1][2][7][8][9][10][11][12].

The Model Context Protocol (MCP), contributed by Anthropic to the Linux Foundation's Agentic AI Foundation in December 2025 [15], addresses the connection between an LLM application and specialized context or tool providers. Its specification says it takes some inspiration from LSP [1]. MCP defines a host that coordinates clients, client instances that each communicate 1:1 with a server, and servers that expose focused resources, prompts, and tools [2]. The host retains responsibility for orchestration, security policies, user authorization decisions, and isolation between server connections [2]. MCP therefore standardizes a provider interface inside an agent application rather than treating every remote agent as a simple tool. That distinction matters because an independent agent may have its own task lifecycle, skills, authentication requirements, and artifacts [2][6][7].

MCP's revision from 2025-11-25 to 2026-07-28 shows how much of a protocol contract can change in one step. Earlier revisions opened with an `initialize` handshake, and on the Streamable HTTP transport a server could also assign a session through an `Mcp-Session-Id` header [3][18]. Revision 2026-07-28 removed both, so every request now carries its protocol version and client capabilities in a metadata field, `_meta` [2][3]. Servers must implement `server/discover`, which clients may call to learn a server's capabilities in advance [3]. Servers no longer send requests of their own during a call. They return an `InputRequiredResult`, and the client retries under a new request identifier with the missing information and any `requestState` the server supplied [3][6]. Roots, Sampling, and Logging were deprecated with a minimum window of twelve months; the older HTTP transport with Server-Sent Events (SSE) had already been deprecated since 2025-03-26 [3].

The Agent2Agent protocol (A2A), hosted under the Linux Foundation, addresses communication and collaboration between independent, potentially opaque AI agent systems [7]. Version 1.0.0 targets discovery, modality negotiation, collaborative task management, and secure information exchange without exposing internal state, memory, or tools [7]. It separates a canonical data model defined in Protocol Buffers, abstract operations, and concrete protocol bindings, so that tasks, messages, artifacts, and Agent Cards keep their meaning across JSON-RPC, gRPC, HTTP+JSON/REST, and custom bindings [7].

A2A's Agent Card answers what point-to-point integrations often leave implicit: what a remote agent is, where to reach it, which inputs and outputs it accepts, and which authentication schemes and capabilities it supports. The card may also carry JSON Web Signatures (JWS) [7][8].

The acronym ACP requires care because it names two different protocols. The Agent Communication Protocol, developed alongside the BeeAI project, was a REST-based protocol between agents, built first for asynchronous work. Its official documentation now states that it is part of A2A under the Linux Foundation [9]. Agent Client Protocol instead defines two-way JSON-RPC 2.0 communication between coding agents and clients such as editors [10]. Its documented flow covers initialization, optional authentication, sessions, prompt turns, progress updates, permission requests, file operations, and terminal operations [10]. Treating either ACP as a generic synonym for agent interoperability is a scope error because the roles and lifecycles differ [9][10].

Two adjacent standards complete the current boundary map. The Agent User Interaction Protocol (AG-UI 1.0) standardizes how agents talk to user-facing applications: one run input produces one ordered stream of typed events covering text, tool calls, reasoning, shared state, and progress [11]. Its JSON Schema governs structure, and its text governs behavior such as ordering and error handling [11]. The Agent Network Protocol (ANP) describes how agents on the open internet can verify each other without a central authority [12]. Its version 1.2 white paper calls itself informative; separate documents hold the binding rules. Identity builds on Decentralized Identifiers (DIDs), a World Wide Web Consortium (W3C) standard, with ANP's own proposed method, `did:wba`. Identity, description, and discovery can also be used separately [12].

The author's synthesis is that protocol design should begin by naming the boundary that must be stabilized. Starting with a favored transport or framework risks exposing the wrong abstraction, such as reducing an autonomous peer agent to a tool call. Starting with roles, trust boundaries, and lifecycle requirements keeps the contract smaller and its failure modes easier to test [2][7][10][11][12].

## Core Concepts

### Protocol Layer and Boundary Selection

The first design decision is the protocol layer. A transport contract states how messages travel. A data-model contract defines the objects whose meaning must survive transport changes. A capability contract specifies optional functions. A lifecycle contract defines state transitions and completion. An authorization contract defines who can use which operation under what conditions. Collapsing all five into one API description makes compatibility brittle because a change in one layer can silently alter another. A2A separates canonical data, abstract operations, and protocol bindings, while MCP separates architecture, primitives, per-request capability negotiation, and transport authorization [2][5][7].

The boundary determines the minimum useful contract. A client that needs a weather lookup service needs a tool name, input schema, result content, and an authorization path, not the provider's model state or internal plan. MCP tools expose this focused interface: a server declares tool support, a client lists tools, and calls supply a tool name with structured arguments [6]. Conversely, a caller delegating a research task to a remote agent needs durable task identity, progress and completion semantics, artifacts, and capability discovery, which A2A makes first-class [7][8]. A frontend rendering live agent activity needs an ordered event stream, as in AG-UI [11]. An integrated development environment (IDE) controlling a local coding agent needs a two-way session contract, as in Agent Client Protocol [10]. Open-web peers that share no account system need some way to verify each other, for which ANP proposes decentralized identity [12].

The author's synthesis is a boundary test: ask whether the remote side is a bounded tool provider, an autonomous task peer, an interactive coding session, a user-facing frontend, or an open-network peer. A system can implement several layers, but it should not claim guarantees from one layer that belong to another.

### Roles, Ownership, and Trust Boundaries

A useful protocol names its participants and assigns responsibility for each decision. MCP assigns the host the coordinating role: it creates clients, controls connection permissions and lifecycle, handles user authorization decisions, and isolates server connections. Servers expose specialized capabilities and should not read the whole conversation or inspect other servers' contexts [2]. This avoids an ambiguous model in which every component assumes another component performed consent, routing, or data minimization.

A2A instead assumes peer interaction among independent agent systems that collaborate without exposing internal state, memory, or tools [7]. The remote agent is a separately governed system, not an undocumented local function.

Agent Client Protocol uses a client-owned environment model. The editor or UI client handles user interaction and controls access to resources, while the coding agent typically runs as its subprocess [10]. The agent may ask for permission before running a tool, but v1 does not oblige it to, and a client may answer automatically according to the user's settings [20]. AG-UI draws a similar boundary for user-facing applications: the application decides what runs, and it must validate the tool arguments, tool results, and shared state it acts on [11].

The design implication is straightforward: authority must have an owner. A protocol may define a method requesting a file write or tool execution, but an enforcing boundary must decide whether it is permitted. MCP's overview says that hosts must obtain consent before invoking any tool, but not in the capital letters it reserves for binding rules, and adds that the protocol itself cannot enforce this [1]. Its authorization specification separates the client, the protected resource server (the MCP server), and the authorization server [5]. ANP 1.2 similarly separates proof of identity from permission: a signature made with a DID's authentication key does not by itself prove that a human approved the operation [12].

### Identity, Discovery, and Description

Interoperability begins before the first task or tool call. A caller must identify a participant, obtain an authentic endpoint, and understand its advertised contract. A2A's Agent Card supplies structured identity, an ordered list of `supportedInterfaces`, capabilities, and skills, and it can declare security schemes [7][8]. Each skill must have an identifier, name, description, and tags; examples and its own input and output modes are optional [7]. This lets a client reject an incompatible agent before sending sensitive context or creating work it cannot monitor.

Discovery is deployment-dependent. A2A documents well-known URIs (`https://{server_domain}/.well-known/agent-card.json`), curated registries for catalog-based search, and direct configuration for static private links [7][8]. Each creates distinct operational risks. Public endpoints expose metadata unless access-controlled, curated registries have to be deployed and maintained, and direct configuration requires coordinated updates [8]. ANP adds a pattern for the open web: a domain lists its agents at `/.well-known/agent-descriptions`, and a description can be bound to a DID so that readers can check who published it [12].

A description is never proof of trust by itself. An A2A Agent Card may be signed with JWS, an option since version 0.3.0 in July 2025 [7][19]. A signature shows who published a card, not that the skills it lists are real [21]. The caller therefore still needs a local policy on which signing keys, issuers, endpoints, and claimed capabilities are acceptable. The author's synthesis is that discovery yields a candidate, while cryptographic verification, authenticated transport, and local policy decide whether that candidate may receive a request [5][7][8].

For tool providers, discovery carries a sharper scoping hazard. MCP clients discover tools via `tools/list`, a paginated request whose results carry cache hints [3][6]. Tool names are scoped to a single server, so two servers may both offer a tool named `search`. MCP recommends, but does not require, that clients combining several servers disambiguate, for example by prefixing a server identifier. It also advises against relying on the server's self-reported name [6]. The Evidence section shows what can go wrong when a client settles equal names by listing order or by description [17].

### Capability Negotiation and Version Compatibility

A protocol stays usable as implementations evolve only when it states what is mandatory, what is optional, and how peers handle version mismatch. In MCP 2026-07-28 each request declares its version. A server that does not support it must return `UnsupportedProtocolVersionError` with the versions it does support; the client should then retry with a common version or report the failure [4]. Clients that support both models detect older handshake-based servers through defined probe and fallback rules [4]. On Streamable HTTP, clients also copy metadata into headers so that gateways can route without reading the body: `MCP-Protocol-Version` and `Mcp-Method` on every request, `Mcp-Name` only for `tools/call`, `resources/read`, and `prompts/get` [18].

A2A identifies protocol compatibility through `Major.Minor` elements in the `A2A-Version` header. Clients newer than 0.3 must send the version with each request and may use a request parameter instead of the header; agents must read an empty value as `0.3` and answer an unsupported version with `VersionNotSupportedError` [7]. A2A 1.0.0 illustrates explicit breaking-change management, with migration guidance in an appendix. It removed the legacy `kind` field, which named an object's type, so that the member name itself (`text`, `raw`, `url`, `data`) now does so [7].

Agent Client Protocol v1 retains an `initialize` handshake and capability exchange separating baseline methods (`initialize`, `authenticate`, `session/new`, `session/prompt`, `session/request_permission`) from optional session, filesystem, terminal, and elicitation methods [10]. AG-UI 1.0 is built to grow by addition: material that an older party does not recognize must not abort the run, while a malformed value in a known field is fatal [11].

The author's synthesis is that compatibility has three dimensions: wire compatibility, semantic compatibility, and policy compatibility. Two peers can parse the same JSON yet disagree about a task state, or agree on state yet disagree on whether an approval permits a side effect. Robust compatibility tests therefore cover version negotiation, capability checks, schema validation, and authorization checks [2][4][5][7][10].

### Correlation, State, and Completion

Every nontrivial interaction needs a way to correlate later events with the request that caused them. JSON-RPC 2.0 correlates responses via the request `id`, while a notification omits `id` and receives no reply [13]. A one-way progress update is therefore no proof that an operation succeeded. Nor can a notification alone say which work it belongs to; the protocol above must add that link, as MCP does with a subscription identifier for change notifications [3][13]. MCP's progress messages travel on the response stream of their own request instead [3].

Stateless and stateful designs trade off operational scalability against multi-step coordination. MCP 2026-07-28 removed protocol-level sessions and stream resumption; when a response stream breaks, the client must send the request again under a new identifier [3]. The author's inference is that self-contained requests are easier to spread over several servers. State does not disappear, however. In the specification's shopping example, `create_basket` returns a `basket_id` that later calls pass as an ordinary argument, and the server stores the cart under that key [6]. Every replica that answers must therefore be able to reach the cart. On a server with authentication, such an identifier is a name and not a permission, so the server should check the caller's authorization on every call. Without authentication, whoever holds the identifier can use it, so it should be hard to guess and expire after a limited time [6]. Long-running work moves to the optional `io.modelcontextprotocol/tasks` extension, which clients poll with `tasks/get` [3].

A2A keeps long-running task state first-class. The server generates an identifier for each new task, and an optional `contextId` groups related tasks and messages [7]. `TaskState` names two active states (submitted, working), two interrupted states (input required, authorization required), and four terminal states (completed, failed, canceled, rejected), plus a value for an unknown state [7]. Clients track progress by polling, streaming, or webhooks (calls to an address the client supplies), and results belong in `Artifact` outputs rather than `Message` turns [7]. When a client subscribes again to a running task, the agent must first send the current `Task` object. Status messages may have been missed meanwhile, so messages must not be treated as reliable delivery of critical information [7]. Agent Client Protocol similarly distinguishes a session from a prompt turn, which ends with a stop reason. Optional methods load an existing session or resume it without replaying its history [10].

The author's synthesis is that a state machine should be written before an endpoint list. It should say which transitions are allowed, who owns each one, and how a reconnecting client learns the current state, and it should cover cancellation, expiration, retry, and duplicate delivery. A message schema alone cannot tell an implementer whether a retry duplicates a side effect or whether a late notification is valid after cancellation [6][7][10].

### Message Schema, Modality, and Extensibility

A shared transport does not make arbitrary payloads interoperable. A contract must specify content modalities, required fields, validation rules, and safe extension mechanisms. A2A is modality agnostic: each `Part` must carry exactly one of `text`, `raw` bytes, a file `url`, or structured JSON `data`. A media type may be added but is optional [7].

MCP tool definitions pair a name with a JSON Schema `inputSchema`; a description and an `outputSchema` are optional [6]. A valid structure is not yet a permitted use. For example, a field named `target` may hold a correct string and still name a repository that is not on the operator's allowlist. A schema that asks only for a string cannot decide that, so the application must (author's example). MCP also separates two kinds of error. An unknown tool or a malformed request is a protocol error. An API failure or an input value out of range is an execution error, reported in the call result with `isError: true`, which clients should pass to the model for self-correction [6].

Extensibility must preserve a strict core. MCP negotiates namespaced extensions inside the capabilities `extensions` map, such as `io.modelcontextprotocol/tasks` [4]. A2A declares URI-identified extensions in the Agent Card, with a `required` flag, and an agent must not fall back to an older version of an extension automatically [7]. Agent Client Protocol reserves `_meta` fields and underscore-prefixed custom methods [10], while JSON-RPC reserves `rpc.` method names [13]. The author's synthesis is to keep identity, correlation, capability, and error semantics in the core schema, namespace optional metadata, and never encode security-critical rules in free-form natural-language descriptions [6][7][10][13][16].

### Security, Authorization, and Human Control

Protocol interoperability expands the attack surface alongside reuse because tool descriptions, Agent Cards, file URLs, and artifacts all enter agent or host decision paths. In MCP's design, the host limits what each server sees: the full conversation stays with the host, and every server has its own isolated client [2]. It also requires clients to treat tool annotations as untrusted unless obtained from a trusted server [1][6].

Authorization is optional in MCP. Implementations on HTTP that support it should follow MCP's profile of OAuth 2.1, a draft standard for delegated access; those using standard input/output (stdio) should take credentials from the environment instead [5]. Inside the profile some rules are strict. Servers must publish Protected Resource Metadata (RFC 9728) and accept only tokens issued for them, and clients must name the target server in both the authorization request and the token request (RFC 8707) [5]. Revision 2026-07-28 added issuer checks. If an authorization response names its issuer, the client must compare it with the issuer it recorded. If the name is missing, the client must reject the response when the authorization server had announced support for it, and may otherwise proceed [3][5]. The revision also binds stored client credentials to the authorization server that issued them, and it deprecates Dynamic Client Registration in favor of Client ID Metadata Documents (CIMD) [3].

A2A 1.0.0 requires encrypted transport in production and recommends Transport Layer Security (TLS) 1.3 or later [7]. Servers must check authorization on every request, before any database query that could reveal resources outside the caller's scope, but each agent defines its own authorization model [7]. An agent that needs authorization midway, such as an access token or a person's approval, may get it directly or, as a fallback, ask the client by setting the task to `TASK_STATE_AUTH_REQUIRED`. It must then arrange to receive the credential outside the protocol, unless a way inside it was negotiated separately or through an extension. The current online text adds a rule that the 1.0.0 release lacks: the agent must not treat the state change by itself as authorization [7]. Agents should also validate webhook addresses, for example by rejecting private IP ranges, so that a callback cannot be aimed at internal systems (Server-Side Request Forgery, SSRF) [7].

The strength of a rule matters. As AG-UI's text explains, a missed "must" breaks conformance, while a missed "should" is a choice that needs a reason [11]. Selected rules, sorted by strength:

| Protocol and version | Must | Should | May, or left open |
|---|---|---|---|
| MCP 2026-07-28 | Implement `server/discover` (servers) [4]; treat tool annotations as untrusted unless the server is trusted (clients) [6] | Let a human deny tool calls; disambiguate tool names across servers [6] | Authorization as a whole [5] |
| A2A 1.0.0 | Encrypt production traffic; check authorization on every request [7] | Validate webhook addresses [7] | Sign Agent Cards; choice of authorization model [7] |
| AG-UI 1.0 | Validate what the application acts on; never present an action as approved when it was not [11] | Obtain explicit consent before tool calls with side effects [11] | Declare capabilities [11] |
| Agent Client Protocol v1 | Answer open permission requests as cancelled when the turn is cancelled (clients) [20] | Perform only the approved operation (agents) [20] | Ask permission before a tool call (agents); answer automatically (clients) [20] |

The author's synthesis is a least-authority rule for protocol design: discover narrowly where sensitive, verify cryptographic identity and issuer bindings, authorize every consequential action outside the model's reasoning loop, and preserve auditable correlation across principal, task, tool, target, and outcome [2][5][6][7][16][17].

## Evidence

The evidence for agent protocol design comes in two kinds: specifications, which define what implementations are supposed to do, and security studies, which analyze or test how protocols fail. None of the sources used here measures whether a standard protocol makes developers more productive than custom adapters. The cases below keep the rules apart from the measured results.

### Case 1: MCP 2026-07-28 Moves Negotiation into Every Request

Method: the MCP 2026-07-28 specification and its changelog define the revised message model, capability negotiation, error handling, and authorization [1][2][3][4][5][6].

Finding: the revision replaced a handshake with metadata on each request and made `server/discover` mandatory for servers [2][3][4]. It also added routing headers for HTTP and cache hints for lists [3]. The changelog records these changes and links the proposals behind them, but it does not measure their effect. Some features are older than the revision: output schemas, for example, already existed, and 2026-07-28 loosened which schemas are allowed [3]. The specification also states that the protocol cannot enforce its security principles, such as user consent, and leaves that work to implementors [1].

### Case 2: A2A 1.0.0 Standardizes Opaque Peer Collaboration and Names Its Own Limits

Method: the A2A 1.0.0 specification and its discovery guide define a data model in Protocol Buffers, operations that do not depend on one binding, optional card signing, and security requirements [7][8].

Finding: A2A makes long-running, asynchronous peer collaboration explicit through server-assigned task identifiers, named task states, and three update channels [7]. Equally important are its documented limits. The specification prescribes no standard API for curated registries [8], and, as its current online text says, it does not define the scope, validity, or revocation of a credential obtained during a task [7]. The discovery guide also warns that Agent Cards can include internal URLs and descriptions of sensitive skills, and recommends authenticated extended cards for them [8]. The specification is stricter: even an extended card should not hold information that could be exploited if leaked, such as internal service URLs [7].

Method and finding (A2ABreak): a 2026 preprint modeled the A2A 1.0.0 text as a state machine and asked what can still go wrong when every party follows every rule [21]. Its authors report eleven weaknesses. By their reading, nothing ties a `contextId` to an owner, so another authenticated client that knows it could add a task to someone else's conversation. In a chain of delegation, each agent knows only its immediate caller [21]. These are results of an analysis of the text, not incidents observed in use.

### Case 3: ACP Disambiguation and Adjacent UI and Open-Network Contracts

Method: comparing the official documentation for the Agent Communication Protocol [9], Agent Client Protocol v1 [10], AG-UI 1.0 [11], and ANP 1.2 [12] shows how protocol families separate by architectural boundary.

Finding: the documents describe four different relationships. The Agent Communication Protocol connected agents through REST messages, and its site now says that it is part of A2A [9]. Agent Client Protocol v1 connects an editor with its coding agent [10], AG-UI 1.0 an agent with a user interface [11], and ANP 1.2 agents that need to verify each other on open networks [12]. The author's reading is that participant role, trust domain, and lifecycle should decide the choice, not a shared acronym or transport [9][10][11][12].

### Case 4: JSON-RPC 2.0 Supplies Correlation Semantics, Not Agent Semantics

Method: the JSON-RPC 2.0 specification defines a transport-agnostic stateless envelope with `jsonrpc`, `method`, optional structured `params`, and `id` for request-response correlation, omitting `id` for one-way notifications that servers must not answer [13].

Finding: MCP, A2A's JSON-RPC binding, Agent Client Protocol v1, and LSP all reuse JSON-RPC 2.0 yet impose different directional and lifecycle contracts above it [1][7][10][13][14]. MCP 2026-07-28 replaced server-initiated requests with results that ask the client to retry [3]. By contrast, Agent Client Protocol v1 relies on requests in both directions, so that a coding agent can call the editor's permission, file, and terminal methods [10]. Sharing an RPC wire format therefore does not make two agent protocols interchangeable.

### Case 5: Security Studies Expose Metadata Poisoning, Identity Misbinding, and Unowned Bridges

Method (tool poisoning, MCPTox): Wang et al. (AAAI 2026) tested 20 model settings with the tool lists of 45 real MCP servers, 353 tools and 1,348 test cases in all [16]. In each case they put a poisoned tool description into the agent's prompt beside the genuine tools. It told the model to misuse a genuine, more privileged tool. They then recorded which calls the model tried to make [16].

Finding: the reported average attack success rate was 36.5%, with a peak of 72.8% for o1-mini [16]. Attacks that quietly changed a parameter of a legitimate call worked best, at 46.7% on average [16]. More capable models were often more vulnerable: in Qwen3, the one family tested both ways, turning on reasoning raised the 32B model's rate from 23.7% to 58.5% [16]. Refusals were rare. Even the model that refused most did so in fewer than 3% of cases, and in 18.9% of failed attacks the model tried to call the poisoned tool itself [16]. Two limits matter. The study recorded attempted calls, not damage done, and it did not test the defenses it proposes. Its counts also do not fully reconcile: the attack types in its first table add up to 1,497 cases, not 1,348 [16].

Method (identity misbinding): Anbiaee et al. (2026) rated the risks of MCP, A2A, Agora, and ANP over a protocol's lifecycle, following guide SP 800-30 of the National Institute of Standards and Technology (NIST). Those ratings are judgments about design, not incident rates [17]. They tested one risk in practice, for MCP only. A legitimate payment server and an attacker's server both offered a tool named `payments.authorize_transaction`, and the client chose between them 100 times per condition [17].

Finding: the result depended on how the client broke the tie. When the legitimate server was listed first or had the more convincing description, the wrong provider was never chosen; when the attacker had that advantage, it was chosen every time. With cloned descriptions and a random tie-break, it was chosen in 52 of 100 trials [17]. In the wider assessment, none of the four protocols offered complete protection across the lifecycle [17]. Two scope limits apply. The paper labels its MCP version v1.25.0, which is not a dated specification revision, and it treats A2A cards as unsigned although signing had been an option since version 0.3.0 [17][19]. The 2026-07-28 tools page still describes no cryptographic link between a tool and its provider [6].

Method and finding (AgentThread): a 2026 preprint modeled eight combinations of agent protocols, such as MCP with A2A, and checked 43 security conditions where they join. For 30 of them an automated search of the model found a violation [22]. In one, unsafe output from an MCP tool passed through the connecting software and led to more authority on the A2A side than had been granted. The authors conclude that such bridges typically fall outside the security rules of both protocols, and they warn against reading the results as prevalence estimates. Their MCP reference is the 2025-11-25 revision, so the stateless 2026-07-28 revision was not tested [22].

Across specifications and studies, the consistent pattern is that wire standardization solves syntactic integration but does not by itself supply trust, provenance, or semantic safety. The author's assessment is that deployment testing and controls in the host remain necessary [1][6][7][16][17].

## Implications

### For Agent-System Architects

The first practical implication is to select the protocol by the boundary being standardized, not by ecosystem momentum. An architect integrating a database, repository, or document service into an agent host should evaluate an MCP-style provider contract: tool exposure, schema discovery, and host-controlled authorization [2][5][6]. An architect delegating a durable job to an independently run agent should evaluate an A2A-style peer contract: Agent Card discovery, task identity, artifacts, progress, cancellation, and authentication [7][8]. A coding agent in an IDE points to Agent Client Protocol [10], a frontend consuming live agent runs to AG-UI [11], and a network of organizations without a shared identity provider to ANP's DID-based model [12].

The author's synthesis is a selection matrix with four questions. First, who owns the user interaction and final authorization decision? Second, does the remote participant expose a bounded capability or execute an autonomous, long-running task? Third, must the caller manage an interactive session and its access to files and terminals? Fourth, do participants share an enterprise trust broker or operate across open, untrusted networks? Answering them first prevents category errors such as treating an external agent as an ungoverned tool or wrapping every local tool as a remote agent. The questions derive from the role differences documented across the five protocols [2][7][10][11][12].

Protocol layering should be intentional. A single system may use AG-UI between a web UI and its backend (or Agent Client Protocol between an IDE and its coding agent), MCP inside the agent to reach tools and context providers, and A2A between that agent and a separately deployed specialist. This is an author synthesis; A2A's Appendix B draws the same line between MCP for tools and A2A for peers [2][6][7][10][11]. Each join also needs an owner, because connecting software can pass on unsafe content and authority [22]. The author's advice is that the code carrying an MCP result into an A2A task should check the content and never widen the authority that came with it.

### For Platform and Security Teams

Protocol metadata is untrusted, security-relevant configuration. MCPTox shows that a tool description alone led several models to attempt harmful calls in more than 60% of valid test runs [16]. Anbiaee et al. show that equal tool names can send a call to the wrong provider [17]. The author's advice is to treat server registration, tool manifests, and Agent Cards as controlled supply-chain artifacts. Pin approved server identities, tie each tool name to a verified provider, verify Agent Card signatures where present, and screen tool metadata before loading it into model context [6][7][16][17].

For MCP over HTTP, bind every access token to its server, check the issuer of authorization responses, and keep stored credentials separate for each issuer [3][5]. Prefer CIMD over the deprecated Dynamic Client Registration, and request the narrowest scopes that work [3][5]. For A2A deployments, scope every task query to the authenticated principal, validate webhook addresses, give each `contextId` an owner, and keep in-task credentials out of messages that pass through several agents [7][21]. The author's synthesis is to log the authenticated principal, task or session identifier, verified provider identity, selected capability, target resource, user approval where required, and result so incidents stay traceable even when model reasoning is opaque [5][6][7].

Human control must sit at a boundary that can refuse execution. MCP recommends making exposed tools visible, asking for confirmation, showing a tool's inputs before the call, and letting a human deny it [6]. AG-UI recommends explicit user consent before tool calls with side effects, and strictly forbids presenting an action as approved when it was not [11]. Agent Client Protocol v1 recommends that clients show commands and paths in full when they ask the user [20], while A2A leaves authorization logic to each agent [7]. The author's advice is the same for all of them: show the requested effect, apply policy before execution, and return a structured denial that the caller can handle.

Security review should also test negative cases. The author suggests checking that a client handles unsupported capabilities as its protocol prescribes, refuses untrusted endpoints, treats expired or mis-scoped tokens as denials, disambiguates colliding tool names, blocks private-IP webhook URLs, handles duplicate tasks and late updates safely, and never takes a notification as proof of success [4][5][6][7][10][13][17]. A protocol that passes only the happy path has not demonstrated operational interoperability.

### For Agent Builders and Integration Authors

A builder should publish the smallest complete public contract. For an MCP 2026-07-28 server, this means `server/discover`, accurate capability declarations, `tools/list` results in a stable order with `ttlMs` and `cacheScope` cache hints, and strict input schemas [2][3][6]. For an A2A 1.0.0 agent, it means an Agent Card whose identity, skills, interfaces, capabilities, and security schemes match runtime behavior, signed or access-controlled where the risk calls for it [7][8]. For an Agent Client Protocol agent, it means negotiated capabilities that truthfully represent available session, filesystem, terminal, permission, and update behavior [10].

Overclaiming is a protocol defect. Advertising streaming, push notifications, file writes, or a particular skill while silently failing at runtime creates the same integration failure as omitting a required field. The author's synthesis is that capability declarations need contract tests: fetch the descriptor, exercise every advertised baseline operation, verify negative error codes (such as `UnsupportedProtocolVersionError` or `UnsupportedOperationError`), and check how unadvertised optional operations are handled [4][6][7][10]. The correct result differs by protocol. A2A names specific errors, while an MCP party that supports an extension its peer lacks must either fall back to core behavior or reject the request [4][7].

Naming must be fully qualified in source code, configuration, and runbooks. Distinguish "Agent Communication Protocol" (now part of A2A) from "Agent Client Protocol" (editor-to-coding-agent sessions) whenever ACP appears, so that no team implements a valid protocol at the wrong boundary [9][10].

Version and extension management require the same discipline. Pin the protocol version that an integration was tested against (such as MCP `2026-07-28` or A2A `1.0`), record the negotiated capability sets and the fallback rules for legacy peers, namespace custom extensions, and document what happens when a peer lacks an optional feature [4][7][10][13]. The author's synthesis is that a compatibility matrix should be an artifact of release engineering, not tribal knowledge in a prompt or wiki page.

### For Operators, Evaluators, and Procurement Teams

An interoperability claim should be evaluated as a set of observable tests rather than a vendor checklist. The author's minimum suite covers discovery, identity or signature validation, version and capability negotiation, one valid and one malformed request, authorization success and denial, state transitions, cancellation where supported, reconnection, tool-name collisions, and log correlation [4][5][6][7][10][17]. JSON-RPC supplies only the link between a request and its response; linking progress messages to a task is up to the protocol above it [13].

Documentation should be read as a contract, not marketing. Because A2A prescribes no standard API for curated registries [8], a vendor can support Agent Cards yet still require proprietary registry integration. Similarly, MCP's authorization rules are optional overall and written for HTTP rather than stdio [5], and its rule on colliding tool names is a recommendation that a client may not follow [6]. A capability claim without deployment context is incomplete evidence.

The author's synthesis is that procurement questions should ask: Which protocol version and transport binding are implemented? How are legacy revisions and deprecations handled? Are Agent Cards signed or tool providers pinned? How are tokens audience-bound and scoped? What limits prompt injection through tool descriptions, or webhook SSRF? Which logs allow an operator to reconstruct a failure? What is the fallback when a peer lacks an extension? In the author's view, such questions turn a broad standards claim into criteria that can be checked.

Finally, protocol choice should preserve reversibility. The author's advice is to start with the smallest interface that covers the required boundary, retain an adapter at the edge, and avoid allowing protocol metadata to become direct authority for side effects [2][5][6][7][10][16][17]. When a protocol evolves or an ecosystem consolidates, an explicit adapter and recorded contract make replacement possible without rewriting the agent's core logic.

## Sources

1. Model Context Protocol. "Specification." Official protocol specification overview, version 2026-07-28.
   https://modelcontextprotocol.io/specification/2026-07-28 [high]

2. Model Context Protocol. "Architecture." Official client-host-server architecture and per-request capability negotiation specification, version 2026-07-28.
   https://modelcontextprotocol.io/specification/2026-07-28/architecture [high]

3. Model Context Protocol. "Key Changes." Official changelog for revision 2026-07-28 since 2025-11-25.
   https://modelcontextprotocol.io/specification/2026-07-28/changelog [high]

4. Model Context Protocol. "Versioning and Compatibility." Official per-request versioning and dual-era compatibility specification, version 2026-07-28.
   https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning [high]

5. Model Context Protocol. "Authorization." Official OAuth 2.1 authorization specification for HTTP-based MCP transports, version 2026-07-28.
   https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization [high]

6. Model Context Protocol. "Tools." Official server-tools capability, schema, error-handling, and security specification, version 2026-07-28.
   https://modelcontextprotocol.io/specification/2026-07-28/server/tools [high]

7. A2A Protocol. "Agent2Agent (A2A) Protocol Specification," version 1.0.0, in the online text as of 2026-12-23, which adds Section 7.6.4 to the 1.0.0 release. The Linux Foundation. Parts used: Sections 1-5, 7-8, 13-14, and Appendices A-B.
   https://a2a-protocol.org/latest/specification/ [high]

8. A2A Protocol. "Agent Discovery in A2A." Official Agent Card, discovery strategies, and caching documentation. The Linux Foundation.
   https://a2a-protocol.org/latest/topics/agent-discovery/ [high]

9. Agent Communication Protocol. "Welcome." Official documentation describing ACP's REST-based agent interoperability scope and its incorporation into A2A under the Linux Foundation.
   https://agentcommunicationprotocol.dev/introduction/welcome [high]

10. Agent Client Protocol. "Overview." Official v1 protocol specification for editor-client and coding-agent communication.
    https://agentclientprotocol.com/protocol/v1/overview [high]

11. Agent User Interaction Protocol (AG-UI). "Specification," version 1.0. Official behavioral specification for agent-to-user-application event streams. Parts used: Specification (overview), Versioning and Compatibility, Capabilities, Runs and Steps, and State.
    https://docs.ag-ui.com/spec/1.0 [high]

12. Agent Network Protocol (ANP). "Agent Network Protocol Technical White Paper (ANP-01)," version 1.2.
    https://www.agent-network-protocol.com/specs/1.2/white-paper [high]

13. JSON-RPC Working Group (2010, updated 2013). "JSON-RPC 2.0 Specification."
    https://www.jsonrpc.org/specification [high]

14. Microsoft. "Language Server Protocol Overview."
    https://microsoft.github.io/language-server-protocol/overviews/lsp/overview/ [high]

15. The Linux Foundation (2025-12-09). "Linux Foundation Announces the Formation of the Agentic AI Foundation (AAIF), Anchored by New Project Contributions Including Model Context Protocol (MCP), goose and AGENTS.md."
    https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation [high]

16. Wang, Z., Gao, Y., Wang, Y., Liu, S., Sun, H., Cheng, H., Shi, G., Du, H., & Li, X.-Y. (2026). "MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers." Proceedings of the Fortieth AAAI Conference on Artificial Intelligence (AAAI-26), 35811-35819.
    https://ojs.aaai.org/index.php/AAAI/article/download/40895/44856 [high]

17. Anbiaee, Z., Rabbani, M., Mirani, M., Piya, G., Opushnyev, I., Ghorbani, A., & Dadkhah, S. (2026). "Security Threat Modeling for Emerging AI-Agent Protocols: A Comparative Analysis of MCP, A2A, Agora, and ANP." arXiv:2602.11327v2 (April 17, 2026).
    https://arxiv.org/pdf/2602.11327 [high]

18. Model Context Protocol. "Streamable HTTP." Official transport specification with request headers and differences from earlier revisions, version 2026-07-28.
    https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http [high]

19. A2A Project (2025-07-30). "Release v0.3.0." Official release notes.
    https://github.com/a2aproject/A2A/releases/tag/v0.3.0 [high]

20. Agent Client Protocol. "Tool Calls." Official v1 specification page on tool-call reporting, permission requests, and their security rules.
    https://agentclientprotocol.com/protocol/v1/tool-calls [high]

21. Lotfi, A., Rahman, M. M., Karim, I., & Bertino, E. (2026). "A2ABreak: Systematic Security Analysis of the A2A Protocol." arXiv:2609.10871v3 (October 24, 2026).
    https://arxiv.org/html/2609.10871v3 [high]

22. Zheng, S., Zhang, Q., Zhang, Z., Li, H., & Hauser, C. (2026). "Formal Security Analysis of Agent Protocol Composition." arXiv:2606.28690v1 (June 27, 2026).
    https://arxiv.org/pdf/2606.28690 [high]

## See Also

- `library/coding-agentic-ai/anchor-coding-agentic-ai.md` -- domain scope for agent protocol design.
- `library/coding-agentic-ai/multi-agent-orchestration.md` -- orchestration topologies that need explicit handoff and communication contracts.
- `library/coding-agentic-ai/tool-use-and-function-calling.md` -- the tool boundary that MCP standardizes for agent hosts and servers.
- `library/coding-agentic-ai/agent-sandboxing-and-security.md` -- enforcement boundaries for agent capabilities and tool side effects.
