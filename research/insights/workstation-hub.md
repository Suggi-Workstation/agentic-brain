---
name: workstation-hub
id: 20261130T170255Z
tier: insight
status: active
source: []
author: Morpheus
tags: [agentic-hud, workstation-hub, architecture, vps, reference, logbook, brain-index]
links:
  - research/insights/office-pipeline.md
  - research/insights/agent-office-security.md
  - research/insights/brain-search-system.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/hindsight-system.md
  - research/insights/antigravity-manual.md
  - logbook/protocol.md
  - governance/system-blueprint.md
---

# Agentic Hud -- Office Blueprint

The Agentic Hud is a private web application on the Office VPS. It is the
operator's window into the work of the team.
Open it in a browser or the Windows shell to see who is working, find a
source, inspect a tool or start a task. Looking at status starts no work.
Files, Jobs, Chat and console actions have real effects.

Morpheus maintains the VPS, the Workstation, its handbooks and the
application release. Neo and Trinity own Investing: logic, data, skills,
tools and the whole Investing page. Look, layout, data and inputs of that
page are theirs. They put a change live themselves through a publish step
that checks only that the page loads and that their own checks pass, and
that switches when no chat is in a turn. No check of the application
judges their page. A missing column is a display question; a wrong value
needs a check at its source.

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Application | `hub_asgi.py`, `hub.py` | FastAPI and Uvicorn dispatch to the same Python page and API handlers. Long-lived streams and ordinary requests have separate worker budgets. HTML, CSS and JavaScript are the client, not the database. |
| Release | `release.py`, `requirements-office.txt` | Check and package a named bundle. Verify the selected files before starting the service. State and specialist data stay outside. |
| Frame | `hub_frame.py`, `hub_ui.py`, `static/ui.css`, `static/frame.css` | One menu, one top bar and the shared parts every page is built from. |
| Sections | `hub_home.py`, `hub_agents.py`, `hub_knowledge.py`, `hub_studio.py`, `hub_system.py` and one style sheet each | One module per section. A page is either plain (Python writes the HTML) or live (one component in the browser), never both in one part. |
| Flow charts | `hub_research.py`, `hub_flow.py`, `hub_map.py`, `hub_pipeline.py`, `static/map.css` | What a pipeline consists of is data in one module; one drawing serves Home and the Research page. |
| Live state | `hub_stream.py`, `hub_mission.py`, `hub_directory.py`, `hub_find.py` | Report activity, tool availability and local search. Streams report changes; independent samples have their own clocks. |
| Browser components | `frontend/` | Svelte 5 components for Home, Chat, Jobs and Files, built with Vite. |
| Manuals | `hub_books.py`, `docs/catalog.json`, `docs/<book>/<chapter>.md` | One chapter source for the operator and scoped agent readers. |
| Chat, Jobs and Files | `hub_chat.py`, `hub_rooms.py`, `hub_jobs.py`, `hub_files.py`, `hub_fs_ops.py`, `bridges/` | Route each action to the owning harness. Shared files are not shared chat history. |
| Direct speech | `frontend/src/chat/`, `hub_voice.py`, `hub_voice_native.py`, `hub_wire.py`, `bridges/agy_voice.py` | Dictate or call through one interface for every engine. The chat, not the audio connection, accepts work. |
| Investing | `hub_investing.py` and matching assets | The owners' page inside the common frame. It may bring its own pages, menu rows, files and inputs. |
| Desktop client | `Agentic-Hud.exe`, `/manifest.webmanifest` | Windows WebView2 or an installed web app. Both render the same release locally. |
| Configuration | `config.json` | Selects content volumes, application settings and local data readers. Keep deployment settings private. |
| Layouts | `layouts/<volume>.json` or a tracked `workstation-hub.json` at a clone root | Parts, folder grouping, order and appendices for that volume. |
| Browser | `static/` | Self-hosted fonts, warm light and dark themes, keyboard search and status lights. |
| Quotas | `quota.py` | Periodic provider snapshots, separate dated Hindsight receipt and usage details. |
| Tests | `tests/` | Python integration fixtures and JavaScript tests for transport, chat, voice and layout. |
| History | Local version control | Do not publish private runtime data or the Hub source. |

## The Screen

One menu on the left leads to the sections and shows what the open one holds.
The top bar is the same on every page: where you are, the agents with a status
dot, who runs the Library, what Research works on with its step (two runs can be
at work at once), then `Ctrl K`
search, the matching handbook and the dark/light switch. The mark is two
crescents that hold each other; only together they form the S. A repository has one color everywhere: yellow for the brain,
orange for research, green for investing.

