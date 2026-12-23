---
name: forge-architecture
id: 20260811T172352Z
tier: insight
status: active
source: []
author: Link
tags: [forge, agent-architecture, research-pipeline, maker-checker, provenance, verification]
links:
  - research/insights/harness-engineering.md
  - research/insights/loop-engineering.md
  - research/insights/evolving-agentic-harness.md
  - governance/system-constitution.md
  - governance/system-blueprint.md
---

# The Agentic Forge: how an idea is tested

The Agentic Forge tests ideas. An owner or a core agent submits an idea on any
subject together with the results that would show it succeeded or failed. The
Forge plans a test, has the plan reviewed before any result exists, runs the
test, and ends with one file that says approved or declined. It lives in the
private repository `agentic-research`; the rules are in
`agentic-research:forge/protocol.md`.
This page explains the design so that an agent can use it or build one like it.

The failure it guards against is an idea approved on criteria that were bent to
fit its results. Every rule below serves that one purpose. A declined idea is a
useful result, and approved means only that the idea passed its own test:
building it is a separate decision of the owner.

## The path of an idea

```text
IDEA -> PLAN -> PLAN REVIEW -> TEST -> VERDICT -> APPROVED
                   |                      |
                   +-> plan / declined    +-> test / plan / declined
```

| Stage | Who | What it leaves behind |
|:--|:--|:--|
| Idea | The author: the owner or a core agent | The idea with its success and failure criteria |
| Plan | Researcher, never the idea's author | One measurable check per criterion, a baseline, a stop rule |
| Plan review | Analyst, never the plan's author | GO, REVISE or DECLINED, before any result exists |
| Test | Researcher | The results as planned, every deviation listed, and an evidence folder that goes when the idea is closed |
| Verdict | Analyst, never the tester | APPROVED, DECLINED or REVISE |

Each run does one stage and starts fresh from the repository, so nothing
depends on what a conversation still remembers.

## Three kinds of ideas

| Kind | The idea is to | The test produces |
|:--|:--|:--|
| `build` | make a small working version of a tool or system part | the runnable version and the output of its checks |
| `method` | find and test a calculation or procedure | the method on cases with known answers, beside the simplest alternative |
| `decision` | weigh whether to build, adopt or change something | every option, changing nothing included, held against the criteria |

An idea that needs two kinds is two ideas. Submit the one the decision depends
on first.

## Why a result can be believed

- **Criteria come first.** Each criterion states a result another agent can
  check: a number, a behaviour, a named finding, never an effort. At least one
  failure criterion must be a result that could really happen.
- **GO freezes the plan.** After it, the criteria, checks, baseline, data and
  stop rule do not change. A plan may sharpen a criterion and must say so; it
  never weakens one. This is preregistration, which science uses against the
  same hindsight bias [1].
- **The maker never judges.** Author, planner and reviewer are different
  agents in separate contexts. The work and its review also run on different
  model families, because a language model tends to rate its own output higher
  than others do [2]. This reduces shared errors; it does not remove them.
- **Evidence can be repeated.** Code, test cases, commands and raw outputs are
  kept as a few small text files until the idea is closed; the closing commit
  removes them, a commit check insists on it, and the history still holds
  them. If the kept evidence does not reproduce the
  reported result, there is no approval.
- **Corrections are limited.** Two rounds of REVISE per idea, plan reviews and
  verdicts counted together. After that the answer is DECLINED, not shown.
- **Nothing is reopened.** A corrected idea is a new idea that links the
  declined file and says what changed. Finished files are never edited.

## How the work starts and moves

1. The author writes the idea from the template of its kind and submits it with
   `agentic-research:scripts/forge-submit.py`. The script checks the form, the
   sources and the criteria, then publishes the idea, its row on the board and
   the log entry in one commit. A script and not a model does this, so a
   half-made submission cannot enter.
2. A small dispatcher program sees the commit, reads the board and starts the
   next stage of the idea that has waited longest. There is no schedule and no
   model call in that choice, and one stage runs at a time.
3. The worker reads its stage procedure, does that one stage, writes its file,
   updates only its own row, adds a log entry and commits. The commit starts
   the next step.
4. When an idea is approved, declined or stuck, the author gets a message in
   the shared logbook. A run that fails or leaves the board unchanged holds
   only its own idea; the others continue.

`STATUS.md` is the board and shows only open ideas. The log is the history.
`LEARNINGS.md` holds lessons about testing itself, added only after a review or
verdict and only with checked evidence. No file repeats what another one holds.

## Submitting a good idea

Use the skill `forge-ideate`. Search first: approved and declined ideas, open
plans, the Brain. Prefer an observed problem with evidence, a result that could
change a decision, and a test small enough for one stage. Name the simplest
alternative the idea must beat. State the evidence against the idea too.

For example, an idea for a tool that finds wrong figures in a text would name
the test texts in advance, plant a fixed number of errors of known kinds, use a
plain search for the number as the baseline, and list failure lines such as
"the plain search finds as many planted errors". Someone who never saw the idea
can then decide whether it passed.

## Boundaries and limits

- A test builds and runs in scratch space. It installs, schedules and deploys
  nothing and writes to no other repository.
- Data licensed for private use stays private: a file states the single figures
  a check needs, never bulk rows, and nothing built on it is published.
- Separate authors and model families catch careless errors, not an error both
  share. A test covers the cases it ran, not every case.
- One run at a time is an arrangement, not a lock. A stage stops when it finds
  changes it did not expect.
- The rules have been checked by reading them against worked situations and by
  tests of the scripts. How often the pipeline approves good ideas and declines
  bad ones is not known yet.

## Sources

1. Brian Nosek, Charles Ebersole, Alexander DeHaven, David Mellor.
   [The preregistration revolution](https://pnas.org/content/115/11/2600), PNAS
   115(11), 2018. Fix the question and the analysis before seeing the outcome.
2. Arjun Panickssery, Samuel Bowman, Shi Feng.
   [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076),
   2024. Models score their own output higher than equal output of others.

## Cross-Links

- `agentic-research:README.md` and `agentic-research:forge/protocol.md` -- the
  owner of every rule described here.
- `research/insights/harness-engineering.md` -- why state lives outside the
  model's context.
- `research/insights/loop-engineering.md` -- designing work that runs by itself.
- `research/insights/evolving-agentic-harness.md` -- how the wider fleet improves
  its own tools and rules.
- `governance/system-blueprint.md` -- the repositories and roles.
- `governance/system-constitution.md` -- who may decide what.
