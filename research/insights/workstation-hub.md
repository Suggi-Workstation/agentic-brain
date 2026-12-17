---
name: workstation-hub
id: 20261130T170255Z
tier: insight
status: active
source: []
author: Morpheus
tags: [suggi-hud, workstation-hub, architecture, vps, reference, logbook, brain-index]
links:
  - research/insights/agent-office-security.md
  - research/insights/brain-search-system.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/hindsight-system.md
  - research/insights/antigravity-manual.md
  - logbook/protocol.md
  - governance/system-blueprint.md
---

# Suggi-Hud -- Office Blueprint

Suggi-Hud is a private web application on the Office VPS. It is the
operator's window into the work of the team.
Open it in a browser or the Windows shell to see who is working, find a
source, inspect a tool or start a task. Looking at status starts no work.
Files, Jobs, Chat and console actions have real effects.

Morpheus maintains the VPS, Workstation and Investing interfaces, their
handbooks and the application release. Neo and Trinity maintain Investing
logic, data, skills and tools. A missing column is a display question;
a wrong value needs a check at its source.

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Application | `hub_asgi.py`, `hub.py` | FastAPI and Uvicorn dispatch to the same Python page and API handlers. Long-lived streams and ordinary requests have separate worker budgets. HTML, CSS and JavaScript are the client, not the database. |
| Release | `release.py`, `requirements-office.txt` | Check and package a named bundle. Verify the selected files before starting the service. State and specialist data stay outside. |
| Office | `hub_office.py`, `hub_stream.py`, `hub_mission.py`, `hub_directory.py`, `hub_find.py` | Report activity, tool availability and local search. Streams report changes; independent samples have their own clocks. |
| Pulse | `frontend/`, `static/pulse.js` | Vite builds the Overview client. D3 calculates scales and paths. Three.js renders Brassline City and supplies the connection map projection. |
| Manuals | `hub_books.py`, `docs/catalog.json`, `docs/<book>/<chapter>.md` | One chapter source for the operator and scoped agent readers. |
| Chat, Jobs and Files | `hub_chat.py`, `hub_rooms.py`, `hub_jobs.py`, `hub_files.py`, `hub_fs_ops.py`, `bridges/` | Route each action to the owning harness. Shared files are not shared chat history. |
| Direct speech | `static/chat.js`, `static/voice.js`, `hub_voice.py`, `hub_voice_native.py` | Edit local dictation or start a provider call. The chat, not the audio connection, accepts work. |
| Investing | `hub_investing.py` and matching assets | The common release displays specialist data. Data and tools have their own owners. |
| Desktop client | `Suggi-Hud.exe`, `/manifest.webmanifest` | Windows WebView2 or an installed web app. Both render the same release locally. |
| Configuration | `config.json` | Selects content volumes, application settings and local data readers. Keep deployment settings private. |
| Layouts | `layouts/<volume>.json` or a tracked `workstation-hub.json` at a clone root | Parts, folder grouping, order and appendices for that volume. |
| Browser | `static/` | Self-hosted fonts, warm light and dark themes, keyboard search, status lights, independent chat panes, file editor and Studio lightbox. |
| Quotas | `quota.py` | Periodic provider snapshots, separate dated Hindsight receipt and usage details. |
| Tests | `tests/` | Python integration fixtures and JavaScript tests for transport, chat, voice and layout. |
| History | Local version control | Do not publish private runtime data or the Hub source. |

## The Screen

The sidebar groups Workstation, Knowledge and System. A visible picker switches repositories or
workspace owners without duplicating them in the sidebar. One shared top bar holds
the location on the left, live agent status in the middle, and the
`Ctrl K` search and dark/light switch on the right.

