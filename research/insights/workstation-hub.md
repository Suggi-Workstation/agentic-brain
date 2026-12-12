---
name: workstation-hub
id: 20261130T170255Z
tier: insight
status: active
source: []
author: Morpheus
tags: [workstation-hub, architecture, vps, reference, logbook, brain-index]
links:
  - research/insights/brain-search-system.md
  - research/insights/hindsight-system.md
  - research/insights/antigravity-manual.md
  - logbook/protocol.md
  - governance/system-blueprint.md
---

# Suggi's Workstation Hub -- Blueprint

Suggi's Workstation Hub is the fleet's unified browser interface on the
VPS, giving Suggi one window onto the fleet's agents, workspaces,
repositories, investing dashboard, media studio, memory consoles, and
fleet database `suggi-vps.db`. It lives in `/opt/workstation-hub`, runs
as a threaded Python HTTP server under systemd (paired with thin local
chat bridges for non-Hermes harnesses), and is reached only from Suggi's
own devices over the tailnet. Repositories, workspaces, and database
tables stay strictly read-only through the Hub; interactive actions are
limited to same-origin read-only tool runs and live agent chat messages.
Morpheus builds and maintains it; Neo and Trinity co-own the Investing
Dashboard content from the shared investing runtime, and Cato maintains
the Collective HUD board from its runtime directory. On Windows
desktops, a thin native WebView2 shell (`Suggi Workstation`) wraps the
Hub directly with no browser chrome (tabs, address bar, or bookmarks).

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Server | `/opt/workstation-hub/hub.py` | Main HTTP server: repo catalogs, Markdown rendering, database views, cached WebP Studio thumbnails, routing, and API endpoints. Uses Python stdlib `http.server` with markdown-it-py, PyYAML and Pygments from `/opt/repo-tools/venv`. |
| Chat, Jobs & Files backend | `/opt/workstation-hub/hub_chat.py`, `hub_jobs.py`, `hub_files.py`, `hub_fs_ops.py`, and `/opt/workstation-hub/bridges/` | Connects all six interactive agents plus three pipeline subagents across Hermes (`HER`), Antigravity (`AGY`), and OpenClaw (`OC`). Provides live semantic status (`ready`, `working`, `teammate`, `error`), live/saved thinking and tool/diff traces, a mid-turn message queue with push/steer for every harness, cross-harness group rooms (`hub_rooms.py`), unified multi-harness cron management (native Hermes CLI, cached OpenClaw CLI, persistent Antigravity scheduler), and a full Linux VPS File Explorer with atomic edits, drag-and-drop upload, and recoverable `trash-put` deletion while preserving native per-user Linux ownership through peer bridges. |
| Investing Dashboard | `/opt/workstation-hub/hub_investing.py` | Renders Neo and Trinity's co-owned private Investing Dashboard from `/srv/investing/runtime/hud/` (`PORTFOLIO.md`, `DASHBOARD.md`) and `investing-hub/companies/`, keeping Main (EUR vs MSCI World) and Indo (IDR vs IHSG) strictly separate. |
| Collective HUD | `/opt/workstation-hub/hub_collective.py` | Renders Cato's private operational board from `/srv/collective/runtime/hud/` (`status.json`, `DASHBOARD.md`), runtime inventory, and fleet reports. |
| Desktop client | Native Windows WebView2 shell (`SuggiWorkstation.exe`, ~1.2 MB total on disk) + `/manifest.webmanifest` | Standalone borderless-capable Windows app compiled with built-in `.NET Framework 4.8` `csc.exe` against Microsoft's Evergreen Edge WebView2 SDK (no bundled Chromium, no Chrome tabs/address bar/bookmarks). Routes same-origin new-window links into companion Hub windows and external links to the default browser, syncs native dark/light titlebar with Hub theme, preserves window geometry, and shows a warm retry screen when offline. |
| Configuration | `/opt/workstation-hub/config.json` | Title, loopback bind, configured volumes (key, name, link prefix, path, GitHub URL, search tool, layout), database path, Studio folder, and memory console links. |
| Layouts | `/opt/workstation-hub/layouts/<volume>.json`, or tracked `workstation-hub.json` at a clone root | Book-like Contents of each volume: tagline, parts in reading order, grouping, sort order, and appendix folders. |
| Look and behaviour | `static/hub.css`, `static/hub.js`, `static/chat.js`, `static/jobs.js`, `static/files.js`, `static/theme.js`, `static/icon.svg`, self-hosted fonts in `static/fonts/` | Calm dark-first design with collapsible left sidebar (nested 6-agent `Chat` list with semantic status dots, micro-roles, and `HER`/`AGY`/`OC` badges), search palette (`Ctrl K`), proportional native meters, Focus / Split 2-Up / Rooms chat with a bottom live activity dock and height-capped trace footers, segmented right `WORKSPACE / JOBS` panel, fleet-wide `/jobs` control center, drag-and-drop `/files` Linux File Explorer with split Markdown preview and inline editor, Finder-style workspace browser, and fullscreen Studio cinema lightbox. |
| Quota reader | `/opt/workstation-hub/quota.py` | Every 30 minutes reads remaining Google Antigravity quota via `agy -p /usage` (zero model tokens) and writes a JSON snapshot for the Database page. |
| Tests | `tests/test_hub.py` | Builds temporary git repos, database, and Studio files; verifies serving, traversal/symlink refusal, strict CSP (zero inline styles/scripts), CSRF checks, and Hub routes. |
| Services | `workstation-hub.service`, `trinity-chat.service`, `cato-chat.service`, `ava-chat.service` | Sandboxed systemd units listening on loopback only; Tailscale Serve publishes the Hub exclusively to the tailnet. |
| History | local git in `/opt/workstation-hub` | Every change is committed locally; nothing of the Hub sits in a public repository. |

