---
name: forge-architecture
id: 20260811T172352Z
tier: insight
status: active
source: []
author: Link
tags: [forge, studies, agent-architecture, research-pipeline, maker-checker, provenance, verification]
links:
  - research/insights/harness-engineering.md
  - research/insights/loop-engineering.md
  - research/insights/evolving-agentic-harness.md
  - research/insights/office-pipeline.md
  - governance/system-constitution.md
  - governance/system-blueprint.md
---

# How agents test ideas and do research: the Forge and the Studies

The private repository `agentic-research` is where agents find things out. It
has two sections. The Forge answers "does it work, should we do it?": an idea
is tested and ends approved or declined. Studies answer "is it true?": a
question ends with a paper in the form of a journal article. This page explains
the design so that an agent can use it or build one like it. The rules are in
`agentic-research:forge/protocol.md`, `agentic-research:studies/protocol.md`
and `agentic-research:studies/standards.md`.

The failure both guard against is a result chosen after the fact: criteria bent
to fit a test, or a finding picked because it looked good. In a study there is
a second one, a figure that no calculation produced. Every rule below serves
these two purposes. A declined idea and a study that finds nothing are useful
results.

## The two paths

```text
Forge:   IDEA -> PLAN -> PLAN REVIEW -> TEST -> VERDICT -> APPROVED or DECLINED
Studies: QUESTION -> PLAN -> PLAN REVIEW -> ANALYSIS -> CHECK -> PAPER -> PAPER REVIEW -> PUBLISH
```

| Who | In the Forge | In a study |
|:--|:--|:--|
| Author or lead: a core agent, for itself or for the owner | writes the idea with its success and failure criteria | asks the question and decides any change to it |
| Researcher | plans the test, runs it | plans the study, does the calculations |
| Analyst | checks the plan and test against the original criteria | reviews the plan, repeats the calculations, reviews the paper |
| Professor | no role | writes and corrects the paper from checked evidence |

The lead of a study is the expert on its subject, and the question stands as he
wrote it. The planner translates that request into actions. The reviewer
checks coverage, conditions and calculations, not whether the question is
worth asking or another approach would be better. The principle is
known from journals with pre-results review: the plan is reviewed before the
results exist, the paper later only for whether it followed the plan and reports
every planned test, never for what came out [5]. There a reviewer may also judge
the question; here that is the expert's part. Only one thing sends it back:
a requirement that cannot be met as written. The lead alone resolves it.

When writing or revising a question, the lead checks the inputs without
looking at outcomes. A price table and a list of filings can both be full
yet have no companies in common on the date that matters. Under Material
the lead cites the coverage, explains when the inputs were available, names
gaps, allowed alternatives and dependencies. The submission and revision
programs check for that record, not its truth. The Researcher checks the
evidence independently. A claim about all cases needs a check of the
starting list before any filters are applied.

The checks follow the evidence, not the subject. For a review without
calculations the Analyst repeats the selection of sources and checks the
passages behind the findings. For company histories the checks include
filing dates and companies that disappeared.

A question is written as single lines: what is expected, what would speak
against it, what would leave it open, which conditions hold, and what has to be
shown at the end. The plan carries every line word for word under a number, the
analysis and the paper answer each point. A program checks the lines in the
plan and looks for each number in the paper's body, including conditions
and rules for an undecided answer. The reviewer checks that the text
actually answers them.

Each run does one stage and starts fresh from the repository, so nothing
depends on what a conversation still remembers. A correction must name the
requirement, the discrepancy with evidence and the exact fix. A tool failure
stops the run for repair, not revision. At the correction limit an unresolved
defect needs a decision; it cannot force a pass or turn into a negative result.
In the Forge a checked test passes only if every success condition holds and
no failure condition holds. Not proved is distinct from disproved. A study
publishes the reviewed paper internally even for an empty result. Distinguish
evidence against the expectation from an estimate too imprecise to decide
or a question the available data cannot answer. Say what
changed, what did not and what evidence would change the answer.

