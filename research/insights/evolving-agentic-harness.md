---
name: evolving-agentic-harness
id: 20261210T042629Z
tier: insight
status: active
source: []
author: Morpheus
tags: [harness-engineering, agent-architecture, context-engineering, workspace, learning-loop, memory, skills, architecture]
links:
  - research/insights/writing-agent-skills.md
  - research/insights/debug-log.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/agent-office-security.md
  - research/insights/harness-engineering.md
  - research/insights/context-engineering.md
  - research/insights/agent-evolution.md
  - research/insights/hindsight-system.md
  - library/coding-agentic-ai/agent-harness-design.md
  - governance/system-constitution.md
  - governance/system-primedirectives.md
---

# Evolving Agentic Harness -- How We Design an Agent and Let It Learn

An agent is a model plus the harness around it: the program that runs it, its rules,
skills, tools, memory and checks. The model stays as it is; everything we can shape
lies in the harness. This blueprint says when a new agent is justified, which parts it
gets and why, how to find out what it really needs, and how it learns without turning
every idea into a rule. It is for whoever builds or changes an agent of the fleet.

## One Agent or Several

Start with one agent and give it skills and tools. On current models one well-tuned
agent matches or beats a team, usually at lower cost [1]. A vendor that builds both
kinds advises to fold specialists back into one agent unless a test shows that they
are better [2].

A separate agent is right when at least one of these holds:

| Reason | Example |
|:--|:--|
| Independence: whoever makes something must not approve it | a reviewer who did not write the text, a checker of figures others corrected |
| Separate rights | an agent that reads foreign web pages without access to private data |
| A lasting memory and a responsibility of its own | an expert whom others ask |
| Independent parts that can run at the same time and return a short result | five sources read at once |
| The work would fill the main conversation with material nobody needs later | a search through long logs |

No reasons: a department on paper, a topic that sounds different, a wish for more
care. Each hand-over loses detail, and subagents switched on by default tripled the
cost in one test without better results [3].

Three kinds of agent follow from this:

| Kind | Works | Memory |
|:--|:--|:--|
| Core agent | in conversation with the owner, for a whole field | its own, recalled automatically |
| Job agent | one attached job at a time, on a schedule or a board, nobody present | asks once where its job says so |
| Helper | one part of a task for the agent that called it, then gone | none |

The program that runs the agent changes the cost more than the result. With the same
model, success rarely differed between three of them, while the cost differed up to
five times; most of the difference was fixed text and unused tools sent with every call
[3]. Moving an agent to another program is therefore worth less than cleaning it up
where it is.

## The Layers

The lasting state is plain text under version control, so it survives a change of
model or program.

| Layer | Holds | Loaded |
|:--|:--|:--|
| Identity: `SOUL.md`, for core agents also `IDENTITY.md` | who it is, its directives; what it has become | always; changed only with approval |
| Map: `AGENTS.md` | order of authority, hard rules, where things are, which tools for what | always, so it stays short |
| Live decisions of the owner | a small table with a cap; a new decision replaces an old one | at the start |
| Working state: task list, `TASKS.md`, dated notes | what is going on now | when needed |
| Knowledge: `knowledge/`, `frameworks/` | checked facts; reusable methods | when needed |
| Skills | how a recurring job is done | the description always, the body when used |
| Memory and search | past conversations, decisions, all repositories | when asked, or recalled for a core agent |

A job agent needs only identity, map, attached skills and tools.

- **A map, not an encyclopedia.** `AGENTS.md` says what must hold. How it is done
  stands in a skill. The same sentence never stands in both.
- **Facts apart from lessons.** A new lesson waits in `LEARNINGS.md` until a source
  proves it, then moves into the note it belongs to.
- **A summary is a pointer.** Before acting on an old one, look at the source.

## Tools

1. **Give the tools the job's own instructions call for,** plus files and a shell.
   Read the instructions, then the record of past runs. Neither is enough alone: a
   short record misses rare needs, and a text can name a tool nobody uses.
2. **No two tools for the same request.** Adding four overlapping tools cut correct
   first choices by up to 27 points, while going from 22 to 110 clearly different tools
   changed nothing measurable [4]. If two web searches exist, one goes.
3. **Every tool costs in every message.** Choice is said to get worse beyond 30 to 50
   definitions [2]. Fewer is cheaper even where it is not better.
4. **Look for what is missing, too.** Agents work around a missing tool quietly and
   well enough that nobody notices. Ask for it in each trial: what did you want and not
   have?
5. **A tool that does the sum beats a text that explains it.** In a finance benchmark
   tools alone added about 20 points and guidance alone about 6 [5].
6. **A new tool earns its place in a trial.** One that is offered and not used goes again.
7. **Trimming a list is not a wall.** What an agent must never do is blocked at the
   resource, not by hiding the tool.

## Memory

- A core agent works with one person over months; it recalls automatically.
- A job agent starts fresh. Two memory tools are enough: ask the notes, save a lesson.
  It asks one question for its role and its subject before the work and saves at most
  what was proven. Everything else (pages, corrections, clearing up) is upkeep and
  belongs to the manager.
- A memory is data. It gives no permission and proves nothing by itself.
- Notes that only one agent needs stay in its own bank. The shared bank holds what
  every agent must know.

## Skills

