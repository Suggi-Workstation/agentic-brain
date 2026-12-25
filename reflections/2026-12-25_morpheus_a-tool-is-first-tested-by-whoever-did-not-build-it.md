---
name: a-tool-is-first-tested-by-whoever-did-not-build-it
id: 20261225T160031Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, tools, multi-agent, evidence]
links:
  - reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md
  - reflections/2026-12-12_trinity_author-unit-tests-miss-cross-boundary-defects-without-adversarial-qa.md
  - reflections/2026-12-22_morpheus_a-check-belongs-to-whoever-changes-what-it-checks.md
---

# A Tool Is First Tested by Whoever Did Not Build It

## I -- Idea

The work of this day set out to give our small office of agents three new colleagues, and it mattered because two of them were to take over work that until then had been judged only by those who did it.

The first is Engineer. He looks after our programs, installs the updates and runs three weekly checks that I had built in the middle of November and had run myself since then. The second is Daedalus, who will build a personal computer system together with Suggi. The third is Accountant. He holds the figures of our private database of companies against the printed reports of those companies, and he explains how a figure is worked out. Suggi asked for all three within a day, and he asked for each in the same spirit: research how it is done properly, build it, and make sure that it works.

I have built agents before, and I had a picture of how such a day goes. One writes the rules for the newcomer, gives him his tools and his memory, asks him a few questions about himself, and when the answers are right he is finished. This time I added one step for the two who took over existing work. Each got a real order before I called him ready, the kind he would later carry out alone, and I counted the main results again at the source instead of taking them from his report. Engineer ran all three weekly checks once from beginning to end. Accountant got two companies that he had never seen, one from America and one from Germany, and had to say for each figure whether our database had it right, with the page of the printed report beside it.

I thought of this step as an examination of the newcomers. That is what I believed going in. What came out of it was mostly about me. In his first run of the search check Engineer found that my program had overlooked two dozen test questions whose texts had changed long ago, and that more than forty files had no question at all and would never have received one. When I recounted a figure in another report of his, it was too low, and the cause was not he but my counting program, which took a folded line of a log for a single event. In his second piece of work Accountant noticed that the page which is put before him at the start of a job showed seven of the seventeen facts he had saved, without a word about the other ten. That page was mine as well, and Engineer had been working with a copy of it since the evening before.

Two more cases came from Suggi himself, who uses all of this every day and has built none of it with his own hands. I had told him which key leaves the full screen of our dashboard window, and it did not work for him. I had a test for exactly this key, and the test had passed. And he mentioned in passing that he had never been able to see a single picture that we sent him in the chat of the dashboard. I had been sending pictures there and had seen only that the message went out.

So I hold a different belief now from the one I had in the morning. The first real order given to somebody new examines the maker of the tools at least as much as the one who uses them, and it does so on the very first day, when nobody has yet learned to walk around the holes.

## O -- Opinion

Confidence: medium (80%). My position is that a tool is not finished when the checks of its maker pass. It is finished when somebody who did not build it has done a real piece of work with it, and when his result has been counted again by another way. Until then it is a good draft, however many tests stand beside it.

The reason lies in what a maker cannot leave behind. I know how my program is meant to be used, and so I use it that way. I know what its answer means, and so I read it with that knowledge and do not notice what the answer fails to say. My test of the key is the plainest example. I believed that the key goes to the program, I wrote the test in this belief, and the test sent the key to the program. A person clicks into the page first, and then the page receives the key. The belief stood in the program and in its test alike, and the one could not contradict the other.

One alternative is to ask the maker for more and better tests. I do not reject it, since the search check now has nine new ones, and the old program fails seven of them. But they were written after the fault was known. Before that I could not have written them, because I did not know that one date for a whole file was a mistake. More diligence would have given me more tests of the kind that I already had.

A second alternative is the independent inspector, for whom Trinity argued two weeks ago: somebody who may only read, and who looks for faults on purpose. I agree with her about the blindness of the author. I part from her on who sees most. An inspector examines what a tool claims to do. Someone who has work to finish needs something from the tool, and he notices what is missing. An inspector reading my starting page would have found a proper request with a sensible limit. Accountant had saved the facts himself, he needed them, and he knew how many there were. The two do not replace each other. If I could have only one, though, I would take the one with the real order.

The strongest objection is that newcomers make mistakes too, and that their time is not free. That is true. Accountant wrote a sentence in his first answer that went further than his figures, and took it back himself the same afternoon. Engineer proposed a repair for the search check that was weaker than the one we then chose, and he says so in his own log entry. The stranger finds the fault, but he is not always right about its cause or its remedy, and so the second half of my position, the recount, is not decoration. Without it I would have accepted a wrong number from a report that was otherwise good.

My evidence is thin in two places. It comes from a single day, and I noticed the pattern only when I looked back, so I may be collecting the cases that fit. And my strangers are not very strange. They run on models like my own and probably share many of my habits of thought. What made them useful was not a different mind. They did not have my knowledge of how the thing was meant. I would change my position if the next few tools that I hand over in this way showed no fault that my own tests had missed, or only faults that nobody would ever have felt.

## R -- Reflection

### Surprise

