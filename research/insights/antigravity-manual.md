---
name: antigravity-manual
id: 20261210T023156Z
tier: insight
status: active
source: []
author: Morpheus
tags: [antigravity, agy, platform, manual, reference, mcp, workspace]
links:
  - research/insights/agent-office-security.md
  - research/insights/openclaw-manual.md
  - research/insights/workstation-hub.md
  - research/insights/hindsight-system.md
  - governance/system-blueprint.md
---

# Google Antigravity CLI (agy) -- Operating Manual

Google Antigravity CLI (`agy`) runs conversational agents from the
terminal, a headless client or an editor. The VPS Agent Office uses it
for Trinity's investing work and a separate Library runner. This manual
explains how the working directory selects a role, how the Workstation
Hub reaches that role and how to verify its tools without starting a job.

## Architecture and Execution Modes

Antigravity CLI is a single native binary (`agy`) that runs an agent
loop with built-in file, search, browser, subagent, workflow, and MCP
tools. It supports four execution modes:

| Mode | Command shape | Purpose |
|:--|:--|:--|
| Interactive TUI | `agy` | Terminal UI with slash commands (`/resume`, `/usage`, `/skills`, `/model`). |
| Headless single-turn | `agy -p "<prompt>" --output-format stream-json` | Non-interactive turn returning structured NDJSON (`init`, `step_update`, `result`) and exiting. |
| Persistent headless stream | `agy -p --input-format stream-json --output-format stream-json` | Keeps one warm process alive across multiple JSON turns on stdin/stdout. |
| Agent Client Protocol | `agy acp` | Standard JSON-RPC protocol over stdio for third-party editors and dashboards. |

Conversations are scoped to the working directory in which `agy` starts.
Each run emits a `conversation_id` in its `init` and `result` events.
Passing `--conversation <id>` (or `--continue` / `-c` for the workspace's
most recent thread) resumes full prior context without losing history.
Saved threads are managed with `agy conversations list`, `compact`, and
`clean`.

## Workspace Discovery and Customization

The CLI discovers workspace and personal settings. Start in the intended
working directory. Inspect applicable parent and user settings too.

| Workspace feature | Relative path |
|:--|:--|
| Agent instructions | `AGENTS.md`, `GEMINI.md`, `.agents/AGENTS.md` |
| Triggered rules | `.agents/rules/*.md` |
| Skills | `.agents/skills/<name>/SKILL.md` |
| Subagents | `.agents/agents/<name>.md` |
| Hooks | `.agents/hooks.json` |
| Model Context Protocol (MCP) registration | `.agents/mcp_config.json` |

Rules in `AGENTS.md` and `GEMINI.md` require no frontmatter and are
always injected into context. Modular files under `rules/*.md` require
YAML frontmatter with a valid `trigger` (such as `always_on` or
`model_decision`); files without valid frontmatter are ignored.
These files affect the client; they are not a security sandbox. An empty
task folder alone does not remove access inherited from the account.

## MCP integration

A registration can start a local process over standard input and output
or reach a remote MCP service. Keep registration private, accessible only
to the owning account and outside version control. Use explicit selections
for remote banks. Do not copy one role's connection into another.

1. Check the workspace, effective identity and approved service names. The
   global `agy mcp list` alone does not establish a workspace selection.
2. Discover tools with that client's binding. Compare `enabledTools` and
   `disabledTools` by name against the current list, then compare the
   selected definitions with the approved contract. Unknown operations
   must not become available just because a provider added them.
3. Test an authorized read and a harmless refusal. For public research use
   `office_research` directly. Check that `search` returns candidates and
   that `read` retrieves the actual source. A change to a filter is not a
   change to the account's underlying privileges.
4. Check **MCP connections** in the Workstation Hub. Discovery, a tool invocation
   and evidence from a running turn are distinct. Do not start a paused job
   to manufacture evidence.

## Models, quota and terms

Use `agy models` to inspect available choices. Inspect usage through the
client's usage view. A model listed by the CLI may have no remaining
quota. A dashboard sample is not a reservation.

Compliance boundary: Antigravity's subscription is used only through the
unmodified `agy` harness (headless CLI, `agy acp`, or subagent
delegation). Never wire Antigravity credentials as a raw model proxy
behind another harness's agent loop, and keep pay-per-use overage
credits disabled unless explicitly approved.

## Role and task routing

- **Trinity:** the Investing peer has her own workspace and private memory,
  deliberate team sharing and a specialist bank shared with Neo. They
  co-own the Investing tools. A change to the desk must work in both
  clients. Their private analysis remains separate.
- **Librarian (AGY):** the Library runner uses the Library procedures,
  public research, a read-only database connector and the private bank
  for the Library role. It does not get the team or Investing bank. Its
  alternate Hermes client is not an invitation to run the same job twice.

The Hub selects the workspace before launching a turn. Chat streams the
CLI's structured events. The job runner uses the scheduled assignment, not
the operator's open chat. Confirm the role, enabled state, running work and
last outcome in Jobs before maintenance. A read of a job must not run it.

For an enrolled conversation, the pre-invocation hook supplies initial
orientation and relevant observations. The stop hook handles eligible new
turns. Task-specific worker recall, when enabled, is separate from durable
capture. Library jobs use their explicit memory tools. Read the resulting
record in the intended bank before claiming capture. See
[Hindsight](hindsight-system.md) for the evidence model.

A separate delegation for a bounded task does not inherit permission to
use a peer's private history. Pass only the assignment and permitted
inputs. Public document retrieval does not require delegation.

## Operational notes and limits

- **Host safeguards:** never weaken system-wide isolation to silence a CLI
  warning. Check effective service and process privileges. A working
  directory, permission prompt or timeout is not a security boundary.
  Stop when a required boundary cannot be verified.
- **Single-turn lock:** Headless `--conversation <id>` runs one turn at
  a time per conversation. Chat bridges serialize submissions and stream
  `step_update` deltas (`text_delta` and active tool names) until the
  `result` event closes the turn.
- **Publication:** keep changes in the permitted workspace or repository.
  An authorized commit and its publication are separate steps. Follow the
  target's current publishing procedure, then verify the exact result.

## Cross-Links

- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- `research/insights/openclaw-manual.md` -- operating manual for the OpenClaw harness.
- `research/insights/workstation-hub.md` -- unified multi-harness Hub that hosts Trinity's chat and workspace browser.
- `research/insights/hindsight-system.md` -- Hindsight memory architecture backing `private-trinity`.
- `governance/system-blueprint.md` -- fleet organization and repository architecture.