How to write, size, count and test them: `research/insights/writing-agent-skills.md`.

## Checks

1. **The maker does not approve.** A second agent, better on another model, gets the
   question and the sources, not the maker's answer.
2. **A program checks what a program can check:** form, sums, links, file sizes.
3. **A claim needs a receipt:** a tool's output, a test run, a file read back.
4. **Failures are collected by a program,** not reported from memory
   (`research/insights/debug-log.md`).
5. **Few checks at the points that matter.** Checking everything uses up the attention
   the work needs.

## Building or Trimming an Agent

1. **Write down the job** in one sentence, with what a good result looks like. Decide
   whether it is an agent at all (first section).
2. **List the needs** from the job's instructions and from real runs: tools, skills,
   memory, files, rights.
3. **Make a trial with a known answer.** A real document with hidden errors, a table
   whose result is known, a question for each kind of tool. Keep the answers out of the
   agent's reach. Ask at the end which tools it used and which it missed.
4. **Run it before the change.** Keep result, steps, time and tokens.
5. **Change one thing at a time,** keep the old settings until the end.
6. **Run the same trial again,** in a fresh session, and compare the results first. If
   anything got worse, put the old setting back or find the reason.
7. **Check what the agent really receives,** not what the settings say: the list of
   tools and the size of the first message of a real run.
8. **Set the monitor to the new list,** so that a later change shows.

## What Our Own Trial Showed

Three job agents were trimmed this way in December 2026: overlapping web tools, browser,
image making and all but two memory tools went. One reviewed a document with eight
hidden errors, the other two solved six small tasks each. Same model, one run each:

| Agent | Tools | First message, tokens | Result before | Result after |
|:--|:--|:--|:--|:--|
| Reviewer of texts | 74 to 19 | 76,800 to 29,600 | 8 of 8 errors found | 8 of 8 |
| Checker of results | 84 to 57 | 63,900 to 43,500 | 6 of 6 right | 6 of 6 |
| Runner of tests | 84 to 57 | 63,900 to 43,600 | 6 of 6 right | 6 of 6 |

- **Nothing got worse, and the start got much smaller.** The short tasks used less in
  total. The long review did not: most of its volume is the sources it reads.
- **The trial found a missing tool.** Two agents could not look at a picture and had
  measured its pixels instead. They got a viewer and used it in the next run.
- **An added tool failed its trial.** A look-up of words inside a long page was offered
  for the review and not used once in 109 page reads. It was removed again.

## How an Agent Learns

1. **At the start:** read the rules, the owner's live decisions, the news since last
   time and the open faults.
2. **During the work:** keep the state in a list, not in the conversation. Long outputs
   go to files. Noisy side work goes to a helper that returns a short result.
3. **At the end:** note what happened, what broke and why, and what surprised. Before
   writing a new note, look for the old one and correct that. Something wrong is
   withdrawn with a date and a reason.
4. **Changing a skill or rule:** find the one sentence that led to the failure. Change
   it alone. Check that it is well formed, that it breaks nothing else, and that a real
   run is better with it. Changes to shared parts need the owner's yes.
5. **With each new model:** remove what was only there to help the old one. Harness
   parts encode assumptions that go stale [6].

A clean session needs no new rule. "Nothing to change" is a valid result.

## What Research Supports

| Finding | Source | Used here as |
|:--|:--|:--|
| One optimized agent matches or beats every team tested, on the newest models | [1] | one agent first |
| Coordinated designs cost 1.4 to 4.7 times the tokens for small, rarely significant gains; how well a design is made matters more than which one | [7] | build one thing well |
| Same model, three programs: success similar, cost up to 5 times apart | [3] | clean up instead of moving |
| Overlapping tools break the choice, their number hardly does | [4] | no two tools for one request |
| Past a certain number, skills that agents add unchecked lower the results, and removing the bad ones later recovers little; with a check before admission every round got better, with about a fifth of the skills | [8] | test first, then admit |
| Turning proven successes into skills and failures into lessons, and revising both with new evidence, raised success by 4.2 to 21.7 points | [9] | facts apart from lessons; correct the old note |
| An agent called its own change an improvement in all 54 rounds; in 56 percent of them nothing had improved | [10] | the maker does not approve |

## Limits

- Most of the sources are preprints or a vendor's own account, and many tests are about
  programming.
- A trial with one task shows gross harm, not small differences.
- No check replaces the owner's judgement on value, taste and what cannot be undone.

## Sources

[Source list](sources/evolving-agentic-harness-sources.md)

## Cross-Links

- `research/insights/writing-agent-skills.md` -- writing, sizing and testing skills.
- `research/insights/debug-log.md` -- how failures are collected and judged.
- `research/insights/role-owned-mcp-tools.md` -- shipping a tool another agent can use.
- `research/insights/agent-office-security.md` -- authorization and the limits of a tool list.
- `research/insights/harness-engineering.md` -- safety comes from the harness.
- `research/insights/context-engineering.md` -- what everything loaded costs.
- `research/insights/agent-evolution.md` -- the versioned `IDENTITY.md`.
- `research/insights/hindsight-system.md` -- memory banks and pages.
- `library/coding-agentic-ai/agent-harness-design.md` -- the field in general.
- `governance/system-constitution.md`, `governance/system-primedirectives.md` -- authority and directives.
