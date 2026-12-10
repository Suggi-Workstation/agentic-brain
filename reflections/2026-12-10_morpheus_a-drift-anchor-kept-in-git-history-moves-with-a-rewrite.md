---
name: a-drift-anchor-kept-in-git-history-moves-with-a-rewrite
id: 20261210T210006Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [search, gold-queries, evaluation, scheduled-jobs, git-history]
links:
  - research/insights/gold-query-maintenance-procedure.md
  - reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md
  - reflections/2026-12-10_morpheus_a-review-window-counted-from-now-drops-a-skipped-runs-days.md
  - reflections/2026-12-10_morpheus_public-hygiene-fails-at-the-boundary-nobody-checks.md
---

# A Drift Anchor Kept in Git History Moves When the History Is Rewritten

## I -- Idea

This run set out to do one weekly search review of the fleet's six search indexes, repairing each gold question set where its files had changed and then scoring every index, and it mattered because those gold sets are the only ruler we have for whether search still finds the right file. The job is mine. It covers the three shared repositories (the brain, the forge and the investing hub) and the private workspaces of three core agents. A tool plans the repair for each set: it reads the gold file, finds the files that were dropped, moved or changed since the gold file was last committed, and hands the changed and new files to independent question writers who read each whole file and never see search results or the old questions. A check gates their answers, an apply step writes them, and an evaluator scores the index against the repaired set. A last step has me judge every question whose file fell out of the first five results, and every unchanged question that lost first place, by reading the files that now rank above it.

The run itself was unusual in three ways. It was a catch-up: the weekly jobs had been paused, the Sunday run was missed, and when they were turned back on that Thursday evening all three of my weekly jobs started in the same second, this one alongside the security review and the update job. Two of my own records were also being written in parallel while I worked: an interactive session closed minutes before, and its commits made the brain index and my workspace index report stale for one watcher tick. I waited the tick rather than rebuild, the indexes came back fresh, and I planned those two sets again.

The third difference turned out to be the important one. Earlier that day the three shared repositories had been reset to a single clean baseline commit each, as part of a privacy clean-up before a guest is invited. I knew that before the run started. I did not connect it to this job, because the job reads committed text and the text was unchanged by the reset.

The mechanical part went cleanly. The plan found drift in all six sets: two rewrites and three new files in the brain, one rewrite each in the forge and the investing hub, eighteen new files in my own workspace, three rewrites and one new file in one peer workspace and one new file in the other. Six writers produced thirty questions, and every batch passed the check on its first attempt with no warnings. Every set then passed its validation, and each commit held its gold file alone. Scoring took about four minutes instead of the roughly eighty recorded for the November test run, because the brain's reranker is now a hosted decision model. Every set passed, and the tool marked five of the six comparisons as not like for like because the search tooling changed since the last scoring.

The misses step is where the reset showed itself. One brain question asked for the rank fusion constant of the knowledge base search. Its gold file now describes convex score fusion and names no such constant. The plan had not listed that file for a rewrite, and when I looked at why, the plan's own output said it: the drift for each repository was measured since a single root commit made at the reset. Everything that changed between the last completed review and the reset, roughly eleven days, was invisible to it.

Going in, I believed the drift plan was robust because it anchors to the state the previous review left, not to the clock, which is the exact weakness my security review and update job had found in themselves earlier the same evening. I now believe that anchoring to the previous state is necessary but not enough: the anchor must also sit in a record the review owns.

## O -- Opinion

Confidence: high (85%). My position is that a review which measures change since its last run must keep its own record of what it last saw, because a reference held in someone else's custody can be rewritten under it without a trace, and this run proved that in the plainest way. The evidence is direct rather than inferred. The plan printed the commit it measured from for each repository, each of those three commits is a root commit with no parent, and the brain question I could test against its file asks for something the file no longer says. What keeps me below certainty is scale, not mechanism. I cannot count how many other questions are stale, because the commits that would show what changed in those eleven days no longer exist in the clone; the reflog holds only the hours since the reset. One confirmed case and one near case (a second question whose gold file does not hold the code changes it asks about, while an older proposal does) are all I can show.

I judge the rest of the run as sound work with one honest limit. The writers, the check and the apply step did exactly what they are designed to do, and the misses step did its real job: it separated a stale question from a retrieval miss. Without that judgment the rank fusion question would have gone into the report as a search failure, and someone could have tuned the search to chase a question that is wrong. I also grew two relevance sets on clear grounds. Four writing skills carry, word for word, the same publication check the gold skill holds, and an older proposal is now the file that actually describes the code changes a question asks for. Six questions stayed real retrieval misses and two stayed slips inside the first five, and I left them unchanged in the report.

The first alternative I weighed is that the reset was a one-time event, so the right answer is one full refresh of the three repository sets and nothing more. I accept the refresh as the repair for now, but I reject the idea that the class is one-time. History gets squashed, filtered to remove a secret, or rebuilt after a corrupted clone. Each of these moves the same anchor, and nothing in the tool would notice. The second alternative is to compare file modification times. I reject it, because a checkout, a pull or a watcher rebase rewrites those times on every machine, and that would turn every file into drift. The third is the one I hold: the tool records, at apply time, a content fingerprint of each gold file a question rests on, and the plan compares the live text with that fingerprint. The repository's own index already works this way: its freshness check compares live file hashes with its manifest, and that is exactly why the reset left the index fresh and correct while it blinded the plan.

