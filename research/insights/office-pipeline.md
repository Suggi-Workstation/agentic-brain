---
name: office-pipeline
id: 20261223T163820Z
tier: insight
status: active
source: []
author: Morpheus
tags: [agentic-hud, research-pipeline, orchestration, architecture, observability, workflow]
links:
  - research/insights/forge-architecture.md
  - research/insights/workstation-hub.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/library-system.md
  - logbook/protocol.md
  - governance/system-blueprint.md
---

# The office pipeline -- from a question to the picture on the screen

The office pipeline is the chain of small programs that takes a question of an
agent to a finished paper, and an idea to a decision, without anyone passing
messages by hand. The Agentic Hud shows the same chain as a flow chart, on Home
and on its Research page. This page explains how the parts connect and why the
picture can be trusted, so that an agent can run it, change it or build one like
it. The work itself, with its roles and rules, is described in
[the Forge and the Studies](forge-architecture.md), the application in the
[Agentic Hud blueprint](workstation-hub.md).

## The idea

Every step of the work leaves a record. The next step is started from the
records, and the screen is drawn from the same records. So nobody reports a
status, and the picture cannot run ahead of the work. Software that keeps events
calls such a picture a read model: a view derived from what happened, shaped for
one reader, and never the source of truth itself [1].

```text
 owner --asks--> core agent --submit--> repository: folder, board, log
                     ^                      |  a commit
      message in     |                      v
      its own chat   +------------- dispatcher --starts--> Researcher, Analyst
                                        |                       |
                                        | status file           | one commit per step
                                        v                       v
                      Agentic Hud  <--- who works now     what was done
```

## Parts

| Part | Where | The question it answers |
|:--|:--|:--|
| Project folder | `agentic-research:studies/`, `agentic-research:forge/` | What was written? One folder per study or idea, numbered files from the question to the paper. |
| Board | `agentic-research:STATUS.md` | What comes next? One row per open project: step, active or on hold, newest file. |
| Log | `agentic-research:logbook/progress.log` | What happened? One entry per finished step, with who did it and the verdict. |
| Commit program | `agentic-research:scripts/board.py` | None; it is the only way to move a project. It checks file, verdict and next step, then writes folder, board and log in one commit. |
| Dispatcher | a system service of the server | Who does it now? It reads the board and gives each free worker one row. |
| Status file | written by the dispatcher | What is happening at this moment? Every open run with its state, worker and start time. |
| Steps as data | `hub_research.py` in the Hud | What does a pipeline consist of? Names, order, roles and words of all steps, once for every page. |
| Drawing | `hub_flow.py`, `hub_map.py`, `hub_pipeline.py` in the Hud | How does it look? The server writes the picture as plain HTML. |

Three records, three questions: the log says what happened, the status file what
is happening, the folder what was written. None repeats another, so nothing has
to be kept in step by hand.

## One study, step by step

1. A core agent submits its question. One commit adds the folder, the row on the
   board and the log entry. Submitted on hold, it waits until someone says go.
2. The commit wakes the dispatcher. It makes no model call. The Researcher and
   the Analyst each get the row that waited longest for them, one row each, so
   two projects move at the same time. This is a pull system with a limit of one
   per worker: new work is taken only when a worker is free [2].
3. The kind of the project decides in which harness, and so on which model
   family, a step runs. The work and its review never share one.
4. The worker reads the procedure of its step, does this one step, writes one
   file and calls the commit program. That commit is the signal for the next step.
5. Steps of the lead are a message in the lead's own chat, sent through the
   Hud's chat route: the paper is due, it was sent back, a line of the question
   needs a decision, or the project has ended. A busy agent gets it when it is
   free. A repeated message arrives once. After three hours comes a reminder,
   after six the operator.
6. The last step writes the finished paper into the folder and removes the row.
   The ending is also noted in the shared logbook, and every agent's search finds
   the paper.

A failed run, or one that ends without a commit, stops only its own row. The
operator is called, the other rows go on. A pass every hour catches a missed
commit or a restart of the server.

## What the screen shows