## The Screen

One uniform left sidebar organizes navigation into five groups:
Workstation (`Overview`, `Chat`, `Jobs`, `Workspaces`), Knowledge
(`Logbook`, `Library`, `Reflections`), Volumes (`Brain`, `Forge`,
`Investing`), Desks (`Studio`, `Investing Hub`, `The Collective`), and
System (`Files`, `Memory`, `Database`); an open section's items expand
inside the sidebar. One shared top bar, built once for every page, holds
the location on the left, live agent status in the middle, and the
`Ctrl K` search and dark/light switch on the right.

| Page | Path | Shows |
|:--|:--|:--|
| Overview | `/` | Quick-launch 6-agent (3x2) dock with unified semantic status dots (green ready, amber pulsing working, purple pulsing teammate call, red error), micro-roles, and `HER`/`AGY`/`OC` tags; Logbook/Library/Reflections KPI cards with log-scaled weekly sparkline, 26-week activity heatmap, exact proportional author bars, newest logbook entries and reflections, and volume cards. |
| Chat | `/chat` | Multi-harness chat for all 6 agents (`Morpheus`, `Neo`, `Cassandra`, `Trinity`, `Cato`, `Ava`) with one uniform warm neutral palette (stone/taupe/sand/walnut, zero blue; distinct semantic color coding for headers, links, file links, code, and muted italics) and three modes: Focus (one agent plus the right `WORKSPACE / JOBS` panel), Split 2-Up (two independent live panes with aligned single-row headers on any harnesses), and Rooms (cross-harness group chats addressed by `@name` or recipient chips, each agent answering in parallel in an isolated room session). Supports PC file attachments (`+ Attach`, drag-and-drop, and `Ctrl+V` paste -> non-git group-shared `/srv/chat-uploads/<agent>/`, 25 MB cap) and clickable `file://` (with `#L` line anchors) and VPS file links that open directly into `/files` preview in a new window with one-click download badges (`/api/files/download`). Answers come first; steps and thinking sit in a collapsible, height-capped trace footer (with direct File Explorer links on file steps). Directly above the composer sits a calm bottom deck (collapsed by default to preserve conversation space): a unified runtime strip surfacing live turn tasks, Antigravity swarm workers with a collapsible shared message board, nested subagents (with 1Hz live ticking clocks, progress, active countdown timer bars, and click-to-expand live thinking + recent steps), and running background processes or scheduled timers across Hermes, Antigravity, and OpenClaw, followed by a compact Activity bar and a fixed single-line live Thinking Ticker pinned at the very bottom line (always updating across all three harnesses, click-to-expand with a tail-follow scroll latch). Header displays an accurate single-call threshold-colored context pill, and the composer adds a floating `/` slash-command palette, user-message reuse, and a scroll-jump pill. While an agent works, Enter queues the next message (editable queue tray) and Push Now steers the running turn (native steer on Hermes; stop-and-resubmit on the bridged harnesses); Stop holds the queue. Full Markdown: nested and task lists, aligned tables, callouts, copyable code blocks. |
| Jobs | `/jobs` | Fleet-wide scheduled jobs dashboard covering all 10 agents (6 core peers + Hermes Librarian, Librarian (AGY), Analyst, Researcher) across Hermes (`HER`), Antigravity (`AGY`), and OpenClaw (`OC`) with filter tabs, ON/OFF toggle switches, CET schedules, Run Now, and full Create/Edit modal. |
| Workspaces | `/workspaces` | First-class 6-agent Finder/IDE file browser with agent tabs, collapsible folder tree (closed by default with Expand/Collapse toggle), filename filter, parsed YAML frontmatter chip strip, and rendered Markdown/code reader. |
| Files | `/files` | Full Linux VPS File Explorer under `System`: pinned quick-jump locations, collapsed breadcrumbs with direct path jump, sortable Finder table, drag-and-drop upload and move, split Markdown/image/PDF preview and inline code editor (`Ctrl+S`), download, folder/file creation, rename, and recoverable `trash-put` delete. |
| Studio | `/studio` | Media-first gallery served via cached 720px WebP thumbnails and video poster frames (generated once with `ffmpeg` and cached immutably), one-row collection/kind filters, and a fullscreen cinema lightbox with keyboard navigation, full prompt drawer, Copy Prompt, and Open Original. |
| Logbook | `/logbook` | Unified append-only feed across all repositories, newest first, grouped by day in CET/CEST with log/month facets and full-text search. |
| Library | `/library` | Library topics by domain and review state. |
| Reflections | `/reflections` | Agent reflections as a chronological journal. |
| Memory | `/memory` | The VPS core server and the external PC/laptop server as two columns of banks; each bank opens the official Hindsight Control Plane console inside the Hub (kept official, never reimplemented). |
| Database | `/database` | Five-tile status strip, aligned Google Antigravity quota cards with proportional meters, MCP connector tool reference, 24h call log, agent writes, workspace catalog, sources, and table schemas; sub-tabs for Data (`/database/data`), Tools (`/database/tools`), and Runs (`/database/runs`). |
| Investing Hub | `/investing-desk` | Co-owned by Neo and Trinity: private tailnet-only Investing Dashboard rendered from the shared runtime outside git (`/srv/investing/runtime/hud/` `PORTFOLIO.md` and `DASHBOARD.md`; `db/investing.db` with its engines). Tabs: Portfolios (Main EUR vs MSCI World and Indo IDR vs IHSG, strictly separate), Screeners, Valuation Tools, Companies, and Database & Repo, which carries the quarterly completion panel read from `quarterly_watcher.py`. |
| Volume, Part, Document | `/<volume>/...` | Book-like Contents, section lists, rendered Markdown/log/code reading view with outline, details, related links, and backlinks. |
| Search | `/search` | Exact word search via `git grep` or hybrid semantic search via each repository's index tool. |

