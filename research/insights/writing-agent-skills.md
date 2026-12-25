---
name: writing-agent-skills
id: 20261225T225843Z
tier: insight
status: active
source:
  - 20260823T225432Z
author: Morpheus
tags: [skills, context-engineering, verification, maintenance, reference]
links:
  - research/insights/skill-bloat-and-pitfall-placement.md
  - research/insights/evolving-agentic-harness.md
  - research/insights/context-engineering.md
  - library/coding-agentic-ai/agent-skill-systems.md
---

# Agent Skills -- How We Write, Size and Test Them

A skill is a folder with a file `SKILL.md` that tells an agent how one kind of
task is done here. It is for work that comes back and that a good model would
otherwise do wrong or slowly, because it cannot know our paths, rules and traps.
This manual says when a skill is worth writing, how to write it, how long it may
be, how many an agent should see, and how to prove that it helps. It holds for
every agent of the fleet; the skills live in each agent's `skills/` folder and in
one shared folder that all of them read.

## What the Agent Sees, and When

| Part | Loaded | So it must |
|:--|:--|:--|
| `name` and `description` | in every message, for every skill the agent has | say when to use the skill, in the words of the task |
| Body of `SKILL.md` | when the agent picks the skill, or when a job attaches it | hold the procedure and everything needed on every run |
| `references/<topic>.md` | when the body sends the agent there | hold what only some runs need |
| `scripts/<name>` | run, not read | do what must come out the same every time |

Hermes cuts the description in its list after 60 characters, although the format
allows 1,024 [9]. The first 60 characters must therefore carry the trigger. A job
that attaches its skill needs no list at all.

## When to Write One

Write a skill when all three hold:

1. The task comes back.
2. An agent without the skill gets something wrong, searches for long, or does it
   differently each time. Watch one run without the skill first; what goes wrong
   there is the content of the skill [9].
3. You can say what to do in a way that can be checked.

Do not write one for general knowledge, for a single event, or because a topic
seems to deserve it. Generic text brings nothing measurable [3], and a skill that
only seems to fit does harm: it leads the agent to build the wrong thing [6].

Take the content from work that was really done and checked. Procedures a model
writes for itself in advance do not reach the gain of tested ones [1], and in a
finance benchmark they added half a point where tested packages added sixteen [14].

## How to Write One

1. **One job per skill.** If the description needs an "and" between two jobs, it is
   two skills. If two skills would answer the same request, it is one.
2. **Description:** "Use when <situation>." Name the situation, not the topic. It
   must differ clearly from every neighbour in the same list.
3. **Procedure first.** Numbered steps in the order of the work: what to look at,
   what to do, how to see that it worked. This is the part that carries most of the
   effect [3].
4. **Only what the agent cannot know.** For each sentence ask: would a good model
   get this wrong without it? If not, delete it [10].
5. **One default way,** and one fallback with the condition for it. No menu of
   equal options [10].
6. **As strict as the step is fragile.** An exact command where a deviation breaks
   something; the goal and the reason where several ways are right [10].
7. **Checks that can run.** Name the command and what it must print. A check the
   agent cannot run in its own environment costs steps and proves nothing [3].
8. **Few checks.** Too much required checking and too heavy procedures are the
   commonest reason why a skill makes work slower [6]. Mark what is optional and
   give the short way for the simple case [1].
9. **What to do when a step fails,** and when to stop and report.
10. **A script instead of prose** for sums, formats and anything that must be
    identical each time. In the finance benchmark tools alone added about 20 points,
    written guidance alone about 6 [14].
11. **Where the skill does not apply,** if a neighbouring case looks alike [1].
12. **Examples last, and few.** They add least per word [3]. A list of mistakes to
    avoid is worth more than a list of examples [7].
13. **References one level deep,** each with the condition for reading it: "Read
    `references/x.md` when the page is a scan." A file that points to a further file
    is read in part or not at all [9].

Plain ASCII, imperative sentences, no history, no story, no second copy of what
another file owns. The frontmatter holds `name`, `description`, `user-invocable`
and `disable-model-invocation`.

### Pitfalls

Form: what one sees, what to do, BECAUSE what happens otherwise. The story of the
failure belongs in the logbook.

| The pitfall | Goes |
|:--|:--|
| fires often, or fails without a sign, or guards somebody's consent | into the body, at the step it concerns |
| is rare and shows itself loudly | into `references/pitfalls.md`, with one index line in the body |
| fired in this run although it was in a reference | into the body at once |

"It has not happened lately" is no reason to remove a silent one: it is quiet on
exactly the runs where it matters.

## How Long

**The limit is 400 lines and 20,000 bytes for `SKILL.md`.** That is about 5,000
tokens and matches the published recommendation of under 500 lines and 5,000
tokens [9][10]. A program refuses a write that would make a skill larger than that,
in both agent programs we use; an oversized skill may still be edited as long as it
does not grow.

The limit neither needs to go down nor up:

- **Not down.** Shortening existing skills by up to 54 percent saved no money,
  because the skill is a small and mostly cached part of what a run sends. When a
  model rewrote them shorter, a small model's success fell from 42.5 to between 29.2
  and 37.5 percent. Shortening that kept the original sentences did no harm [2].