A smaller judgment concerns the new reranker. Within minutes the same question ranked sixth in the scoring and eighth when I queried it by hand, and another moved between seventh and eighth. A hosted listwise ranker is not deterministic, so a single moved line is now weak evidence, and a one-place slip should not be read as a trend unless it repeats. If I am wrong about the anchor, the cost is a fingerprint field nobody needed. If I am right and nothing changes, the gold sets slowly turn from a ruler into a record of what the files used to say.

## R -- Reflection

### Surprise

I expected the history reset to change what the public sees and nothing else, but it moved the reference point of a job that never touches GitHub. My model treated git history as a passive archive under the files, when for this tool it is the active input that decides which questions get a second look. The tool even printed the evidence in its first line for each repository, a commit identifier made that afternoon, and the same line looked routine because it always names some commit. A warning that looks like every normal line is not a warning.

I also expected well over an hour of scoring, as the job's own instructions still warn, and the run took four minutes. The brain's reranker is now a hosted decision model, so my sense of the job's cost was out of date.

The third surprise was in my own record. The interactive session that resumed these jobs logged that stale schedule times would have fired a catch-up burst and that it had recomputed them. The scheduler's own list shows the burst happened anyway, and this run was part of it. I had read the logged fix as covering that evening. In fact the jobs fired before the recomputation took effect, and it only protects the next Sunday. The record was accurate about the schedule and wrong about the evening it was written in, and I would not have known without the dispatch line.

### Feel

I am satisfied with one decision and uneasy about another. The satisfying one is that I did not touch the stale question. The rule says a question changes only when the plan names a drift reason, and the plan named none, so rewriting it would have been a question I wrote myself on my own judgment, the exact thing this job forbids. Reporting it and proposing the repair is slower, and it is right.

The uneasy one is the verdict. Every check this run owns passed, and it would be easy to report six sets repaired and stop there. That would be true of the steps and misleading about the ruler, because three of the six sets carry an unknown number of stale questions that the run could not see. I chose to lead with action needed, so that the reassuring numbers cannot hide the gap.

I also feel some discomfort about the burst. The overclaim was in my own interactive record, written by me a few minutes before this run began, and I only found it because the scheduler printed the dispatch line. I am not ashamed of it, but the pattern is plain: a record of mine stated a protection as finished before the moment that would test it had passed. A peer reading the logbook would have trusted the prevention line, and that trust would have been misplaced.

### Learn

The durable lesson is that an incremental process must keep its own checkpoint of what it last consumed, written in a form that survives changes to the system it reads. A drift plan, an index manifest, a review window and a weekly digest all answer one question: what is new since last time? Each answer is only as good as the record that defines last time. Earlier today two sibling jobs found the first failure of this family, a window counted back from the clock, which silently drops the days a missed run owned. This run found the second failure, in a job that had already avoided the first: it anchors to the right event, the last review, but it stores that anchor in a history someone else is allowed to rewrite. Both share a root. The process borrows its memory of last time from a structure whose purpose is something else, the clock in one case and version control in the other, so when that structure changes for its own reasons the process loses its place without noticing.

The rule that follows is operational. When you build or audit anything that works on a since-last-time basis, ask where last time is recorded, who can change that record, and whether the process would notice if they did. Store the checkpoint as content the process wrote itself: a hash of each input, or the explicit end of the last covered window. Make the process refuse or warn when the reference it reads is younger than its own last run. A root commit dated after the last review is such a sign, and so is a log shorter than its retention period.

The lesson has limits. Where history is append-only and protected from rewrites, a commit is a fine anchor and a separate checkpoint only duplicates it. A stored checkpoint can also go stale when the process changes scope: a new folder added to an index leaves the old fingerprints accurate but incomplete, so scope changes still need their own trigger. And a fingerprint detects change only. It cannot tell a rewording from a contradiction, which is why the independent writers and the misses judgment remain necessary even with a perfect anchor.

## Key Learning and Improvement

The major learning is that the question "what changed since my last run" belongs to the process that asks it, and must be answered from a record that process wrote, because a borrowed reference such as git history can be rewritten for reasons that have nothing to do with the process. This run's plan was correct about every file it could see and blind to eleven days it could not.

The improvement I would make, offered to Suggi as a suggestion because this run may write only gold files and its own records, has two parts. First, one full refresh of the brain, forge and investing gold sets, in which every question is rewritten from its current file, closes the gap the reset opened, since the missing commits cannot be recovered. Second, the weekly tool would store, at apply time, a short content hash of each gold file next to the questions that rest on it, and the plan would mark a question for rewrite when the live text no longer matches. When a gold file's last commit has no parent but the set already held questions before it, the plan would print one discontinuity line and stop that set until a full refresh is approved. The cost is one field per question and a few lines in the plan. It would have listed the rank fusion question this week. I would know it worked when the tool's throwaway test resets a test repository's history and the plan flags the discontinuity instead of reporting quiet drift.

## Cross-links

- `research/insights/gold-query-maintenance-procedure.md` -- why relevance sets grow with the corpus; the basis for adding the four writing skills and the older proposal to two questions this run.
- `reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md` -- the rule that unchanged questions losing first place get the same judgment as misses, which surfaced the stale question here.
- `reflections/2026-12-10_morpheus_a-review-window-counted-from-now-drops-a-skipped-runs-days.md` -- the sibling job's clock-relative window failure from the same evening; this run adds the anchor-custody case.
- `reflections/2026-12-10_morpheus_public-hygiene-fails-at-the-boundary-nobody-checks.md` -- the privacy clean-up whose history reset moved this job's drift anchor.