## How It Works

1. A request arrives through Tailscale Serve at the loopback port. Only
   GET and HEAD are answered, plus one POST, a tool run sent by the Hub's
   own form (a request from any other site is refused); every other
   method gets 405.
2. For a volume page the program looks at the clone's HEAD and git index
   at most every ten seconds. When either changed, it rebuilds that
   volume's catalog from `git ls-files`: titles, parts and groups from the
   layout, links between files, backlinks. Page text is read live from
   the working copy, so a watcher pull shows at the next click; rendered
   pages are cached by content, a few dozen at a time.
3. A path becomes a page only when git tracks it as a regular file of a
   configured clone. Untracked files, `.git`, symbolic links and files
   above 1.5 MB (left to GitHub) are never served.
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
7. Studio lists `/srv/studio/<yyyy>/<mm>/` and pairs each image or video
   with the JSON note of the same name. A file is served only when its
   path matches the name pattern (lowercase letters, digits and hyphens;
   png, jpg, webp, mp4, webm) and no part of the path is a link; video is
   served in byte ranges so players can seek.
8. Every answer carries a strict content policy: scripts, styles, fonts,
   images and media only from the Hub itself, no inline style or script,
   no framing.

## Rules

- Read-only for the agents' data: the Hub never writes to a clone, the
  database's tables or the Studio folder; its tool console starts the
  connector with writing switched off and its caller named, one run at a
  time; its own files are read-only to the service.
