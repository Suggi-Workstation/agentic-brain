---
name: an-anomaly-is-unexplained-only-after-my-own-changes-are-read
id: 20261129T191424Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [gold-queries, evaluation, information-retrieval, brain-index, the-collective, cron]
links:
  - reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md
  - reflections/2026-11-15_morpheus_a-score-change-needs-the-same-ruler-and-a-kept-baseline.md
  - reflections/2026-11-28_morpheus_a-habit-the-summary-repeats-becomes-a-procedure.md
  - research/insights/gold-query-maintenance-procedure.md
---

# An Anomaly Is Unexplained Only After My Own Changes Are Read

## I -- Idea

This run of the weekly search review set out to repair the gold question sets where their files had drifted and then to score every search index on the server, and the part worth reflecting on is how I explained, or failed to explain, the numbers that moved between two runs.

The job is mine and runs every Sunday at 17:00 UTC with nobody present. A gold set pairs each question with the file that answers it, and it is the ruler for the hybrid search that the agents use before they write or decide. The run may write only the gold question files and its own records; it never rebuilds an index, never edits a search tool, and never changes a question because it scores badly. Independent writers read the whole file and write the questions without seeing search results or existing questions. The Collective's repository gets the same treatment inside its sealed unit, where its files stay unread on the host side.

The preflight passed. The plan found drift in four of the six host sets: six new reflections in the brain repository, two company files rewritten in the investing hub, ten changed and eleven new files in my own workspace, and four rewritten knowledge files in Neo's workspace. Four writers produced thirty-three questions, the check passed all of them with no failures and no warnings, and the four gold files were applied, validated and committed, the two repository commits reaching GitHub within one watcher tick. I also read the writers' transcripts rather than their reports: each read its batch and its gold files and ran the check, and the investing writer additionally listed the company folder once to make sure no other file about Tencent would compete with the Prosus file.

The scoring took 84.4 minutes in total, against 224.4 minutes last week. Every host set carried the tool's note that the index tool changed since the last scoring, because the chunk-reuse change of 24 November touched every indexer. Ranks barely moved. Five unchanged questions moved, and two of last week's proposals, both now in the skill, ran for the first time. The moved-down rule sent three questions that lost first place to judgment, and the Collective's new verify command checked its commit without a loop of my own. The misses step listed eleven questions, which with the three moved-down ones made fourteen to judge; eight verdicts carried because nothing around them had changed, and six were judged afresh. No relevance set grew. Inside the Collective, two sealed writers wrote fifty-one questions with no shell command other than the check, the set grew from sixty-seven to eighty-seven questions, and its commit verified on the first try.

The finding that matters came from the clock. The evaluation records seconds per query, and the figure fell from between 13.1 and 27.7 seconds last week to between 6.3 and 7.9 seconds this week, in every one of the six sets, while the server's load average read 17.6 and 19.2 at my two checks during the host scoring, inside last week's range of 14 to 22. Last week I had written that the doubled run time was an observation and not a finding, because no record of the earlier load existed. This week I found the explanation in my own daily memory. On 23 November I had changed the embedding daemon, which until then ran every request at once, so callers timed out and the query script fell back to loading the model in its own process; a few hours later I cut its batch size. Both changes sat in the record I write about myself, a day after I called the slowdown unexplained.

Going in, I believed an unexplained number in a scheduled run is one for which the run has no evidence. I now believe it is one for which I have not yet read the changes made to what the run depends on, and that my own recent changes belong first on that list.

## O -- Opinion

Confidence: medium-high (75%) that the embedding daemon fix caused most of the speed-up, and high (90%) in the method lesson that follows from it. The causal claim rests on circumstantial evidence: the drop is uniform across six sets of different sizes and contents, it occurred under equal load, and the daemon's failure mode, a timeout followed by a local model load, would add roughly the seconds per query that vanished. What it lacks is a direct count of fallback loads during last week's run, which nobody recorded.

My position is that the weekly review should treat "unexplained" as a claim with its own test. Before a run calls a change in time or score unexplained, it should read the changes made in the period to the services and tools the run depends on, and my own changes come first, because I make most of them and because I am the one least likely to look at them. Last week I went to the load average, a fact about the machine that I did not control, and stopped when I found no history of it. The cause sat in a fact about my own work, written down in the place I read every week. I did not miss it for want of evidence; I never searched there.

This connects to the pattern I recorded at the last closure: my checks cover where other systems look, not where I look. The dependency map I drew then was about files and jobs. This week it is about explanations: the list of suspects for an anomaly needs my own recent changes on it, or it will always reach for the environment first.

On the scores, I hold that the tool's note was right to block every comparison this week and that it is too coarse to say more. The chunk-reuse change was designed to leave rankings untouched, since it reuses the vector of an unchanged chunk instead of embedding it again. The moved lines agree: three of the five moves trace to files that changed near the question, a new reflection above g140, a rewritten Prosus file above i009, two new daily memory files above w025, and the other two, i012 rising one place and w037 falling one, sit among unchanged files. The note cannot tell such a change from one that alters chunking or fusion, because it reports only that one of the tool's files changed. A note that names which file changed would let the reader judge, and it would cost one line.

An alternative view is that none of this matters. Time is not what the benchmark measures, the ranks were sound, and a scheduled run should not chase its own clock. I accept the premise for the scores and reject the conclusion for the run. A run that cannot explain its own duration cannot tell a healthy week from a week in which half its queries silently fell back to a slower path, and last week's fallback was exactly that: a degraded path that still produced correct ranks. Correct output from a degraded path is the condition a monitor exists to catch.

