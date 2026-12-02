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
  - logbook/protocol.md
  - governance/system-blueprint.md
---

# Suggi's Workstation Hub -- Blueprint

Suggi's Workstation Hub is a small read-only web application on the fleet
VPS that gives Suggi one window onto the fleet's knowledge: the working
copies of agentic-brain, agentic-forge and investing-hub, the fleet
database `suggi-vps.db`, the images and videos the agents make for him,
and the consoles of the agents' memory. It lives in `/opt/workstation-hub`,
runs as one Python program under systemd and is reached only from Suggi's
own devices over the tailnet; it has no login and changes nothing the
agents keep (it records only its own tool runs). Morpheus builds and
keeps it; agents do not read through it, they use the repositories, the
database and their search skills directly.

## Parts

| Part | Where | What it does |
|:--|:--|:--|
| Program | `/opt/workstation-hub/hub.py` | The whole server: reading the clones, building pages, routing, search. Python standard `http.server` (threaded) with markdown-it-py, PyYAML and Pygments from the watcher's virtual environment `/opt/repo-tools/venv`. |
| Configuration | `/opt/workstation-hub/config.json` | Title shown ("Suggi's Workstation Hub"), the loopback address it listens on, the volumes (one entry per clone: key, name, link prefix, path, GitHub URL, search tool, layout), the database path, the Studio folder and the memory console links. |
| Layouts | `/opt/workstation-hub/layouts/<volume>.json`, or a tracked `workstation-hub.json` at a clone's root (that one wins) | The book-like Contents of each volume: tagline, parts in reading order (title, folder, grouping by folder or month, sort, pinned files) and the folders shown last as "Repository files". |
| Look and behaviour | `static/hub.css`, `static/hub.js`, `static/theme.js`, the logo `static/icon.svg`, self-hosted fonts in `static/fonts/` (`FONTS.md` lists sources and hashes) | Muted two-theme design; the search palette, filters, live times, clock, reading position and the Studio's look for new work. Every page also works without the script. |
| Quota reader | `/opt/workstation-hub/quota.py` | Every 30 minutes reads what is left of Suggi's two AI subscriptions and writes one small file beside the database for the Database desk: the Claude plan from the window state Anthropic returns with one tiny answer through the official Claude Code client, and the Google Antigravity plan from its command-line tool's own quota command, which uses no model. Each part fails alone with its reason. |
| Tests | `tests/test_hub.py` | Builds throwaway git repositories, a small database and a Studio folder, starts the server and checks what it may serve and what it must refuse. |
| Service | `workstation-hub.service` | Runs as user `hermes`, file system read-only for it except the database folder (the tool console's run record and the connector's call log), home read-only, memory capped at 1 GB. Tailscale Serve exposes the loopback port to the tailnet only. |
| History | local git in `/opt/workstation-hub` | Every change is a commit there; nothing of the Hub is in a public repository. |

## The Screen

The top bar is the same on every page: the name (a link to the desk),
three groups of tabs set apart by thin lines (the desks on the
repositories: Logbook, Library, Reflections; one tab per volume: Brain,
Forge, Investing, each marked with its muted colour; the services:
Studio, Memory, Database), a search field (Ctrl K opens a palette), the time of the newest
change the server holds, a light/dark switch and a clock. A status line
at the bottom names what the page shows and where the data comes from.

| Page | Path | Shows |
|:--|:--|:--|
| Desk | `/` | Three gauges, a 26-week day calendar of logbook activity, the newest entries and reflections, and the volumes. |
| Studio | `/studio` | Images and videos made with the `workstation-studio` skill, newest first, in collections Suggi named (for example the agents, Suggi, science wallpapers), each a section with its own switch, plus All / Images / Videos; each card shows the work, its title and prompt, model, maker, cost estimate and size. The page asks every 20 seconds whether something new is finished and then offers to show it. |
| Logbook | `/logbook` | Every log of the three repositories as one feed, newest first, grouped by day; filters by log and by month (with counts), text search, removable filter chips, long entries folded. |
| Library | `/library` | Library topics by domain and review state. |
| Reflections | `/reflections` | The agents' reflections as a journal. |
| Memory | `/memory` | One card per Hindsight server (the VPS agents and the shared bank; the PC and laptop agents) with a link to that server's official console. |
| Database | `/database` | What is left of Suggi's AI subscriptions (per window: the share left, a meter and when it refreshes), then `suggi-vps.db` as a system: one status light per part (file, catalog, connector, snapshots, calls in the last day), the MCP connector's tools with read-only or writes badges and the agents wired to it, every call the agents made (filter by status and agent, the full query one click away), the writes to the agents' own tables, the workspaces, the sources and the tables with verified example queries. |
| Data | `/database/data` | Every table of the database and of each agent's own file, row by row: 50 rows a page, a word search (the table's full-text index where it has one), one filter (column, rule, value), sorting, and a page per row with every value in full; the same query shown as SQL and one click from the SQL tool. |
| Tools, Runs | `/database/tools`, `/database/runs` | The connector's read-only tools as forms built from their own input schemas, run as an agent Suggi picks; each run's input, answer, time and cost, and a history by tool. |
| Workspace | `/database/ws/<agent>` | One agent's workspace as the database holds it: core files (SOUL.md, AGENTS.md, IDENTITY.md, ...) as cards, then memory, identity, knowledge and frameworks; filter by kind, text search; each file as a reading page. |
| Volume | `/<volume>/` | The Contents: parts with roman numerals, groups and counts, like a book. |
| Part, group | `/<volume>/part/...` | The files of one part or group with excerpts. |
| Document | `/<volume>/doc/<path>` | A Markdown file rendered, a log rendered as entries, or a code file highlighted; Contents on the left, a rail on the right with Details, On this page, Related and Linked from. |
| Search | `/search` | Words through `git grep` in one or all volumes, or by meaning through the volume's own index tool. |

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
refreshes by hand; its actions are real and permanent. The Hub keeps no
memory key and links out to the console instead of embedding it. The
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
own workspace) returns paths and passages, `read` loads one file in pages,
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
- The quota box is at most about 30 minutes old, and Anthropic returns
  only the plan windows it chooses with each answer, so a window can
  show no figure.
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
  consoles the Memory desk links.
- `logbook/protocol.md` -- the logs the Logbook desk shows.
- `governance/system-blueprint.md` -- the org and repositories the
  volumes mirror.