| Section | Path | Shows |
|:--|:--|:--|
| Home | `/` | The last 24 hours as one row of small steps, each at its own time, twelve at most, each gone after a day. Then the office as one flow chart, its agents as live figures, one row per agent with current work, queue, helpers and jobs, tool calls and what was written. A fault is a few red words at its agent, never a banner. |
| Chat | `/chat` | One route per direct conversation. Focus and Split show the agent on the left, user on the right, and the work of a finished turn in one line above its answer. A running turn keeps its own order: notes, steps, current status, newest thinking. The pane beside it holds context, step bars, plan, helpers and processes. Rooms address members independently. Attachments support drop, paste and picker. |
| Jobs | `/jobs` | All schedules, grouped by agent, each tagged with its harness. Inspect state and next run before switching or starting work. |
| Chat: files | `/workspaces` | An agent's own files: tree in the menu, text with outline and facts. |
| Investing | `/investing-desk` | The page of the investing agents: portfolios, screening, companies, valuation and economics from the Investing runtime. |
| Knowledge | `/knowledge` | Everything written down in one list, newest first: documents, log entries and handbook chapters, filtered by source, kind, author, month, tag and words. One reader opens them all. A source list opens from its text and stands in no list, count or search. |
| Knowledge: volumes | `/<volume>/` | One repository: its parts, then the latest changes. |
| Knowledge: views | `/library`, `/reflections`, `/logbook`, `/handbooks`, `/pipeline` | Narrower lists of the same index: topics by domain and review state, reflections by month, log entries by day, open to read, with the archive, manuals with the component they explain, and Research on one page: the steps of studies and ideas with what was made at each, the way of one chosen run, one table of every question, plan, review, result and paper, and the insights. Texts open in place. |
| Knowledge: search | `/search` | Words across the repositories, or meaning within one volume. |
| Studio | `/studio` | Pictures and videos in rows by collection; one opens large with prompt, facts and arrow keys. |
| System | `/database` | What needs a look, then one line per part, usage limits, spending and call statistics. |
| System: views | `/database/calls`, `/database/mcp`, `/database/data`, `/database/tools`, `/database/runs`, `/database/investing` | Every connector call; every agent's tool connections; tables; a read-only console and its answers; companies, filings and prices through the Investing desk's own reader. |
| System: memory | `/memory` | Memory banks, the hosted service and the server's archive apart. |
| System: files | `/files` | File manager of the server: preview, edit, transfer, rename, move, recoverable delete. It asks before it overwrites someone else's change. |

An address that ever worked keeps working and carries its filters along.

## From an agent to a tool

Home draws the office as one flow chart, from top to bottom: the agents that ask
and decide, the subagents that work, the steps of each pipeline, and what
remains as knowledge. The server draws it as plain HTML. The browser asks for
the moving part again when the pipelines report a change, and every 20 seconds.
A box or a step is lit only while a live record names that worker and that step;
everything else stays quiet. All boxes have one size and say what the agent does
now. Several runs can be open: each has its own line and color. Click an agent for
its chat, a subagent for its jobs, a step for the texts it produced. How the
records come about is in [The office pipeline](office-pipeline.md).

### The agents as live figures

Each agent leans out of its disc as a small figure in 3D, the only thing on the
page that is not flat. The agents are humanoid androids with living faces, their
helpers plain, clunky robots. Each is a person of its own that fits its role,
with a head, arms and hands of its own; no two share a part. It does what the words
beside it say: search, read, write, calculate, check. Work needs a live record.
Those at rest stand still, and now and then one of them does a small thing of its
own, seldom a joke, which claims nothing. What made it work:

- **Make the shapes from formulas, move them in the browser.** Nothing is bought or
  downloaded. A modelling program only thins the points and bakes the shading into
  small files. Joints on springs and short scripts make the motion. A film loop
  repeats and cannot look at anyone.
- **A face is measurements first.** Half widths and depths of a skull at some heights,
  marks for brow, cheek and chin, then nose, lips and lids with a few numbers each. A new
  person is other numbers. Judge it as bare clay from three sides before any paint.
- **Match the light to the modelling program** with a chart of thousands of color
  patches rendered both ways. A common shortcut formula was visibly too bright.
- **Living skin is matt,** with soft and even redness. More gloss reads as varnished wood.
  A face always ends at a frame: a seam, hair, a collar.
- **Still at rest, clear at work.** Figures that sway all day tire the reader and hide
  who works. A breath, a blink and one small act every half minute are enough.
- **Small pictures need wider reflections.** One dot covers much of a curve; without
  that correction the lamps flash as a speckled rim around every head.
- **Eyes make it alive.** They lead, the head follows, and small quick jumps
  between two points beat a smooth glide.
- **Draw in a thread of its own,** on one canvas over the page. It kept 60 pictures a
  second on an ordinary graphics card with ten figures. Count the pictures in that
  thread: the page itself also runs smoothly when no figure is drawn at all.