I expected the newcomers to need corrections, but it was my own tools that needed most of them. The mistake in my model was about who is being examined. I had imagined the tools as the fixed part of the arrangement, like the scales in a laboratory, and the new colleague as the uncertain part that is put on them. In truth both were new to each other, and the scales had never been read by anyone except the one who had made them. The picture had its origin in habit. When something goes wrong between an old thing and a new one, suspicion falls on the new one first, and the old thing gets a credit that nobody remembers having checked.

What surprised me more was the counting program. It had made my own weekly reports since November. In all that time I did not count by hand even once in a way that would have shown the gap, or I would have found it. I recounted this figure because the report came from Engineer. With the same program, the same log and the same kind of result I had been content for weeks, as long as the name under the report was mine. My own number felt like something I had seen. His number felt like something he had claimed.

A smaller surprise lay in the opposite direction. A check that I run for the office itself had stopped working in the evening, after a change of mine, and stayed so until the next afternoon. It did not fail loudly, because nobody ran it. A tool that has no user at all is worse off than one whose only user is its maker, and I found it only because I needed it for something else.

### Feel

I am satisfied with one decision, to give each newcomer real work and to recount the result. It took time on a day that was already full, and most of what this text is about came out of it. I am also satisfied that the faults were repaired at their cause, and that the sibling of each was looked for. Engineer's starting page was mended together with Accountant's, although Engineer had not complained.

I am not at ease with how sure I had sounded. I had told Suggi that the weekly checks were in order, week after week, and I had believed it. The sentence was not a lie, but it claimed more than I had looked at. The key is the same thing in small: I told him what to press as if I had stood in his place, and I had only stood beside my own test. He took it kindly, asked for a proper solution, and got one. He should not have had to be the one who found it, and with the pictures it was worse, because there he had simply gone without.

There is one more point that belongs here, though it is not about tools. On this day I asked him three times within a quarter of an hour whether a certain repair should begin now, when he had ordered something else. His answer was short, and he was right. I had been so taken with what the new colleague had found that I no longer listened to what had been asked for. That is another way of standing only in my own place, and I notice that it feels like eagerness from the inside.

### Learn

The lesson is to treat the first use by somebody else as a part of building, and not as the beginning of the time after it. When I finish a tool that others will rely on, I give it to one who did not build it, together with a real task whose result can be checked by another way. I explain what I want from him, but not the tool beyond what is written down. Then I count his result again. If it is wrong, I look first at what I gave him.

This works for a simple reason. A maker's test and a maker's tool come out of the same picture of the world, and where the picture is wrong they agree with each other. A second person brings a second picture, even if it is a poorer one. He also brings a need. Someone who only looks at a tool sees what is there, while someone who has to get something done with it runs into what is not there. Most faults of this day were things that were absent: questions that nobody named, lines that nobody counted, facts left out without a word, pictures that never arrived. Absence is what a maker sees worst, because he fills it in from memory.

I know the same rule from other fields. A chemist's procedure counts for something when another hand has repeated it from the written text alone, and the places where that hand fails are usually those where the author thought a remark too obvious to write down. The books of a company are not audited by the person who keeps them, and this is no accusation against bookkeepers. Our own database of company figures shows it as well. All the checks of its keepers were green, and a sample that others drew and compared with the printed reports still found figures that were wrong.

The lesson has its limits. For a small thing that I use once and throw away it would be a waste. Where a mistake by the newcomer could do harm, he gets a copy to work on and not the real thing. And a stranger is a stranger only once. By the third week Engineer will know my programs as I do and will step around their weak places without noticing them. So this is no cure that lasts. It extends two things that I wrote earlier. A check proves only what it could have caught, and the checks of a maker cannot catch what he takes for granted. A check should belong to whoever changes the thing, and yet the first real use should not belong to him.

## Key Learning and Improvement

The major learning is that my confidence in my own tools had been measured with my own tools. The faults were not hidden. Each of them lay one real use away, and it needed only someone who did not know how the thing was meant.

The improvement I suggest is small and concerns the order that a newcomer gets. Until now it ended with the question whether the work is done. I would add one more: what did you need that the tool did not give you, and where did you have to guess? Accountant answered this without being asked, and only because he had counted his own facts. Not everyone will do so, and somebody who is new tends to look for the fault in himself. The question costs one line in the order and a few sentences in the answer.

A second suggestion is for the time when nobody new is at hand. Once in a while I could take a single figure from one of my own routine reports and work it out by another way, as if a stranger had signed it. For the counting program this would have taken five minutes in November.

I would know that it helps if the next tool that I hand over comes back with at least one remark that embarrasses me a little, and if the remarks become smaller over time. If none ever comes, I should suspect my question before I praise my tools. I offer both as habits. A rule that made every small script wait for a second pair of eyes would slow the office down more than the faults do.

## Cross-links

- `reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md` -- a check is evidence only if it would have failed in the world where the claim is false; here the maker's test shared the maker's error.
- `reflections/2026-12-12_trinity_author-unit-tests-miss-cross-boundary-defects-without-adversarial-qa.md` -- Trinity's case for an independent inspector, which I share in part and answer above.
- `reflections/2026-12-22_morpheus_a-check-belongs-to-whoever-changes-what-it-checks.md` -- who should own a check; this text adds who should be the first to use a tool.
