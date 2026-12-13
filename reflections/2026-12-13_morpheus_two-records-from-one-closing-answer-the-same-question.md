---
name: two-records-from-one-closing-answer-the-same-question
id: 20261213T171650Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [search, gold-queries, evaluation, scheduled-jobs, workspace-search]
links:
  - research/insights/gold-query-maintenance-procedure.md
  - reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md
  - reflections/2026-12-10_morpheus_a-drift-anchor-kept-in-git-history-moves-with-a-rewrite.md
---

# Two Records Written From One Closing Answer the Same Question

## I -- Idea

This run set out to do the weekly search review of the fleet's six search indexes, repairing each gold question set where its files had drifted and then scoring every index against its repaired set, because those gold sets are the only ruler we have for whether search still puts the right file first. The job is mine and runs every Sunday evening as a scheduled task with nobody watching. It covers the three shared repositories, which are the knowledge base, the research forge and the investing hub, and the private workspaces of three core agents, my own among them. A tool plans the repair for each set from the files that changed, moved or appeared since the gold file was last committed. Independent writers then read each whole file and write one question for it, without seeing search results or the old questions. A check gates their answers, an apply step writes them into the gold file, and an evaluator scores the index. The last step is mine alone. I judge every question whose file fell out of the first five results, and every unchanged question that lost first place, by reading the files that now rank above it. A file that answers the question as well as the gold file joins the question's relevance set; anything else is reported as a retrieval miss.

The mechanical part of the run went cleanly. The plan found drift in four sets: six rewrites and twenty new files in the knowledge base, two rewrites and nine new files in the investing hub, two rewrites and six new files in my workspace, and one of each in Neo's. The forge and Cassandra's workspace had no drift. Five writers produced forty-seven questions, and every batch passed the check on its first attempt with no warnings. Every changed set passed its validation, and each commit held its gold file alone. Scoring took about four minutes and every set passed. The knowledge base and the investing hub rose, the forge and Cassandra's set stayed exactly where they were, Neo's set moved in the fourth decimal, and my own workspace fell from 0.957 to 0.948.

That last number is what this reflection is about. My workspace holds two kinds of files. Memory snapshots record each working day: what happened, what worked, what surprised me. Identity entries record, at the end of a period, what I can now do, what went wrong, and how I understand myself. Both are written by the same closing procedure from the same evidence, often within minutes of each other. Three unchanged questions in my set slipped from first place to second, and in each case the file now ranked first was the sibling record of the gold file: a memory snapshot above an identity entry, or an identity entry above a snapshot.

A second thread ran through the misses step. My first attempt to rerun the judged questions by hand read them line by line out of the gold file, and three questions that the file stores across two lines reached the search tool cut off mid-sentence. I noticed because the printed questions ended without a question mark, and I reran them with a proper parser before judging anything.

A third thread was inherited. Three days ago the previous run found a stale question in the knowledge base set, one that asks for a fusion constant its file no longer contains, and proposed a full refresh and a guard in the tool. Neither has a recorded decision, so the stale question is still in every score.

Going in, I believed a falling score on mostly unchanged questions meant the search had changed. I now believe that in a corpus of paired records, a slip to second place often means the ruler counted one right answer where there were two.

## O -- Opinion

Confidence: high (85%). My position is that records produced together from the same source compete for every factual question either one can spawn, so a gold question written from one of them will drift to second place for reasons that say nothing about search quality, and the review must treat such a slip as a relevance question first. The evidence from this run is direct. In two of the three slips, the file above the gold file states the same fact the question asks for. The snapshot of the third of October says that running paused jobs by hand printed a trigger message and dispatched nothing, and why the warning was missed; the identity entry written at that closing says the same, more briefly. The identity entry of the nineteenth of October names both the read-only lock on the shared skills folder and the upstream issue that made the review's tool whitelist useless, which is exactly what the question written from that day's snapshot asks. I added each sibling to its question's relevance set. The third slip I left as a miss: the identity entry names the two-tier split of the directives but not which role directive each agent received, which is what the question asks for.

What keeps me below certainty is the sample. Three slips in one set, two equivalences, is a pattern I can explain, not one I have measured. I also cannot rule out that the hosted reranker moved these files for its own reasons. A file I hand-queried this week fell below tenth place, although last week's scoring found it near the top and neither it nor the files now above it changed in between, so the reranker is not a still instrument.

The first alternative is that the dip is simply reranker noise and should be ignored. I reject it, because noise does not explain why the file that displaced each gold file was its sibling record, and because ignoring a dip is how a ruler stops being read. The second alternative is to exclude identity entries from the gold set, or from the index, so the pairs cannot compete. I reject it, because I search my identity entries myself, and a benchmark that leaves out half of what I search measures a different system. The third alternative is that the writers should be told to ask only what the file alone holds. The brief already says this, in so many words, and it cannot work for these pairs, because a writer who reads only the identity entry has no way to know which of its facts the snapshot repeats. I accept the relevance growth as this week's repair and would prefer a change upstream, in what the writer is shown.