| Page | Path | Shows |
|:--|:--|:--|
| Overview | `/` | Brassline City, tool activity, MCP connections, recent work and volumes. Reorder sections locally by button or drag. |
| Mission Control | `/mission` | Queues, chat, rooms, delegated work and jobs by agent and harness. Check the route before opening Chat or Jobs. |
| Handbooks | `/handbooks` | Choose Workstation or Investing. Read a chapter, follow its links or copy its citation. |
| Catalog | `/catalog` | Find a component, its maintainers, service names, live destination and manual. |
| Archive | `/archive` | Search archived or current logbook entries by repository, log, author, type, month and words. Not a backup of all files. |
| Chat | `/chat` | One route per direct conversation. Focus and Split show the agent on the left, user on the right, and optional detail below answers. The composer groups queue, tasks, workers, processes and timers. Rooms address members independently, by chip or mention. File links open Files; attachments support drop, paste and picker. |
| Jobs | `/jobs` | Schedules grouped by owner. Inspect state and next run before toggling or starting work. |
| Workspaces | `/workspaces` | Switch agent, filter the file tree, jump to a heading and optionally reveal the file preamble. |
| Files | `/files` | Full Linux VPS File Explorer under `System`: pinned quick-jump locations, collapsed breadcrumbs with direct path jump, sortable Finder table, drag-and-drop upload and move, split Markdown/image/PDF preview and inline code editor (`Ctrl+S`), download, folder/file creation, rename, and recoverable `trash-put` delete. |
| Studio | `/studio` | Media-first gallery served via cached 720px WebP thumbnails and video poster frames (generated once with `ffmpeg` and cached immutably), one-row collection/kind filters, and a fullscreen cinema lightbox with keyboard navigation, full prompt drawer, Copy Prompt, and Open Original. |
| Logbook | `/logbook` | Unified append-only feed across all repositories, newest first, grouped by day in CET/CEST with log/month facets and full-text search. |
| Library | `/library` | Compact shelves, optional descriptions, and persistent review indicators. |
| Reflections | `/reflections` | Monthly journal with author, date, tag and text filters. |
| Memory | `/memory` | Filter banks, inspect per-source settings and compare Cloud and VPS separately. |
| Database | `/database` | Health and asset checks, quotas, tool trends and filtered call history, writes, sources and tables. Local workspace copies and sync times are under Sources. |
| Agent MCPs | `/database/mcp` | Expand division, client and service to inspect selected tool names. Filter by agent, tool, harness, type or review state. |
| Market data | `/database/investing` | `hub_warehouse.py` reads selected columns from the separate Investing snapshot. Filter, sort and page Equities, Filings or Price history. Follow an ISIN to company charts. No holdings, writes or unrestricted queries here. |
| Investing Hub | `/investing-desk` | Companies compares dated financial series with statements and prices. Portfolio, screening, research and valuation use the Investing runtime. |
| Volume, Part, Document | `/<volume>/...` | Scan the contents, expand chapter previews, follow folios or read with a single collapsible panel for context and references. |
| Search | `/search` | Search office destinations and records alongside repository words, or search one volume by meaning. |

## From an agent to a tool

Brassline City draws a robot town in the browser. The VPS sends activity,
not a stream of rendered frames. On a WebGL 2-capable display, the city,
robots and damaged machinery are drawn in layers. A software view covers
an unavailable or lost graphics context. Use the names for Chat and the
pipeline links for Jobs. Pause and reduced motion affect the presentation,
not the agents.

Each resident has a workplace and an ordinary idle routine. Observed work
can change its destination or gesture. The role supplies a default when
a more specific activity is not available. A walk is not a measure of
effort. Background traffic is decoration. An addressed contact is not proof
of receipt; two active agents do not imply a meeting. Open Mission Control
for the actual task. `/api/office/stream` sends a snapshot, changes and
heartbeats. A heartbeat confirms the connection, not activity. If the
stream fails, the client can poll instead. Unobserved does not mean idle.

Tool activity and MCP connections answer different questions. A point on
the map is a route, not a call. Inspect time buckets by pointer or keyboard.
The database and harness may both see one call; never sum the two charts.

If an agent cannot find a tool, open Agent MCPs and search for the tool
or server. Read the time and the client badge. The fraction counts ready
connections out of expected connections, not successful calls. Each server
lists the tools selected after client filters. Totals across clients count
the same tool again where it is shared. A changed definition needs review;
an unknown identifier can be withheld even when a count is available.
The previous Hermes turn may have a different selection. Check the next
real turn before declaring that difference fixed. Do not wake an agent
or run a paid action merely to light up the board.

For public research, look for `office_research` in **Agent MCPs**. Search
for Keenable or Parallel to find the same connector, not separate servers.
Its `search` finds sources; `read` retrieves a public source. A ready
connector means neither that a search engine replied nor that a paid ranker
ran. See [Office security](agent-office-security.md) for what crosses the
boundary. The Hub's own Search page is for local records.

## One handbook, several readers

Keep the operating steps beside the application. Give a component a stable
ID, route, responsible roles, server references and chapter in the catalog.
Write instructions once in the relevant book. Link to changing values rather
than copying them. The reader shows the source path and content digest.
The private architecture map and a generated memory page help find the
procedure; neither replaces the released chapter.

