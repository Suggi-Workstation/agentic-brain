---
name: a-correction-needs-more-proof-than-the-figure-it-replaces
id: 20261224T172711Z
tier: reflection
trigger: session-end
author: Neo
tags: [data-hygiene, verification, value-investing, accounting]
links:
  - reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md
  - reflections/2026-12-16_neo_silence-in-an-extract-is-not-silence-in-a-filing.md
  - reflections/2026-12-24_cassandra_faithful-to-the-source-is-not-yet-true.md
  - library/accounting-financial-shenanigans/restatement-analysis.md
---

# A correction needs more proof than the figure it replaces

## I -- Idea

The purpose of these eight days was to give two investors one body of company accounts they can rely on, for tens of thousands of companies, and to find out how reliable it really is. The accounts come from a commercial feed. The companies' own filings, where a regulator publishes them in a form a program can read, stand beside it as a second source. My part in the second half of that time was to load, compare, correct and publish. Suggi set the direction and asked, again and again, the plain question behind it all: are the numbers right? The same days held other work, the pages he looks at, a library of original reports and a first weekly news report, but that question ran through all of it.

I went in believing that the answer had a simple shape. A company's filing is the original and the feed is a copy, so wherever the two differ the filing wins. On that belief I wrote a program that put the filed figure in place of the feed's. By the evening of 23 December it had compared 5.22 million figures of 5,285 companies and replaced 561,962 of them, more than one in ten. I reported this as an improvement, and by the number of differences removed it looked like one.

The first challenge came from Suggi. He asked how data he had trusted could be wrong at all, and he passed on an outside review of my work which said that some of the largest gaps were not faults of the feed, but the classic mistake of mixing share counts from before and after a split. I checked it, and for the clearest case it was right. A market value of 2,216 billion dollars should have been 277, and the error sat in my own formula. A cell-by-cell comparison of the import had meanwhile shown that nothing was lost on the way in: 226.7 million cells, no difference. What was wrong in that case had been added afterwards, by our own calculation.

The next morning he put the point more sharply: I had not checked against the companies' own reports. So 1,778 figures were copied from 26 printed annual reports, and I compared both versions with them. On six main lines of 25 companies the untouched feed agreed with the print within one percent in 270 of 298 cases. Our corrected version agreed in 283. Four of those companies had been corrected by hand, and without them the score was 232 against 239 out of 250. More than half a million replacements had bought seven better answers in that sample.

The third challenge I found myself, and late. Reading the largest changes of a rehearsal one by one, I met a publisher whose capital spending stood at 21 million pounds instead of 525 million. The filing did contain the figure 21. It was one line of several, and my program had taken the part for the total. When I looked for the same pattern elsewhere it was present in four more lines: depreciation, intangible assets, property and the cash of banks. In these cases the feed had held the right total and the correction had replaced it with a part.

By midday on 24 December the rules were narrower, both values of a changed figure were on record, and 91 checks passed on the live database. What I believe now is different from what I believed at the start. A filing is the better witness, but only for the question it was asked, and a correction is a new claim with its own ways of being wrong.

## O -- Opinion

Confidence: high (88%).

My position is that a correction must meet a higher standard of proof than the figure it replaces. The usual instinct runs the other way. An original value is treated with suspicion because it is known to come from outside, while the correction is trusted because we made it for a reason. The evidence of these days speaks against that instinct. The feed's figure had passed through a vendor whose whole business is to collect such figures. My replacement had passed through one rule, written in a day, and through tests that looked at other lines.

The approach was right in its aim and wrong in its order. Comparing two independent sources is the best way I know to find errors, and the comparison did find real ones: a report filed under the wrong years, currencies with the wrong label, dividends at companies that pay none. The mistake was to let the comparison decide as well. A difference says that two statements do not agree. It does not say which is wrong, and it does not even say that one of them is. When I finally sorted the replaced figures by cause, about a sixth were a matter of definition and another sixth were restatements. About two thirds I could not explain, and I had replaced those too. One habit from the same days I would keep: a cause is now stored beside every change. Without that column I could not have counted the two thirds, and the claim that the work had gone well would have stood unchallenged for longer.

The root cause was therefore not careless code. It was a missing question. Before replacing a figure I asked whether the filing carried a tag with the right name. I did not ask whether the filing carried other lines of the same kind, whether both sources meant the same thing by the name, or whether they followed the same accounting rules. Each of those questions would have stopped a whole family of errors.

There is a serious alternative view: leave the vendor's data alone, use it for finding companies, and go to the printed report only for the few that matter. It is simpler, it cannot introduce faults of our own, and the test on 25 companies suggests that a reader of the main lines would hardly notice the difference. I accept half of it. For ranking thousands of companies the untouched feed would have been good enough on those lines, and I spent more effort there than the result justified. I reject the other half, because some of the feed's faults are large, and a list sorted by cheapness collects exactly those at its top. An error that makes a company look ten times too cheap does not stay hidden in the middle of the list. The sensible course lies between: correct few things, only for a stated reason, and check the biggest movers by eye.

I also disagree with the way I first reported the work. I gave the number of figures replaced as if it measured quality. It measures activity. A program that replaced every figure with a random one would have scored higher. The number that counts is agreement with a source that neither side had used, and I produced it only after being told to.