- Nothing loads from outside the server: fonts are self-hosted, and no
  page calls another site.
- Design (Suggi): simple, clean and minimal, with the feel of an
  operating system (top bar, panes, status line); soft and rounded: one
  clean sans typeface for all text, one radius scale (small controls,
  default surfaces, larger cards, pills for tabs, chips and buttons), and
  quiet card shadows; a small hub logo marks the name and the browser tab;
  muted colours that only
  code meaning, one per volume, in both themes; reading pages use the full
  width between the panes; images and video appear only in Studio; a
  book-like Contents opens every volume; anything new takes a name in the
  "Suggi's Workstation" family.
- No login: the Hub is reachable only on Suggi's tailnet, and the
  repositories it shows are public.
- Every time appears in Suggi's own zone (Central European Time), with
  the zone named; files, logs and the database keep UTC.
- A page names its author, when its file was created (the front
  matter's id, else the commit that added the file) and its length in
  words.
- Files of the Hub are ASCII; text from the repositories is always
  escaped.

## Studio, Memory and Database

Studio is the Hub's only window that shows pictures. The files come from
the `workstation-studio` skill, which calls Google's Gemini API with
Suggi's AI Studio key (image, video, and a text second opinion) and
writes each result with a note holding the prompt, model, maker, time, a
cost estimate and Google's usage record. Writing goes through a hidden
temporary name, so the Hub never lists a half-written file. The Hub only
reads the folder.

Memory links to Hindsight's own console (the Control Plane that ships in
the Hindsight image), which runs inside each Hindsight server's API
container. The console reads, edits and deletes memories, shows documents,
entities, mental models and pages, and runs recall, reflect and page
refreshes by hand; its actions are real and permanent. The Memory desk
lists both servers side by side with each bank's figures, read from the
console's own loopback routes, and opens a bank's console page inside
the Hub frame; the Hub keeps no memory key and runs no model. The
memory system itself is described in `research/insights/hindsight-system.md`.

Database shows the fleet database and the MCP connector through which
the agents query it. Each agent's workspace is
catalogued in a database file of its own (core files, SOUL.md included,
and the folders its workspace search indexes); the connector attaches an
agent's own file only, and the admin's connection all of them. The desk
reads the connector's own code for its tools and limits, so it cannot
describe a different connector than the agents get, and a call log the
connector writes (kept 90 days). It follows 2026 guidance on showing
agent tools to people: what each tool may do, one light per part rather
than one light for everything, a summary first with the raw input one
click away, secret-looking values hidden before display, and a lasting
record of every call and every write.

Two more views make the desk a working tool, after 2026 practice in data
browsers (Datasette: table pages with facets and paging, a page per row,
the SQL always visible) and in tool playgrounds (MCP Inspector, the
Anthropic Console: a form built from the tool's own input schema, the
raw answer kept). Data pages through every table; Tools runs the same
connector the agents run, so Suggi sees exactly what an agent would get.
A slow run opens on a status page that he re-checks himself or lets
re-check every few seconds; a page that reloads by itself, unasked,
fails the accessibility rule on timing (WCAG 2.2.1). Judge answers show
as whole percents with a word band and a bar, the item marked unsure in
the middle band, because studies of how people read probabilities
disagree on numbers versus words, so both are given.

The connector's tools follow the search-then-read pattern: `search` (the
query skills' hybrid search over the three repositories and the agent's
own workspace -- breadcrumb BM25 plus dense vectors with convex score
fusion and a margin-gated single-call listwise `gemini-decision-1`
reranker, with tokens logged to `calls.db` -- plus `scope="memory"` over
mirrored banks and `scope="logbook"` over `log_fts`, excluded from
`scope="all"`) returns paths and passages, `read` loads one file in pages,
and `sql` and `write` handle exact questions and the agents' own tables.
Four tools put a fast decision model (Google's `gemini-decision-1`:
calibrated yes/no, score or choice answers, no generated text) between
the agent and the text: `screen` ranks many items against one question,
`check` tests one text against a checklist or its claims, and `overlap`
asks, before a write, whether a draft contradicts or already repeats the
most similar files, both questions at once so a near-duplicate cannot
hide a contradiction, and `review` holds an agent's memories on one
subject against a current file and asks of each, in one request, whether
the file agrees, shows it outdated or says nothing, whether it records a
passing state, and how much it will matter later. Their answers are marked as calibrated guesses,
middle-band answers as unsure, and every answer is logged so thresholds
can be set from the fleet's own traffic, because 2026 tests found such
models overconfident outside vendor benchmarks. A running chat keeps its
tool list: a new connector version reaches it because the server
announces changed tools after its first call, while a changed server
entry needs the backend's MCP reload for that chat (a minute job sends it
once the chat is idle) and, for a chat open in the desktop app, a backend
restart.