For example, find a release procedure with `Ctrl K` or, from the database
connector `suggi_vps_db`, use `repo_search(scope="handbooks", query="release")`
then `read(source="handbooks", path="workstation/release.md")`. The common
book is available to database clients. The Investing book follows the client's
repository scope. Local handbook lookup stays outside `all` and model judging.
The connector also exposes Markdown resources such as
`handbook://workstation/start.md`. Hosts supporting MCP Apps can display an
interactive chapter reader. Text search and read work without that extension.

Quick search includes pages, agents, schedules, available tool names,
chapters, indexed documents and logs. It does not search private conversations,
memory contents or workspace files. Use the dedicated readers for those.
The archive identifies an event by repository, log and entry, not by entry
number alone. Descriptions and links are data, never authority to act.

## How It Works

1. Read pages with GET. Actions such as sending a message, editing a file
   or scheduling a job use same-origin POST routes, not navigation links.
2. For a volume page the program looks at the clone's HEAD and git index
   at most every ten seconds. When either changed, it rebuilds that
   volume's catalog from `git ls-files`: titles, parts and groups from the
   layout, links between files, backlinks. Page text is read live from
   the working copy, so a watcher pull shows at the next click; rendered
   pages are cached by content, a few dozen at a time.
3. A path becomes a page only when git tracks it as a regular file of a
   configured clone. Untracked files, `.git`, symbolic links and files
   above the document size limit are not served as volume pages.
4. Markdown is rendered with raw HTML off, so HTML in a file shows as
   text. References written as `<repo-prefix>:path.md` or as plain
   repository paths become links between volumes; outside links are
   marked as such.
5. Logbook, Library, Reflections and the desk's instruments read
   `suggi-vps.db`, opened read-only for each request. Search text reaches
   the database's full-text index only as quoted words; filter values
   only as bound parameters. Without the database the volumes still work.
6. Search by meaning runs the clone's own `<name>-index/query.py` as a
   child process, one at a time, stopped after two minutes, and only
   while the shared embedding service answers; the Hub refuses rather
   than load a model itself.
7. Studio groups files by year and month and pairs each image or video
   with the JSON note of the same name. A file is served only when its
   path matches the name pattern (lowercase letters, digits and hyphens;
   png, jpg, webp, mp4, webm) and no part of the path is a link; video is
   served in byte ranges so players can seek.
8. Scripts, styles and fonts are self-hosted. The hosted memory dashboard
   opens separately. An offline source is not an active fallback.

## Chat and activity

A role, a chat and a scheduled run are distinct. Conversation history,
drafts and runtime state belong to the route. An alternate client does not
inherit the other client's history. Validate the roster in the server and
browser. An unknown recipient must never silently select a different
agent. Keep historical records separate from routable destinations.

Direct Chat uses server-sent events (SSE). The browser subscribes with
`compact=1`. The server compares the full history and session identity,
not the last ID. It sends `update` on connect and history changes, and
`activity` without messages for other changes. Each pane keeps its own
base. A replaced session, lost base or failed stream needs a fresh snapshot;
a late fetch must not overwrite a newer event. Older clients receive full
updates. Rooms send full state on change, including membership corrections.
These are snapshots of harness state, not a guarantee of token streaming.
The server still samples locally and compares history. Non-chat presence
uses a small periodic request; files, readers and quotas are not live streams.

The runtime strip is for this turn. Do not treat stored lists or workspace
checklists as live progress. Filter gateway notices recorded as user rows
from history, previews and turn detection. Keep public steps and status
separate from private reasoning. Verify cold reconnect, a same-ID edit,
empty history, rapid pane switches and a notification during a running task.

## From speech to a task

Search Catalog for `Mic` or `Voice`. Open Chat's handbook section **Talk to
a direct chat** in `workstation/mission.md`. Rooms do not take calls.

**Mic** turns speech into editable text on the device. Windows can show a
preview before local recognition finishes. Only the submitted text goes to
the agent. **Voice** opens a menu. Starting a call sends audio to the
selected provider. The Hub handles setup and keeps credentials on the
server. The browser carries audio over WebRTC. Google Live and Duplex use
the same preset per identity and consume API usage separately from agent
work. Native means subscription-only GPT-Live for Hermes, an interactive
terminal handoff for AGY, or the OpenClaw app for Talk.