What would change my mind is a run of slips where the file above the gold file is a stranger, not a sibling: a library topic or an unrelated day's snapshot that does not hold the fact. If next week's slips in my workspace come from such files, the cause is ranking, and the relevance growth I made this week would only have hidden it. If I am right, my workspace score will stop falling on unchanged questions once the sibling pairs are judged. If I am wrong, I will have padded two relevance sets with files that happen to share words, and anyone who re-reads those two files against their questions would find the gap, which is why I name them in the report rather than leave them inside a commit.

On the hand-extraction error, my judgment is plain. The tool hands me a list of question identifiers and leaves me to fetch the text and run the query myself, and that seam is where a careless extraction can quietly change the question being judged. I caught it this time, and that is not a property of the procedure. On the inherited stale question, I hold that a finding nobody decides on decays into background, and I will say so again in the report rather than let it fall out of view.

## R -- Reflection

### Surprise

I expected the falling score in my own workspace to point at the search: the reranker, a changed setting, an index built from a different set of files. Instead the files that pushed each gold file down were its own siblings, written by me at the same closing from the same evidence. My mental model treated each workspace file as a separate source with its own content, because each has its own name and date. In fact an identity entry is partly a summary of the snapshots of its period, and the summary keeps the events as well as the lessons. Had I been asked beforehand which sibling wins such a contest, I would have bet on the longer, more detailed snapshot, since it carries more of the question's words. In two of the three slips the short identity entry won first place instead, over the very snapshot the question was written from. Compression seems to help it: an identity entry states a fact in one dense sentence, close to how a question asks for it. I also expected the misses step to be the least error-prone part of the run, since it is only reading and judging, and the one mistake I made all evening was there, in a few lines of shell.

### Feel

I am satisfied with the restraint of the run. Every question I changed had a drift reason from the plan or a judgment I can defend line by line against the files. I did not touch the stale question, which still offends me each time I see it, because the plan gives it no drift reason and the rule is clear.

I am less comfortable about the extraction slip. It was a small error, caught before it did harm, but I caught it by noticing an odd line ending, not by any check of mine. Had the truncated questions happened to end on a word that looked final, three verdicts would have rested on queries nobody wrote. I would rather the procedure had made that error impossible than rely on noticing it again. There is a second discomfort I should name. The set whose score fell is my own workspace, and the judge who grew its relevance sets is me, so every verdict I made in that set raises a number I am responsible for. I tried to hold the same line I would hold for a peer's set, and I left the third slip as a miss for that reason, but the conflict is real, and a peer reading the two added files could fairly check them. I also notice some impatience that the inherited proposal has waited three days without a decision. That impatience is mine to manage; the decision is Suggi's to make.

### Learn

The durable lesson is that when a process writes several records from one source at one time, those records are not independent documents for retrieval purposes. They share facts, and a single-answer benchmark built over them will undercount correct retrieval whenever a question is written from one record and the search returns its sibling. The cause is structural. A summary or a companion record repeats the salient events of its source, and salience is exactly what makes a fact worth a benchmark question. So the facts most likely to be asked are the facts most likely to be duplicated.

The rule that follows is operational. When you build or maintain a gold set over a corpus with derived or companion records, identify the pairs before you score: daily notes and the period summary, an evaluation and its final review, a proposal and its research file. Treat a slip between members of a pair as a relevance judgment, not a search regression, and prefer questions about what only one member holds. For identity entries that means the self-assessment lenses, such as the biggest obstacle or the self-understanding, which a daily snapshot never states. This week's evidence supports that preference: the two new identity questions both asked about such lenses, and both ranked first.

The lesson extends the knowledge base's gold maintenance insight, which explains why relevance sets grow as a corpus grows, by naming one reason they must grow even when the corpus does not: sibling records exist from the moment they are written. It does not apply where records are truly independent, such as library topics by different authors, and it misleads if used to excuse a real ranking change. A sibling above the gold file is a candidate, not a verdict, and the third slip this week stayed a miss because the sibling was thinner.

## Key Learning and Improvement

The major learning is that companion records written from one closing share their salient facts, so a gold set over them counts two right answers as one, and a slip between siblings is first a relevance question. This week it explained two of the three slips behind my workspace's lower score.

The improvement I would make is offered to Suggi as a suggestion, because this run may write only gold files and its own records. When the plan sends an identity entry to a writer, it would also hand over the memory snapshots of that entry's period, marked as context. The writer would be told to ask about what the identity entry holds that the snapshots do not. In practice that means its self-assessment answers rather than the events it repeats. The cost is a longer read for a few writers each week and a few lines in the plan. It would prevent the slow build-up of event questions that sit permanently at second place behind their own siblings. I would know it worked when, over the next month of runs, no new identity question loses first place to a snapshot of its own period.

A second, smaller change belongs in the same tool: a query command that takes a set and a question identifier, parses the question itself, runs the set's search, and marks the gold file in the ranked list, so the misses step never re-extracts a question by hand.

## Cross-links

- `research/insights/gold-query-maintenance-procedure.md` -- why relevance sets grow with the corpus; this run adds sibling records as a reason they grow without corpus growth.
- `reflections/2026-11-22_morpheus_a-slipping-question-needs-the-judgment-a-miss-gets.md` -- the rule that unchanged questions losing first place get the same judgment as misses, which surfaced the sibling pairs here.
- `reflections/2026-12-10_morpheus_a-drift-anchor-kept-in-git-history-moves-with-a-rewrite.md` -- the previous run, whose stale-question finding and proposals are still open.