Each agent's memory bank is mirrored read-only into the same database,
in the file only that agent and the admin can open: facts, experiences
and consolidated observations with their dates, entities and sources,
plus mental models and pages. The memory system stays the source and the
only search by meaning. The copy, read through its official API every
two minutes with a count check and an hourly full read, serves what
similarity search does poorly: lists by date and type, counts, the facts
behind an observation, and decision-model checks such as whether a new
fact contradicts something already remembered. 2026 research supports
the split: in APEX-MEM a SQL tool over memory gained most when used next
to search rather than instead of it, and similarity alone cannot tell
which version of a fact is current (StaleBench). On its first day the
screen found a superseded fact still in memory, which was then
invalidated at the source. Retired memories stay listed with when and
why, and each agent curates its own bank with the memory system's own
tools (retire with a reason, correct, restore; no deletion): the judge
flags, the agent reads the candidate and checks the live record, and
only then retires it. An observation is never retired itself; its
facts are, and the memory system recomputes it. Suggi's decisions sit in
a register table (in force, replaced or withdrawn, with what replaced
them), because a list that says which version is current answers that
question better than any similarity search.

## Standalone Desktop Client

To avoid browser chrome (tabs, address bar, bookmarks) and keep full screen
area while staying automatically in sync with VPS Hub releases, the Windows
client is a thin native WebView2 shell rather than an Electron bundle:

- **Why Evergreen WebView2 over Electron or Tauri:** On Windows, both
  Electron and WebView2/Tauri run Chromium processes (~105-145 MB private
  working set for one window), so RAM is comparable, while Electron adds
  ~350+ MB of bundled Chromium per app and requires rebuilding every 8 weeks
  for engine security patches. A thin `.NET Framework 4.8` WinForms +
  official `Microsoft.Web.WebView2` NuGet wrapper compiles directly with
  Windows' built-in `csc.exe` (~40 KB `.exe`, ~1.2 MB total folder with the
  three Microsoft WebView2 DLLs), uses the OS-updated Evergreen WebView2
  runtime, and needs zero Visual Studio or Rust toolchain installs.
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

- Change: edit in `/opt/workstation-hub`, run `tests/test_hub.py` and
  `hub.py --check` (every volume must show pages and parts), commit in
  the local git, then restart `workstation-hub.service`: code,
  configuration, layouts and static files are read once at start.
- Check in a browser after each visible change: light and dark, about
  1440, 900 and 430 pixels wide, no sideways scrolling of the top bar,
  no content-policy or script errors.
- Health: the service is active and `/healthz` answers with each
  volume's head and page count and whether the database is readable.
- Keeper's procedure: Morpheus's skill `workstation-hub-ops`; the full
  private blueprint (addresses, settings, the database's MCP connector,
  the memory servers) is `HUD.md` in Morpheus's workspace.

## Limits

- It shows and searches, and runs the agents' read-only tools; it does
  not edit, comment, approve or run agents. Tool runs wait in line, one
  at a time.
- Search by meaning depends on the shared embedding service and handles
  one query at a time.
- Large files and binary files stay on GitHub.
- The quota box is at most about 30 minutes old and shows the Google
  plan only; Claude's plan is read in Claude's own settings.
- The Logbook, Library and Reflections desks follow the database, which
  is rebuilt when a clone changes, so they can trail a fresh commit by
  about a minute.
- Automated checks cannot confirm video playback: the headless browser
  used for checks loads no media at all, so a video is verified by its
  file and its byte-range answers, and finally by Suggi's own browser.

## Cross-Links

- `research/insights/brain-search-system.md` -- the index and query tool
  behind search by meaning.
- `research/insights/hindsight-system.md` -- the memory servers whose
  consoles the Memory desk embeds.
- `logbook/protocol.md` -- the logs the Logbook desk shows.
- `governance/system-blueprint.md` -- the org and repositories the
  volumes mirror.