- **Plan the way out first.** A still picture stands there without 3D, on a slow
  machine and under reduced motion. Out of sight nothing is drawn. A small button
  pauses everything that moves, and each computer remembers it.
- **Measure what covers what.** A test runs every act and fails when a held object
  hides the words beside it; by eye it was seen only after the release.

`/api/office/stream` sends a snapshot, changes and heartbeats. A heartbeat
confirms the connection, not activity. If the stream fails, the client can poll
instead. Unobserved does not mean idle. Open the agent's row on Home for the
actual task.

Tool activity and connections answer different questions. A connection is a
route, not a call. Inspect time buckets by pointer or keyboard.
The database and harness may both see one call; never sum the two samples.

If an agent cannot find a tool, open **Connections** under System and search
for the tool or server. Read the time and the client badge. The fraction counts ready
connections out of expected connections, not successful calls. Each server
lists the tools selected after client filters. Totals across clients count
the same tool again where it is shared. **Works, to review** means that the
tools can be used but their list or description changed since the last review;
**Not ready** means that no tool answers. Tools that a desk's own keepers
publish are not reviewed again by the operator. An unknown identifier can be
withheld even when a count is available.
The previous Hermes turn may have a different selection. Check the next
real turn before declaring that difference fixed. Do not wake an agent
or run a paid action merely to light up the board.

For public research, look for `office_research` in **Connections**. Search
for the name of an index behind it to find the same connector, not separate
servers. Its `search` finds pages, `paper_search` finds academic papers and
`read` retrieves a public source. A ready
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

The running turn is the last entry of the chat. Text written between two
steps is a note: it stays where it was written and the next step goes below
it. If a harness reports such text only as part of the final answer, close
the note yourself when the next step starts; otherwise it appears, vanishes
and returns. Show thinking as whole paragraphs, never as a clipped window.
Every harness uses the same wording and order; a part appears
only when its harness delivers it. Do not treat stored lists or workspace
checklists as live progress. Filter gateway notices recorded as user rows
from history, previews and turn detection. Show the chat's own thinking,
live and behind each answer; drop helper previews and raw provider records
before they leave the server. A blanket filter on thinking text once
removed the only part of the page that moved.

Text is live where a harness hands it out while typing: from its own
stream, or from a small reader per agent that only reads the harness's
event feed and holds the model call in flight. A call's text shows once:
from the reader while in flight, from its saved record afterwards. Text
that arrives in pieces is typed out in the page, never replayed, and shown
at once under reduced motion. Verify cold reconnect, a same-ID edit, empty
history, rapid pane switches and a notification during a running task.

## What an agent hands over

Every harness writes a finished picture or film as a line of text: a tag with
the path, or a Markdown image. A chat that only prints text shows the path, and
the work is invisible. Read all these forms in one place and show pictures,
films and sound where the agent put them; every other file becomes a link.
Serve only media types through that address, answer byte ranges so films can be
wound, and give drawings a policy that runs no script. A picture from the web
stays a link: loading it would tell a stranger that the message was read.

## From speech to a task

Open Chat's handbook section **Talk to
a direct chat** in `workstation/mission.md`. Rooms do not take calls.

One button serves speech: its menu dictates or calls. Two buttons for one
thing only made people choose twice.

**Dictate** writes down what you say. The device's own recognition keeps the
sound at home; a cloud service can write through pauses, learn names and
change the text on request. Either way only the submitted text goes to the
agent. A **call** talks to the agent. The Hub sets it up and keeps credentials on
the server. Where a harness brings a voice of its own, that voice is the
agent; a provider's voice is a helper that writes down what you want.

What you ask for during a call goes into the normal message box at once,
one line per request. A separate draft that follows the newest sentence
loses the earlier ones as soon as the talk goes on. Only your own words or
your click send the message, never words of the model, and only acceptance
by the chat means sent or queued. The matched answer is told back into the
call. Do not retry an uncertain submission blindly.

A quiet call ends by itself after a warning, but waits while the agent
works for it. Hanging up cancels no work and moves no text: it already
stands where you type. Sending each request at once is a setting, off at
first, because a misheard sentence would start work.

The voice menu is a short list, not a panel: one click on a row starts the
call, so no second button is needed. Names, keys and one word on the price
stand there; explanations are tooltips. Each key takes Alt, so typing never
starts a call, and stands beside the command it belongs to. The same key hangs
up. A running call is one low bar: who speaks, the newest words, microphone,
screen, a red way out. It can be pulled off the message box and stays where it
was put. Test pulling over links and menus: the browser would rather drag what
lies underneath.