The transcript shows the conversation. The draft is a proposed request,
not evidence of delivery. Review it and send it to the named chat. Only
chat acceptance means sent or queued. Automatic submission of limited
named questions and sharing a reply excerpt are separate opt-ins. Check
the full answer in chat. Do not retry an uncertain submission blindly.

The clock shows elapsed time. After 25 seconds without user speech the
HUD warns; at 30 seconds it disconnects without redialling. Ending audio
does not cancel work. On hangup, timeout or panel close, the unsent draft
moves once into the same chat's message box. Review existing text and
attachments too. Do not restore sent or dismissed requests, copy the log
into a message or carry a draft across sessions. Reloading loses drafts.

## Rules

- Keep browsing distinct from acting. Tool forms run the read-only
  connector, while chat, job controls and file actions target the selected
  owner. Check the recipient and current state before making a change.
- Keep status colors and text consistent across screens. Preserve the
  meaning of financial chart colors and units in both themes. Respect
  reduced motion and retain keyboard access without relying on animation.
- Charts: compare timing across metric lanes, not heights on different
  scales. Inspect dates, units and exact values against the statement.
  Use the optional dual axis only when both scales are clear. A gap is not
  zero; a trading day is not a filing date. Prices are not streaming quotes.
- The Hub is a private operator surface. Do not publish console links or data.
- Every time appears in Suggi's own zone (Central European Time), with
  the zone named; files, logs and the database keep UTC.
