---
name: antigravity-manual
id: 20261210T023156Z
tier: insight
status: active
source: []
author: Morpheus
tags: [antigravity, agy, platform, manual, reference, mcp, workspace]
links:
  - research/insights/openclaw-manual.md
  - research/insights/workstation-hub.md
  - research/insights/hindsight-system.md
  - governance/system-blueprint.md
---

# Google Antigravity CLI (agy) -- Operating Manual

Google Antigravity CLI (`agy`) is Google's command-line agent harness
for interactive, headless, and protocol-driven agent sessions backed by
a Google AI subscription. On the fleet VPS it serves two roles: hosting
Trinity as a persistent VPS agent with her own workspace, Hindsight
memory bank, and fleet database access, and providing isolated subagent
delegation for Hermes agents under a separate usage quota. Together with
Hermes Agent and OpenClaw (`research/insights/openclaw-manual.md`), it
completes the three agent harnesses operated by the fleet.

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

Antigravity automatically discovers customizations from two cumulative
scopes: the current workspace (and parents up to the repository root)
and the user's personal configuration directory (`~/.gemini/`).

| Customization | Workspace path | Personal global path |
|:--|:--|:--|
| Always-on rules | `AGENTS.md`, `GEMINI.md`, `.agents/AGENTS.md` | `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md` |
| Triggered rules | `.agents/rules/*.md` (YAML `trigger` frontmatter) | `~/.gemini/config/rules/*.md` |
| Agent skills | `.agents/skills/<name>/SKILL.md` | `~/.gemini/config/skills/<name>/SKILL.md` |
| Custom subagents | `.agents/agents/<name>.md` | `~/.gemini/config/agents/<name>.md` |
| Hooks | `.agents/hooks.json` | `~/.gemini/config/hooks.json` |
| MCP servers | `.agents/mcp_config.json` | `~/.gemini/config/mcp_config.json` |

Rules in `AGENTS.md` and `GEMINI.md` require no frontmatter and are
always injected into context. Modular files under `rules/*.md` require
YAML frontmatter with a valid `trigger` (such as `always_on` or
`model_decision`); files without valid frontmatter are ignored.
Workspace-scoped `.agents/mcp_config.json` attaches MCP servers only
when `agy` runs inside that workspace, leaving unrelated task folders
clean of credentials and tools.

## MCP Integration

Antigravity natively connects to both local `stdio` MCP servers and
Streamable HTTP MCP endpoints configured in `.agents/mcp_config.json`:

```json
{
  "mcpServers": {
    "hindsight_private": {
      "serverUrl": "<local-hindsight-mcp-endpoint>",
      "headers": {
        "Authorization": "Bearer <token>"
      },
      "timeoutSeconds": 120
    },
    "suggi_vps_db": {
      "command": "/opt/repo-tools/venv/bin/python",
      "args": ["-I", "/opt/database-tools/mcp_server.py"],
      "env": {
        "SUGGI_VPS_DB_AGENT": "Trinity"
      },
      "timeoutSeconds": 60
    }
  }
}
```

Keep `.agents/mcp_config.json` gitignored and restricted to owner-only
permissions because it carries bearer tokens and API keys. Note that
`agy mcp list` inspects only the global config, while workspace MCP
servers activate at runtime when `agy` starts inside the workspace.

## Models, Quota, and Terms Boundaries

Available models are inspected live with `agy -p /models` or
`agy models`. The fleet uses `gemini-4-neon-xhigh` as default for deep
work, `gemini-4-hydrogen-high` for fast/light tasks, and also sees
Antigravity's Claude model routes where quota permits.

Usage limits are read cleanly with `agy -p /usage`, which queries
subscription windows (weekly and 5-hour buckets per model family)
without consuming model inference tokens. Workstation Hub's quota
reader runs this readout every 30 minutes.

Compliance boundary: Antigravity's subscription is used only through the
unmodified `agy` harness (headless CLI, `agy acp`, or subagent
delegation). Never wire Antigravity credentials as a raw model proxy
behind another harness's agent loop, and keep pay-per-use overage
credits disabled unless explicitly approved.

## Fleet Deployment Pattern (Persistent Peers and Subagent Delegation)

On the fleet VPS, Antigravity runs natively as a full peer user
alongside Hermes and OpenClaw, serving two cleanly separated patterns:

1. **Persistent VPS peer agents (`Trinity` and `Cato`):** Each runs in
   a dedicated git-tracked workspace containing `SOUL.md` (canonical
   Prime Directives), `AGENTS.md`, `GEMINI.md`, `IDENTITY.md`,
   `LEARNINGS.md`, `TASKS.md`, `frameworks/`, `knowledge/`, `memory/`,
   `identity/`, and lean native skills under `.agents/skills/`:
   - **Trinity** (Value-Investing Partner): attaches `private-trinity`
     (3 living pages) and `suggi_vps_db`; catalogued as `ws_trinity`.
   - **Cato** (Fleet Commander of The Collective): adds `FLEET.md`,
     `LOOPS.md`, `SYSTEMS.md`, `STRATEGY.md`, `reports/`, and
     `command-turn` / `fleet-report` skills; attaches `private-cato`
     (19 living pages across strategy, all 14 divisions, Station HUD,
     and custom MCP) and read-only `suggi_vps_db`; catalogued as
     `ws_cato`.
   Both connect to Workstation Hub `/chat` and `/workspaces` via local
   parameterized bridges running `agy -p --output-format stream-json
   --conversation <id>` and streaming thinking and tool/diff steps.
2. **Delegation from Hermes (`agy-delegation`):** Core Hermes agents
   invoke `agy` in throwaway task directories with no workspace MCP
   config and no secrets, giving access to `gemini-4-neon-xhigh` on
   Antigravity's separate usage quota without crossing trust boundaries.

## Operational Notes and Limits

- **Ubuntu unprivileged user namespaces:** On Linux hosts where
  `kernel.apparmor_restrict_unprivileged_userns = 1`, `agy --mode auto`
  logs a warning and falls back to its default execution mode. Headless
  automation should pass explicit permission flags (such as
  `--dangerously-skip-permissions` inside a scoped workspace) and a
  bounded `--print-timeout`.
- **Single-turn lock:** Headless `--conversation <id>` runs one turn at
  a time per conversation. Chat bridges serialize submissions and stream
  `step_update` deltas (`text_delta` and active tool names) until the
  `result` event closes the turn.
- **No direct repo pushes:** Antigravity agents write inside their own
  workspace and read the shared repositories through `suggi_vps_db` or
  read-only filesystem paths unless explicitly authorized to commit.

## Cross-Links

- `research/insights/openclaw-manual.md` -- operating manual for the OpenClaw harness.
- `research/insights/workstation-hub.md` -- unified multi-harness Hub that hosts Trinity's chat and workspace browser.
- `research/insights/hindsight-system.md` -- Hindsight memory architecture backing `private-trinity`.
- `governance/system-blueprint.md` -- fleet organization and repository architecture.