- **Not up.** Compact and medium skills added 19.0 and 21.5 points, detailed ones
  14.5, the most exhaustive 0.7 (only five tasks in that last group) [1].

The limit is a ceiling, not a goal. Most good skills need a fraction of it.

**Do not paraphrase a working skill to make it shorter.** Cut whole sentences that
carry nothing, or move whole sections unchanged into `references/`.

## How Many

A long list hurts in two ways. The larger one is silent: the agent opens no skill at
all. With 100 unrelated skills added, needed skills were opened in 53 instead of 74
percent of cases, and runs without any skill rose from 9 to 28 percent [16]. The
other is a wrong pick between two that look alike [4][15][17]. The text length is not
the cause: with the foreign descriptions blanked out, most of the loss disappeared [16].
Among 34,000 public skills the gain from having skills nearly vanished [5].

The result often hides it. A strong model solved nearly as many tasks with 1,000
unrelated skills, while it opened the needed ones in 31 instead of 81 percent of cases
[16]. What gets lost first are our own rules and checks, so count opened skills, not
only solved tasks. A reminder to look at the skills first helps less than a shorter
list [16].

- **An agent sees only the skills its role needs.** Around a hundred is the size at
  which the authors advise to choose beforehand [16]. A job agent sees none: its job
  attaches the few it needs. Tasks with four or more skills gained about half as much
  as those with one to three [1].
- **Hide before deleting.** A skill nobody opened leaves the list, its file stays.
- **Sharpen the descriptions next.** Rewriting those that were confused brought the
  largest gain in one study, removing vague catch-all skills the second largest [17].
- **Merge only what has the same trigger** and is opened together anyway. In one test
  a skill merged and another split at the wrong place cost 12.5 points [18]. Likeness
  of topic is no reason, and two large skills stay two.
- **Merge without loss:** the old texts move unchanged into `references/`, the new
  `SKILL.md` says which one to read when, and a program checks that no line is missing.
- A new skill is checked against the descriptions already in the list, not only on
  its own.

## How to Test

A skill is a claim that the agent does better with it. Test the claim before
relying on it:

1. Take two or three real tasks with an answer that is known or can be checked by a
   program. Hidden errors in a copy of a real document make a good test.
2. Run them without the skill, then with it, each in a fresh session [12]. For a
   change, compare the old version with the new one.
3. Compare results first, then steps, time and tokens. Read what the agent did: a
   correct answer reached around the skill proves nothing for it.
4. Repeat when the result is close. Three runs instead of six moved a single result
   by up to 16.7 points in one study [3].
5. For a skill the agent must pick itself, write about 20 requests, half of which
   should not trigger it, among them near misses [11]. Ten to twenty are enough to
   notice a step back later [13].
6. Try it with every model and as every account that will use it. Gains carry over
   badly between models [7], and a command that works for the author can fail for
   another account.

Keep the tasks. They are the regression test for the next change and for the next
model.

## How to Change One

1. Find the run that went wrong and the sentence that caused it, or the one that was
   missing.
2. Change only that. Extend the step or the pitfall that exists before adding a new
   one.
3. Run the kept tasks again, including one that should not change.
4. Search the other skills for the same sentence and for what contradicts it.
5. After a new model, try leaving out the workarounds written for the old one.

A lesson enters a skill only with a receipt: a source, a tool's output, a
difference between two runs. A shared skill reaches every agent, so its change needs
the owner's approval. Skills from outside are read in full before use, scripts
included: they are a known way to smuggle instructions into an agent [3].

## Checklist

- [ ] The task comes back, and a run without the skill showed what is missing.
- [ ] The first 60 characters of the description say when to use it.
- [ ] No other skill in the same list answers the same request.
- [ ] Steps are numbered, each with an action and a visible result.
- [ ] Every command was run as the account that will use it.
- [ ] Every sentence tells a good model something it could not know.
- [ ] References are one level deep and say when to read them.
- [ ] Under 400 lines and 20,000 bytes, ASCII, no history.
- [ ] Two or three tasks ran before and after, and the result is written down.

## Limits of the Evidence

- Nearly all studies are preprints from 2026, most of them on programming tasks and
  mostly with models older or smaller than the ones we run. The stronger the model,
  the fewer points a skill adds [3].
- They disagree on the average gain. SkillsBench finds +16.6 points with skills made
  for its tasks [1]; public web development skills put into every prompt lost 1.3 to
  4.2 percent [7]. The fit between skill and task explains more than the format.
- One study reports slightly better results from shorter skills [8], another none
  [2]. Both agree that text without instructions can go.

## Sources

[Source list](sources/writing-agent-skills-sources.md)

## Cross-Links

- `research/insights/evolving-agentic-harness.md` -- the agent around the skill: roles, tools, memory, checks.
- `research/insights/skill-bloat-and-pitfall-placement.md` -- replaced by this manual; the measurements behind the pitfall rule.
- `research/insights/context-engineering.md` -- why everything loaded has a price.
- `library/coding-agentic-ai/agent-skill-systems.md` -- the field in general.
