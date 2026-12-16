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
  - research/insights/role-owned-mcp-tools.md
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
chat bridges for non-Hermes harnesses). Repository readers, workspace readers and the table browser
are read-only. Files, Jobs, Chat and console actions have real effects.
Morpheus builds and maintains it; Neo and Trinity co-own the Investing
Dashboard content from the shared investing runtime, and Cato maintains
the Collective HUD board from its runtime directory. On Windows
desktops, a thin native WebView2 shell (`Suggi Workstation`) wraps the
Hub directly with no browser chrome (tabs, address bar, or bookmarks).

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Server | `/opt/workstation-hub/hub.py` | Main HTTP server: repo catalogs, Markdown rendering, database views, cached WebP Studio thumbnails, routing, and API endpoints. Uses Python stdlib `http.server` with markdown-it-py, PyYAML and Pygments from `/opt/repo-tools/venv`. |
| Chat, Jobs and Files | `hub_chat.py`, `hub_rooms.py`, `hub_jobs.py`, `hub_files.py`, `hub_fs_ops.py`, `bridges/` | Route each action to the owning harness. Shared files are not shared chat history. |
| Peer desks | `hub_investing.py`, `hub_collective.py` and matching browser assets | Separate owner implementations. Change the frame only; check inherited styles. |
| Desktop client | Native Windows WebView2 shell (`SuggiWorkstation.exe`, ~1.2 MB total on disk) + `/manifest.webmanifest` | Standalone borderless-capable Windows app compiled with built-in `.NET Framework 4.8` `csc.exe` against Microsoft's Evergreen Edge WebView2 SDK (no bundled Chromium, no Chrome tabs/address bar/bookmarks). Routes same-origin new-window links into companion Hub windows and external links to the default browser, syncs native dark/light titlebar with Hub theme, preserves window geometry, and shows a warm retry screen when offline. |
| Configuration | `/opt/workstation-hub/config.json` | Title, loopback bind, configured volumes (key, name, link prefix, path, GitHub URL, search tool, layout), database path, Studio folder, and memory console links. |
| Layouts | `/opt/workstation-hub/layouts/<volume>.json`, or tracked `workstation-hub.json` at a clone root | Book-like Contents of each volume: tagline, parts in reading order, grouping, sort order, and appendix folders. |
| Browser | `static/` | Self-hosted fonts, warm light and dark themes, keyboard search, status lights, independent chat panes, file editor and Studio lightbox. |
| Quotas | `quota.py` | Periodic provider snapshots, separate dated Hindsight receipt and usage details. |
| Tests | `tests/` | Python integration fixtures and JavaScript tests for transport, chat, voice and layout. |
| History | Local version control | Do not publish private runtime data or the Hub source. |

## The Screen

The sidebar groups Workstation (including Studio, Investing Hub and The
Collective), Knowledge (Volumes, Logbook, Library, Reflections) and System
(Files, Memory, Database). A visible top picker switches repositories or
workspace owners without duplicating them in the sidebar. One shared top bar holds
the location on the left, live agent status in the middle, and the
`Ctrl K` search and dark/light switch on the right.

| Page | Path | Shows |
|:--|:--|:--|
| Overview | `/` | Summary line and reorderable sections for agent status, activity calendar, log entries, volume links, recent updates and reflections. Drag or use move buttons. Reset returns to default; order is local to this browser. |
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
| Investing Hub | `/investing-desk` | Separate investing dashboard maintained by Neo and Trinity. |
| The Collective | `/collective` | Separate operational dashboard maintained by Cato. |
| Volume, Part, Document | `/<volume>/...` | Scan the contents, expand chapter previews, follow folios or read with a single collapsible panel for context and references. |
| Search | `/search` | Exact word search via `git grep` or hybrid semantic search via each repository's index tool. |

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
8. Scripts, styles and fonts are self-hosted. Only approved local memory
   consoles may be framed. The hosted dashboard opens in a separate tab.

## Chat and activity