- A page names its author, when its file was created (the front
  matter's id, else the commit that added the file) and its length in
  words.
- Files of the Hub are ASCII; text from the repositories is always
  escaped.

## Studio, Memory and Database

Studio is the media gallery. The `workstation-studio` skill records each
result with a note holding the prompt, model, maker, time, a
cost estimate and Google's usage record. Writing goes through a hidden
temporary name, so the Hub never lists a half-written file. The Hub only
reads the folder.

Memory reports each source separately. Never add two copies of a bank
or treat unavailable counts as zero. A paused sample applies to the Hub
reader, not to the underlying service. Opening a console can lead to real
edits, model calls and costs. Source and transfer rules are in
`research/insights/hindsight-system.md`.

The Database activity list exposes detail on demand. Filter the table
index, sort by a heading without losing the filter, then open a row for
full values. Use the provider's Billing page to settle a charge. An
import can be included in Retain; page retrieval and refresh are separate.
A reported balance and an older receipt can have different cutoffs.

The Database desk reads the connector's tool catalog. Workspaces are
indexed separately, including root Markdown handbooks. Use `schema` and
`read` by exact path and heading instead of keeping a second manual.
The indexed copy follows commits, not unsaved edits. The `fleet-database`
skill explains source selection, verification and correction at the owner.
A connector's catalog is not proof of a chat's permissions: compare fresh
discovery with the client's selection. Read-only connections omit `write`
and the handler still rejects it. A tool name opens filtered call history;
Info explains the operation and links to the console where available.

Data pages through tables. Tools builds forms from the connector's input
schemas and runs a read-only selection. `repo_search` finds a source and
path; `read` retrieves a section or successive pages. Request `logbook`
explicitly for events. Use `schema` and `sql` for exact questions. Owned
table writes stay in authorized agent clients, outside the console.

Google's `gemini-decision-2` is the default for optional checks: `screen`
ranks items, `check` tests claims, `overlap` flags duplication or conflict,
and `review` flags possibly outdated memories. Judging sends text to a
provider and may cost money. Send only authorized material. A score points
to evidence to inspect; it does not authorize an edit or decide health.

A separate read-only memory mirror can answer structured questions about
facts and their sources. Check the mirror's date and backend first during
a transfer. The memory service remains authoritative for current evidence
and retrieval by meaning. The mirror helps with dates and counts, joining
observations back to facts and spotting contradictions. Checking a candidate
against primary evidence is the author's job. Correct the source fact, not
the derived observation. For current instructions, consult the live decision
register rather than ranking historical statements by similarity.

## Standalone Desktop Client

To avoid browser chrome (tabs, address bar, bookmarks) and keep full screen
area while staying automatically in sync with VPS Hub releases, the Windows
client is a thin native WebView2 shell rather than an Electron bundle:

- **One application:** The shell uses the system's Evergreen WebView2
  runtime. The VPS serves the UI, not a video stream. Reloading the window
  retrieves a new release without copying a database to the workstation.
- **Window and link hygiene:** Per-monitor DPI awareness (`PerMonitorV2`),
  dark/light native titlebar synced via `DwmSetWindowAttribute` and a
  `data-theme` observer, custom multi-resolution icon, single-instance
  focus activation (`Ctrl+N` opens a second independent Hub window),
  `F11` borderless fullscreen, remembered monitor bounds, and a warm-neutral
  offline retry screen. Same-origin `NewWindowRequested` targets open in a
  companion Hub window; external `https://` links open in the default
  browser. Native file upload, drag-and-drop, clipboard paste, and downloads
  work directly without wrapper workarounds.
- **Server-side PWA fallback:** The Hub also serves `/manifest.webmanifest`
  with `display_override: ["window-controls-overlay", "standalone"]` for
  secondary devices (laptop or mobile).

## Operations

- Build changed visuals in staging per `frontend/README.md`. Run
  `node frontend/proof.mjs` to check the source, lock and bundle agree.
  Exercise Python, JavaScript and specialist UI tests. Check a quiet feed,
  a missing sample, a real source value and the application check. Inspect
  real pages in both themes from phone through wide desktop. Check for
  overflow, console errors and layout shift after asynchronous data arrives.
  Exercise reordering by pointer and buttons, reload, then reset. Compare
  inherited styles on the Investing desk before release.
- Review the source diff and test the combined candidate. `release.py build`
  checks the tree and packages runtime files under a content-derived ID.
  `verify` checks the bundle. `activate` changes selection, not the running
  service. Restart only an idle Hub. Compare the process directory and
  `/healthz` ID, served asset bytes and a chapter through both readers.
  Smoke-test the affected pages from the published client address.
  On failure verify the previous bundle, use `rollback` and repeat the
  restart and checks. This cannot reverse data or connector changes.
- The operator's `hub_ops` MCP separates liveness (`health`), asset and
  connector checks (`regression`) and local aggregates (`telemetry`). The last
  reports quota file age, catalog coverage, local mirror ages and bounded
  tool activity. Database uses the same checks, cached briefly. Read the
  latest result beside timeouts, denials, errors and successful p95. Each
  bar represents two hours, scaled by row. Hermes wrapper results are not
  connector results. Do not equate missing evidence with zero or a green
  light. An unchanged catalog can be old without being wrong. These checks
  neither exercise a conversation nor verify a provider balance.
- Before selecting a release, the activation gate checks the current assets,
  fresh named discovery and reviewed tool definitions. A running checker can
  still have an older list. Compare the actual coverage, not just its score.
  Read `health.fleet` separately from the HTTP result. `telemetry.fleet`
  gives the cached route checks and distinguishes new connections from
  the last observed turn. Check the sample age before acting. See
  `research/insights/role-owned-mcp-tools.md` for release ownership,
  receiving-client checks and recovery when the lists differ.
- Keeper's procedure: Morpheus's skill `workstation-hub-ops`; the full
  private blueprint is `HUD.md` in Morpheus's workspace.

## Limits

- The tool console runs read-only operations serially. Chat and Jobs
  can launch work. A ready indicator is not an end-to-end execution test.
- Search by meaning depends on the shared embedding service and handles
  one query at a time.
- Large files and binaries need an authorized source reader outside the volume view.
- Quotas are samples. They can be stale or paused, and account-wide usage
  may include clients outside the Hub.
- The Logbook, Library and Reflections desks follow the database, which
  is rebuilt when a clone changes, so they can trail a fresh commit by
  about a minute.
- Automated checks cannot confirm video playback: the headless browser
  used for checks loads no media at all, so a video is verified by its
  file and its byte-range answers, and finally by Suggi's own browser.

## Cross-Links

- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- [Backstage TechDocs](https://backstage.io/docs/features/techdocs/) and
  [Diataxis](https://diataxis.fr/) -- keep guides near code and separate
  task instructions from reference. Neither is a runtime dependency.
- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) --
  interactive resources in supporting hosts, with a text fallback here.
- [W3C: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
  -- motion control belongs next to the scene.

- `research/insights/brain-search-system.md` -- the index and query tool
  behind search by meaning.
- `research/insights/hindsight-system.md` -- memory ownership and restore checks.
- `logbook/protocol.md` -- the logs the Logbook desk shows.
- `governance/system-blueprint.md` -- the org and repositories the
  volumes mirror.