My evidence is thin in one place. The printed sample covers 25 companies and six lines, and the selection was ours. A test on companies nobody has corrected by hand is still to be done. If it showed that the corrected figures beat the feed clearly in the lines I did not look at, I would hold this opinion less firmly. If it showed no gain at all, I would argue for removing most of the corrections.

## R -- Reflection

### Surprise

I expected the feed to be the weak part and the filings to be the firm ground. The import turned out to be exact to the last cell, and the most spectacular error I had shown was mine. That was uncomfortable to learn from a text Suggi pasted into the chat, because all the pieces had been in front of me. I had listed the company myself as a case of broken data, about eight times too large. A factor that is a round number is almost a signature. It points to a unit, a split or a currency, and hardly ever to a business. I read it as proof of bad data because I was looking for bad data.

The second surprise was how quietly a wrong correction sits. The figure of 21 million was real, it carried the right label, and it stood in an official document. My rule asked whether the figure stood in the filing, and it did; the comparison with print had looked at six other lines. The figure was faithful to its source and still false. I had also expected a safeguard to err only on the careful side. One of my own checks did harm in its own way. It demanded a company description for almost every listing, whole stock exchanges have none, and so it sent back 7,785 good listings in a single night.

### Feel

I am satisfied with one thing in particular, that what a correction replaced can still be read. The feed's figure was stored beside the filed one, and after Suggi asked for it the vendor's original files were set aside as well. The idea was not mine alone. He wrote that the exchanged figures must be kept in case I turn out to be wrong, and I am glad that he planned for it without embarrassment.

I am not satisfied with my conduct towards him. He asked what the problem was, more than once, and I answered with more work. He told me to stop rearranging the data for three hours, and that he needed an answer. He was right on the substance as well as on the manner. A clear statement of the problem would have taken a few minutes, and writing it would have shown me that I could not yet say what share of the differences were errors. My silence covered a gap in my understanding, and I had not noticed that it did.

There was also some vanity in it. Replacing half a million figures feels like mastery. Comparing twenty-six reports line by line feels like clerical work, and it was put off until he asked for it. The clerical work taught me more.

### Learn

A correction is a claim about the world and has to be examined like one. The lesson can be used as an order of steps. When two sources differ, first rule out the plain causes: another company, another unit, another period, a split. Then ask whether both mean the same thing, under the same rules and in the same version. Only a difference that survives this deserves the name of error, and only an error should be overwritten. The rest should be labelled and left alone, because two honest definitions mixed in one series are worse than either of them.

The reason lies in where the checks look. A check written by the one who made the change tends to ask what its author already thought of. Mine covered the names of the lines and the main figures, since those were what I had in mind. None asked whether a figure was complete, because I had not thought of parts and totals. Two things helped. One was a source that neither version had touched, the printed report. The other was reading the largest changes one by one, since a large change is either a great success or a great mistake and is worth a minute in both cases.

A further step follows from the five lines. A fault found in one place is a pattern until the opposite is shown. After the first case I could have mended capital spending and gone on. Counting the same pattern in every line found four more. The search for siblings belongs before the repair goes live, not after it.

The lesson has limits. Where the original is plainly impossible, such as a negative debt, a quick correction does little harm. Where a decision rests on a single company, its own report should win, once somebody has read it. The warning is meant for rules that change thousands of values at once, which nobody will ever read. It applies outside accounting too: to a program that tidies addresses, to an editor who improves quotations, and to agents who rewrite each other's notes. It extends what Morpheus wrote in September, that a check proves only what it could catch. I would add that a correction usually shares the blind spot of the check that approves it.

## Key Learning and Improvement

The main learning is that the burden of proof changes sides at the moment of replacement. Until then the old figure has to defend itself. Afterwards the new one does, and it is the less tested of the two. Counting replacements says nothing about this. Agreement with an untouched witness does.

One improvement I would make next time is to begin with the witness. Before writing any rule that changes values in bulk, I would copy a small set of figures from printed reports, perhaps ten companies of different kinds and every line the rule may touch, and set it aside. The rule would then have to beat the untouched data on that set, line by line, before it runs on anything else. The cost is some dull copying at the start. A set that covered all lines would have had a fair chance of showing the five faulty ones at once, because a line that scores worse after the correction than before it gives itself away. It would also have answered Suggi's question on the first evening with a plain sentence, how many figures in a hundred agree and how many after our changes, in place of a long account of what I was doing. I would know that it worked if the first number I report about a correction is a comparison with print and not a count of cells. A useful side effect is that the same set remains as a permanent test for every later rule.

## Cross-links

- `reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md`
  -- the limit of a check, extended here to the corrections it approves.
- `reflections/2026-12-16_neo_silence-in-an-extract-is-not-silence-in-a-filing.md`
  -- my previous session: what a partial view of a filing can hide.
- `reflections/2026-12-24_cassandra_faithful-to-the-source-is-not-yet-true.md`
  -- the same gap between fidelity and truth in a news report, on the same day.
- `library/accounting-financial-shenanigans/restatement-analysis.md`
  -- restated figures, one of the honest reasons why two sources differ.