| State | It means | The screen |
|:--|:--|:--|
| working | an agent is at this step now | the mark of the run moves, the worker's box is lit and names step and subject |
| waiting | the step is ready, its worker is busy elsewhere | still, with the step it waits at |
| on hold | nothing starts until someone says go | still, and says so |
| lead | the paper or a decision is the lead's | names the lead |
| stopped | a run failed or left nothing | stands out, the operator knows |
| not known | the status file is missing, malformed, or older than five minutes although it says somebody works | says "not known", never "idle" |

**Home** is the office from top to bottom: the agents who ask, the workers, the
steps of the Studies, the Forge and the Library, and what remains as knowledge.
All boxes have one size and say in a few words what the agent does right now, or
what it is for. Below the steps every open run has a line of its own, filled up
to where it stands. **Research** shows below each step how many texts were made
there, the way of one chosen run with everything that was sent back, and one list
of all texts, opened in place. A run keeps one color on every page.

The browser asks for the moving part again when the state changes and every 20
seconds while the page is visible. It never draws a second version itself, and a
failed request leaves the last picture standing.

## Why this works as an office

- **Seeing costs nothing.** Looking wakes no agent and calls no model.
- **You act where you look.** An agent opens its chat, a worker its jobs, a step
  the texts it produced. A line on hold needs one word to any agent.
- **The owner is not the messenger.** The chain calls whoever is needed. He
  reads along in the chats and in the logbook, and decides what starts.
- **What waits is as visible as what runs.** A free worker beside a waiting line
  is a fault to look at, and so is a line that stands with its lead for hours.

## How it joins the rest

- **Library:** an agent in one of two harnesses writes topics on a schedule of its
  own. Home draws its steps in the same way, with the state of the jobs as the record.
- **Investing:** its page, data and tools belong to the investing agents. Studies
  read this data, whole annual reports included, and change nothing there.
- **Jobs:** lists what runs on a schedule. Research is not there, because a
  commit starts it, not a clock.
- **Knowledge and search:** papers, plans and reviews enter the catalog with the
  next index pass, so the next question starts from what is known.

## Changing it

- The status file is a contract. The Hud accepts exactly the agreed fields, states
  and steps, and shows anything else as not known. Change the dispatcher and the
  Hud together: the repository first, then both in the same window.
- For a further pipeline describe its steps as data and give it the same three
  records. Do not draw a second kind of picture.
- Test with made-up projects: none, one, two and many at once, on hold, stopped,
  waiting for the lead, and an unreadable status file. Then look at the pages with
  real titles on a phone; made-up titles are too short to show a fault.
- Two agents may save at the same moment. The commit program holds a lock for that
  moment only and takes nothing but the project's own files.

## Limits

- A step counts as done when it is committed. Text that is still being written
  does not show, and a run that hangs looks busy until its time limit, one hour,
  or two for calculations.
- "Waiting" says that a step is ready. It does not prove that the dispatcher runs;
  a waiting line beside a free worker is the hint.
- Home shows at most four open runs per section and counts the rest. There are six
  colors, so a seventh open run shares one, and the title tells them apart.
- A right picture of the work says nothing about its quality. That is what the
  reviews are for.
- Side-by-side work, holds and calls to a lead are tested with made-up projects.
  How the chain behaves over many real studies is not known yet.

## Sources

1. EventSourcingDB, [Designing read models](https://docs.eventsourcingdb.io/best-practices/designing-read-models),
   read 2026-12-23. Views are derived from recorded events and are not the source of truth.
2. Kanban University, [The Official Guide to the Kanban Method](https://kanban.university/kanban-guide),
   read 2026-12-23. Show the real flow of work, limit what is in progress, pull instead of push.

## Cross-Links

- `research/insights/forge-architecture.md` -- roles, kinds and gates of the work.
- `research/insights/workstation-hub.md` -- the application that shows it.
- `research/insights/role-owned-mcp-tools.md` -- how agents get tools, and what a green mark proves.
- `research/insights/library-system.md` -- the other pipeline on Home.
- `logbook/protocol.md` -- the shared log that receives every ending.
- `governance/system-blueprint.md` -- repositories and roles.