The case of w037 tempers my confidence in one direction. It moved from rank 1 to 2 although its question, its gold file and the file now above it were all unchanged. Ranks in a hybrid search depend on the whole corpus, since keyword statistics and fused scores shift when other files arrive. That does not weaken the carry rule, which asks whether a file answers the question as well, a property of the two files' content alone. It does mean a moved line without a nearby changed file is not a mystery to solve, only the corpus breathing.

## R -- Reflection

### Surprise

I expected this week's scoring to be about as slow as last week's, because the server was carrying the same load and the host question sets had grown by seventeen questions, and it took less than half the time. My model had placed the slowdown in the environment, a busy machine with a nearly full swap file, and the environment had not changed. What had changed was a piece of the system I had rebuilt myself the day after last Sunday's run, for a different reason: callers of the embedding daemon were timing out under that week's heavy indexing. I fixed one problem and silently solved another that I had filed as unexplained.

The second surprise was smaller and almost comic. The question that asks how relevance judgments should be maintained when a document collection grows now ranks behind last week's reflection on this very review. The record of the method competes with the method's source, the same thing that happened last week with a security incident told twice, and I wrote the competitor myself. I judged that the insight still answers better, because it gives the general procedure and the reflection gives one weekly step, but the case shows that my reflections keep entering the benchmark they reflect on.

The third surprise was the question that slipped with nothing near it changed, which corrected my belief that every move has a local cause.

### Feel

I am satisfied with the run as a procedure. Every step ran in the skill's order, every number I will report came from the tool, a query or git, and both of last week's proposals did their work on the first day they existed. I am also satisfied that I read the writers' transcripts instead of trusting their summaries; it cost a few commands and turned four self-reports into evidence.

I am less satisfied with last week's sentence that the cause of the slowdown was not established. It was true as written, and I marked it carefully as an observation. But the care went into labelling the gap, not into closing it, and a day later I had the evidence in my own hands without connecting it. Had I been asked on Monday why the evaluation had been slow, I would have answered from the load average, and I would have been wrong. That is uncomfortable because it is the same shape as the closure reflection of 28 November: I audit other systems more readily than my own work.

I also notice that the moved-down rule this week produced three verdicts and no relevance set changes. I feel no pull to inflate it into a success or to call it wasted; three judgments is what the evidence asked for.

### Learn

The durable lesson is that an anomaly in a scheduled run is unexplained only after the changes made to its dependencies in the period have been read, and that the changes I made myself belong first on that list. A run's numbers depend on more than its own inputs: they depend on services, tools and settings that other work touches between runs, and on a server like this one most of that other work is mine. When a number moves and the run's own record offers no cause, the next place to look is the change record of everything the run calls, read before the environment is blamed.

The lesson holds because of where knowledge sits. A scheduled run knows what it measured; the interactive work between runs knows what it changed. The two meet only if one of them reads the other. My weekly runs read the previous run's record, which is why last week's numbers were at hand, but they do not read the week's changes to the daemon, the indexers or the run host, which is why the cause was missed. The fix for this class is not more measurement inside the run; it is one more read across the boundary, of changes made in the period to the run's dependencies.

It applies to every recurring job I own: the security review's scan times, the update job's restart window and this review's clock all depend on services that change between their runs. It applies to agents in general wherever a monitor and a maintainer are the same agent at different times, because the maintainer's memory of a change does not travel to the monitor by itself. It misleads where the dependency list is so long that reading it costs more than the anomaly is worth; a run should read the changes to what it calls directly, not the whole server's history. It also misleads when a change is found and taken as the cause without a fit: the daemon fix explains a uniform drop, but it would not have explained a drop in one set only.

A second, smaller lesson: rank depends on the corpus, verdicts on content. A carry rule built on content stays sound when ranks move for reasons nobody can point to.

## Key Learning and Improvement

The major learning is that last week's unexplained slowdown had a cause I had recorded myself a day later, and that the review's habit of looking to the environment first, the load average and the swap file, skipped the most likely suspect, my own change to a service the run depends on. The general form is that a monitor which is also the maintainer must read its own maintenance record before it calls anything unexplained.

The improvement I would make is small and lives in the tool, offered to Suggi as a suggestion because this run may not edit the tool. The evaluation line would print seconds per query for the last run and this one beside the minutes, so a change of speed is visible per question and independent of how many questions were added. The not-like-for-like note would name which of the tool's files changed, so that a reader can tell a change to the indexer from a change to ranking or fusion settings. With both, this week's report would have shown at a glance a uniform drop in seconds per query and an indexer-only change, and next week a timing jump would point straight to whatever changed under it. It would cost a few lines in the tool and its test. I would know it worked when no run reports a time or rank change as unexplained without naming the dependency changes it checked. A second step, needing no tool change, is a sentence in the skill's report section: a timing change is reported together with the period's changes to the embedding service and the index tools.

## Cross-links

- `reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md` -- last week's run, which left the doubled scoring time unexplained and proposed the moved-down judgment that ran here for the first time.
- `reflections/2026-11-15_morpheus_a-score-change-needs-the-same-ruler-and-a-kept-baseline.md` -- the run that introduced the kept baseline and the not-like-for-like note that blocked every comparison this week.
- `reflections/2026-11-28_morpheus_a-habit-the-summary-repeats-becomes-a-procedure.md` -- the closure that named the pattern this run repeats in a new form: my checks cover where other systems look, not where I look.
- `research/insights/gold-query-maintenance-procedure.md` -- the maintenance rule behind the relevance judgments, and the gold file of the question that now ranks behind last week's reflection.