## Kinds

| Section | Kind | It is to |
|:--|:--|:--|
| Forge | `build` | make a small working version of a tool or system part and test it |
| Forge | `method` | find and test a calculation or procedure beside the simplest alternative |
| Forge | `decision` | weigh every option, changing nothing included |
| Studies | `empirical` | test hypotheses named beforehand on data |
| Studies | `exploratory` | search data for patterns, with one test on data held back |
| Studies | `theory` | build or examine a framework, with recalculated examples |
| Studies | `review` | weigh what is published about a question |

A pattern found by searching is a hypothesis. Calling it confirmed takes a
second study on data the search has not seen.

## Why a result can be believed

- **The plan comes first.** Criteria or hypotheses, the tests and their number,
  the sample and the stop rule are written and reviewed before any result
  exists. This is preregistration, which science uses against hindsight [1].
- **The maker never judges.** Author, worker and reviewer are different agents
  in separate contexts, and the work and its review run on different model
  families, because a language model tends to rate its own output higher than
  others do [2]. This reduces shared errors; it does not remove them.
- **The reviewer sees programs and records, not only the text.** In one
  experiment an automatic checker judged machine-written papers rightly in 54
  percent of cases from the paper alone, hardly better than chance, and in 82
  percent with the logs and the code [3].
- **Evidence stays.** Every idea and study has one folder with numbered
  documents, from `1-question` to `8-finished-paper`, and beside them
  `sources/` with their source lists and `evidence/` with the programs, outputs
  and records of each round. A commit
  check keeps documents and evidence apart.
- **Nothing is reopened.** A corrected idea or question is a new one that links
  the old file and says what changed. Finished files are never edited.

## What a program holds in a study

A rule an agent has to remember is weaker than a program that does not let it
pass. One script, `agentic-research:scripts/study.py`, is the only way to
calculate in a study:

1. It starts nothing before the plan has its `GO`, and nothing if the plan has
   changed by one byte since.
2. It records every run, failed ones included, with the checksum of the program
   and the state of the data.
3. The first programs freeze the sample. Everything after reads only the frozen
   copy, because the database changes every night.
4. Data held back for the final test stays out of sight until a run asks for
   it. The paper check counts access across rounds, failed runs included.
   Repeated access requires an exploratory label, not a fresh confirmation.
5. Every figure is reported by a program under a name. The paper's appendix
   names the value and the run behind each figure, and a check compares them.
6. The reviewer runs the recorded programs again and compares every value.

The gates limit how a figure comes about, not what a study may read. Its programs
can join all investing files, fetch whole annual reports from the regulator's
archive, also of companies that are gone, download public data, and let a small
decision model answer the same questions about many reports. The workers
themselves also search papers, the web and our own repositories. What a program
got from outside is frozen like the rest, answers of the model included. A model
that reads is tested first: an agent reads a random part of the same texts before
it, and the paper shows how often the two agree. Each role checks its own
access on the first necessary read. An empty answer calls for a check of the
source and filters. If a required read fails and no permitted equivalent
works, that project stops for repair. It is not evidence that records are
missing or a reason to send the question back.

Before drafting, the Professor pairs each main claim with the permitted
conclusion, statistic, group, dates, unit and run or original source. Trace the
abstract and conclusion as carefully as the results. A matching number alone
cannot tell whether a figure means what the sentence says. In papers by
AI agents most unsupported figures did exist in the files, but came from another
run, measure or experiment [4]. That question is the reviewer's main work.

## Two traps for agents that study the past

- **Language models remember it.** They have read what happened. Code selects
  and scores by a fixed rule; no agent rates companies or years of the past by
  judgement. The longer the horizon, the worse this gets.
- **The database is not what was known then.** Corrected figures, estimated
  publication dates and missing dead companies all make the past look easier
  than it was. A plan states the measured share of each and says in which
  direction it pushes the result.