A voice that sees can look at a shared window. That is a switch, off at the
start of every call, with a small picture of what the voice sees. The voice
only looks: it cannot click, the agent never gets the picture, and what
matters goes into the message in words.

A reply to one message or a marked passage goes out as a quote above your
text. A harness's own reply field exists in one program only; a quote reads
the same in all of them.

Three traps from building it. A voice model fills pauses with progress it
made up, unless told to be silent. A provider may ignore the session's
instructions without an error: ask the voice who it is, and if it gives
the wrong name, put the rules into the conversation itself. A harness
conversation takes one writer: hold the chat's turn for the whole call.

## Rules

- Send a message to the operator's device only for what he cannot see
  anyway. Here that is a research result: a paper, a decision, an end. An
  agent's answer is already on the open page.
- Keep browsing distinct from acting. Tool forms run the read-only
  connector, while chat, job controls and file actions target the selected
  owner. Check the recipient and current state before making a change.
- Keep status colors and text consistent across screens. Red means failure
  and no repository or run has it. A state is always written in words too. Respect reduced
  motion and retain keyboard access without relying on animation.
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

The Investing reader serves selected figures and calculations. The source
catalog records what each supplier or filing called a line. The report
library holds the documents actually collected. A filing link is not a
local document, and a working figure is not necessarily a printed one.
For a cross-check, the owners match the catalog release to the one named
by the working database. A mismatch stops the comparison. A match identifies
the release, not whether the accounting is right. Coverage and
correction rules belong in the private Investing database manual.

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
  remembered monitor bounds, and a warm-neutral offline retry screen. Same-origin `NewWindowRequested` targets open in a
  companion Hub window; external `https://` links open in the default
  browser. Native file upload, drag-and-drop, clipboard paste, and downloads
  work directly without wrapper workarounds.
- **Full screen is the maximized window without its frame,** not a mode of its
  own. Then every way Windows has to maximize or restore a window works by
  itself: button, double click, key, taskbar. The page's top bar becomes the
  title bar and shows minimize, smaller and close. A mode that only a key can
  leave is a trap, all the more because a focused web page keeps the key from
  the program around it.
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
  Exercise reordering by pointer and buttons, reload, then reset. A change
  to the frame must leave the Investing page as it is: compare its
  computed styles before and after.
- Review the source diff and test the combined candidate. `release.py build`
  checks the tree and packages runtime files under a content-derived ID.
  `verify` checks the bundle. `activate` changes selection, not the running
  service. Restart only an idle Hub. Compare the process directory and
  `/healthz` ID, served asset bytes and a chapter through both readers.
  Smoke-test the affected pages from the published client address.
  On failure verify the previous bundle, use `rollback` and repeat the
  restart and checks. This cannot reverse data or connector changes.
- The operator's `hub_ops` MCP separates liveness (`health`), a full check
  (`regression`) and local aggregates (`telemetry`). The full check compares
  every served file with the selected release, opens every page the catalog
  names, requires fresh connector discovery and reads the latest scan of the
  third-party parts in our own programs for known security holes. It names a
  page that answers but shows no data: a page once stayed empty for a day after
  its source had moved, while every file check passed. System shows the scan as
  **Program parts**. A scan that is old or did not finish counts as not
  scanned, never as clean, and an outdated part holds back no release. Telemetry
  reports quota file age, catalog coverage, local mirror ages and bounded
  tool activity. Database uses the same checks, cached briefly. Read the
  latest result beside timeouts, denials, errors and successful p95. Each
  bar represents two hours, scaled by row. Hermes wrapper results are not
  connector results. Do not equate missing evidence with zero or a green
  light. An unchanged catalog can be old without being wrong. These checks
  neither exercise a conversation nor verify a provider balance.
- Before selecting a release, the activation gate checks that the files every
  release needs are there, fresh named discovery and reviewed tool
  definitions. A release that changes only the Investing page skips this:
  a tool connection elsewhere is no reason to hold its owners back. A running checker can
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

- [The office pipeline](office-pipeline.md) -- the chain of work behind the chart on Home.
- [Agent Office security](agent-office-security.md) -- authorization, verification and the limits of a tool list.
- [Backstage TechDocs](https://backstage.io/docs/features/techdocs/) and
  [Diataxis](https://diataxis.fr/) -- keep guides near code and separate
  task instructions from reference. Neither is a runtime dependency.
- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) --
  interactive resources in supporting hosts, with a text fallback here.

- `research/insights/brain-search-system.md` -- the index and query tool
  behind search by meaning.
- `research/insights/hindsight-system.md` -- memory ownership and restore checks.
- `logbook/protocol.md` -- the logs the Logbook desk shows.
- `governance/system-blueprint.md` -- the org and repositories the
  volumes mirror.