Cato HER and Cato AGY are two direct routes to one role. They use the
same working directory and skill files, not a file synchronization job.
Conversation histories, drafts and runtime state belong to the route.
Use one at a time. A busy check inside the Hub cannot lock external clients.
Keep one participant in Rooms and one catalog in Workspaces. A shared role
does not imply both runtimes have automatic retention enabled.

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

## Rules

- Keep browsing distinct from acting. Tool forms run the read-only
  connector, while chat, job controls and file actions target the selected
  owner. Check the recipient and current state before making a change.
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
- The Hub is a private operator surface. Do not publish console links or data.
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

Two more views make the desk a working tool, after 2026 practice in data
browsers (Datasette: table pages with facets and paging, a page per row,
the SQL always visible) and in tool playgrounds (MCP Inspector, the
Anthropic Console: a form built from the tool's own input schema, the
raw answer kept). Data pages through every table; Tools runs the same
connector in read-only mode, with the selected workspace scope.
A slow run opens on a status page that he re-checks himself or lets
re-check every few seconds; a page that reloads by itself, unasked,
fails the accessibility rule on timing (WCAG 2.2.1). Judge answers show
as whole percents with a word band and a bar, the item marked unsure in
the middle band, because studies of how people read probabilities
disagree on numbers versus words, so both are given.

The connector's tools follow the search-then-read pattern: `repo_search` (the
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
models overconfident outside vendor benchmarks. A running chat may cache
its tool list. Check discovery in a fresh client and the intended chat
separately. Do not restart an active agent just to refresh a menu.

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

- Exercise Python and JavaScript tests and the application check. Inspect
  real pages in both themes from phone through wide desktop. Check for
  overflow, console errors and layout shift after asynchronous data arrives.
  Exercise reordering by pointer and buttons, reload, then reset. Compare
  inherited styles on the independently maintained desks before release.
- Reload only an idle Hub after checking for child turns. Compare served
  assets against the tested files and smoke-test each owned section.
- The operator's `hub_ops` MCP separates liveness (`health`), fixed static
  asset checks (`regression`) and local aggregates (`telemetry`). The last
  reports quota file age, catalog coverage, local mirror ages and bounded
  tool activity. Database uses the same checks, cached briefly. Read the
  latest result beside timeouts, denials, errors and successful p95. Each
  bar represents two hours, scaled by row. Hermes wrapper results are not
  connector results. Do not equate missing evidence with zero or a green
  light. An unchanged catalog can be old without being wrong. These checks
  neither exercise a conversation nor verify a provider balance.
- Read `health.fleet` separately from the HTTP result. `telemetry.fleet`
  gives the cached route checks and distinguishes new connections from
  the last observed turn. Check the sample age before acting. See
  `research/insights/role-owned-mcp-tools.md` for release ownership,
  receiving-client checks and recovery when the lists differ.
- Keeper's procedure: Morpheus's skill `workstation-hub-ops`; the full
  private blueprint (addresses, settings, the database's MCP connector,
  the memory servers) is `HUD.md` in Morpheus's workspace.

## Limits

- The tool console runs read-only operations serially. Chat and Jobs
  can launch work. A ready indicator is not an end-to-end execution test.
- Search by meaning depends on the shared embedding service and handles
  one query at a time.
- Large files and binary files stay on GitHub.
- Quotas are samples. They can be stale or paused, and account-wide usage
  may include clients outside the Hub.
- The Logbook, Library and Reflections desks follow the database, which
  is rebuilt when a clone changes, so they can trail a fresh commit by
  about a minute.
- Automated checks cannot confirm video playback: the headless browser
  used for checks loads no media at all, so a video is verified by its
  file and its byte-range answers, and finally by Suggi's own browser.

## Cross-Links

- `research/insights/brain-search-system.md` -- the index and query tool
  behind search by meaning.
- `research/insights/hindsight-system.md` -- memory ownership and restore checks.
- `logbook/protocol.md` -- the logs the Logbook desk shows.
- `governance/system-blueprint.md` -- the org and repositories the
  volumes mirror.