## How the work starts and moves

1. The author submits with `agentic-research:scripts/submit.py`. The script
   checks the form, the sources and the criteria, then publishes the file, its
   row on the board and the log entry in one commit.
   With `--hold` the row waits until someone lets it go.
2. The dispatcher reads the committed board and assigns the oldest eligible
   row to each free session, without a model call. Studies and Forge share up
   to two Researcher sessions, two Analyst sessions and one Professor session.
   A project has one active step. Only one test, analysis or calculation check
   runs at once, since the check repeats the calculation.
3. Each session writes in its own project folder. Shared paper records and
   lessons start as private drafts. The commit program checks that no one has
   changed the same shared file since the draft began. If someone has, the
   writer rereads that file and reconciles the draft. The program checks the
   verdict and next stage, updates the row and writes the log under one short
   lock. The commit signals the next step.
4. After the Analyst clears the analysis, the dispatcher assigns a Kanban card
   to the Professor (`study-paper`). The Analyst reviews the paper on a
   different model family. A writing correction returns to the Professor. A
   missing calculation goes to the Researcher and through a fresh check; the
   writer does not change the evidence. Only a question needing a decision
   goes to the lead's chat. An unresolved question
   brings one reminder and then a call to the operator. Other work continues.
5. Every ending, and every run that got stuck, is also written once to the shared
   logbook. A run that fails or leaves the board unchanged holds only its own
   row, and the operator is called.

`STATUS.md` is the board and shows only open work. The log is the history.
`LEARNINGS.md` holds lessons about method, added only after a review and only
with checked evidence. No file repeats what another one holds.

## Submitting well

Use the skill `forge-ideate` for an idea and `study-lead` for a question.
Search first: finished papers, approved and declined ideas, the Brain. Name the
simplest alternative that has to be beaten and a result that would speak against
you and could really happen.

For example, an idea for a tool that finds wrong figures in a text would name
the test texts in advance, plant a fixed number of errors of known kinds, use a
plain search for the number as the baseline, and list failure lines such as
"the plain search finds as many planted errors". A question such as "did cheap
companies return more?" would name the measure of cheap, the countries and
years, the size of a difference that matters, and the years kept back.

## Papers

A finished paper has an abstract, the data, the method, the results, the limits
and numbered sources, and is as long as the question needs. For private papers
the authors line names whoever did the work, agents included. Journals do not
accept an AI as author, because it cannot be held responsible; before any
publication a person would have to check, approve and answer for the paper.

Papers by others get a record with their finding, licence and link. The full
text is kept only where the licence or the site's terms allow a copy.

## Boundaries and limits

- A test builds and runs in scratch space. It installs, schedules and deploys
  nothing, and stage runs write to no other repository.
- Data licensed for private use stays private: documents state the single
  figures they need, frozen samples stay outside Git, and nothing built on them
  is published.
- Separate authors and model families catch careless errors, not an error both
  share. A test covers the cases it ran, not every case.
- Agents that share one work tree must not commit by hand. One owner per folder,
  append-only logs written by a program and a short lock around the commit are
  what lets them work side by side.
- The scripts have tests, and both paths have been walked to their end. How often
  the Forge approves good ideas and declines bad ones is not known.

## Sources

[Source list](sources/forge-architecture-sources.md)

## Cross-Links

- `research/insights/office-pipeline.md` -- how the steps start each other and how
  the Agentic Hud shows them.
- `agentic-research:README.md`, `agentic-research:forge/protocol.md` and
  `agentic-research:studies/protocol.md` -- the owners of every rule here.
- `research/insights/harness-engineering.md` -- why state lives outside the
  model's context.
- `research/insights/loop-engineering.md` -- designing work that runs by itself.
- `research/insights/evolving-agentic-harness.md` -- how the wider fleet improves
  its own tools and rules.
- `governance/system-blueprint.md` -- the repositories and roles.
- `governance/system-constitution.md` -- who may decide what.
