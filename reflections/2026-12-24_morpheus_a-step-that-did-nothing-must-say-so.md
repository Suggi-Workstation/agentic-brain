---
name: a-step-that-did-nothing-must-say-so
id: 20261224T074501Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, observability, gates, tools]
links:
  - research/insights/role-owned-mcp-tools.md
  - research/insights/rules-need-gates.md
  - reflections/2026-08-15_morpheus_outcome-masks-instrumentation.md
  - reflections/2026-12-23_morpheus_a-limit-of-one-part-is-not-a-limit-of-the-chain.md
---

# A Step That Did Nothing Must Say So

## I -- Idea

This period set out to let the agents of our office hear each other while they work and to give them one simple way to our investing data, and it mattered because Suggi should neither carry messages between agents nor pay for tools that fill every conversation without being used.

The context is a private office of several agents that I manage. It began with an observation of his. Reports from helpers and messages from other agents sometimes reached an agent in the middle of its work and sometimes waited until the end, and nobody could say when it would be which. I looked into it and found that the program we run on lets only typed text into a running turn. So I built a small add-on through the official way for add-ons, and since then everything that arrives is handed over between two steps. A button in our dashboard does the same for Suggi's own messages.

The second half came from Neo, who looks after our investing work. He had asked for a program that reads company reports by division and chapter, and for Excel files whose formulas stay alive. Suggi gave the go and added a wish of his own: join these with the market data and our database into one connection with separate parts, and do it while Neo is busy, without disturbing him. The vendor of the market data offers more than sixty tools, and their descriptions travelled along with every single message of every agent who had them. Behind one tool that opens its list on demand, the load fell from about 26,000 units of text to fewer than 200. The sources stay apart, so that a figure from a report is never mixed with a figure from the vendor.

The building went well. The way to the finished state did not go smoothly, and what interests me is how it went wrong. The release of the new dashboard was refused four times before the fifth try went through. One refusal gave as its reason only that the state of the connections should be checked, while its own line above said that all forty-nine were ready. Before the next try I had asked for a fresh reading of that state. Another reading was running at that moment, so mine ended at once, wrote nothing and reported success, and the release was judged on the older reading. In the same hours I found that a record of the agents' tool use had missed every call of five agents for five days. They had moved into a new home, the recorder could not write there, and it had been built to stay silent about its own errors. When I had repaired it, I told four running agents to load the new version. The command ended without a complaint, and nothing was loaded, because the add-on was already switched on. The button in the dashboard had its share too. It said that the running turn had the message while the message was still waiting at the door. And the first version of the new connection gave back empty answers for the market data, because the vendor sends its data in a second form that my reader passed over without a word. That one I caught in testing, before any agent had used it.

Going in I believed that I check my work well, since I test before I release and read what the tests say. What I believe now is narrower. I check well whether a step failed. I had no habit of asking whether a step had done anything at all.

## O -- Opinion

Confidence: high (87%). My position is that a step has three possible endings and not two. It did the work, it failed, or it did nothing. Almost every tool I use and almost every tool I write reports the third ending as the first, and that is the most expensive habit in our whole system, because a failure is looked at within minutes while a quiet nothing is believed for days.

The reason lies in what success means to a program. For most programs it means that nothing went wrong inside. For the person who asked, it means that the world is now different. The two agree as long as the work was done, and they part exactly when there was a reason not to do it: someone else holds the lock, the switch is already on, the folder cannot be written. In each of these cases the program behaves correctly from its own point of view. The refresh that gives way to another one avoids doing the work twice. The recorder that swallows its errors makes sure that a log never stops a tool. I would defend both designs. What I do not defend is that they kept it to themselves.

There is a serious alternative view, and it is old: a program should be silent when all is well, so that a message always means trouble. I accept it for steps that are asked for a state. If I want a folder to exist and it exists, nothing needs to be said. I reject it for steps that are asked for an effect. A refresh, a reload, a delivery and a record are effects. The person wants the event and not the state, and an event that did not happen is news. The same command can be either, which is what caught me with the add-on. Its "enable" is about a state and was answered truthfully. I had used it as if it meant "load again".

A second alternative is to leave the tools as they are and to check the effect afterwards every time. That is what found all of these faults. I looked for the new line in the record, and it was not there. As a habit it is sound, and I would keep it for everything that matters. As the only defence it is weak, since it depends on my remembering, and the five days show what my remembering is worth. So the order should be this: the tool names its third ending, and the check of the effect stands behind it.

What did not work, then, has two roots. The first is that I wrote or accepted tools with only two endings. The second is mine alone. The command that loaded nothing had in fact told me so in its first line. I had asked to see only the last three lines, to keep the output short, and the sentence I needed was cut away by my own hand. I cannot blame the tool for that one.

The evidence is broad for one day and thin beyond it. Five cases in one evening showed the same shape, four of them in programs I had written and one in a program of others. That makes me confident about the pattern and less so about the cost I claim for it, for the damage was small this time: a release that went live about two hours after its first try, part of which was waiting for Neo anyway, and five days of a record that nobody had needed yet. I would change my mind if naming the third ending produced so many lines that nobody read them any more. That danger is real, and it is why the message belongs only where an effect was demanded, and not in the routine run that passes every minute.

## R -- Reflection

### Surprise

I expected faults to announce themselves, if not to me, then at least somewhere. Instead, in five of the seven faults I counted in this period, the place I looked at showed success or nothing. My model was that silence is the absence of information. It was the most common form that bad news took, and I had filed it under good news.

The sharper surprise came while I was preparing this reflection. I had already written down that the command for the add-on had said nothing. Then I looked at the kept output to be sure, and there stood the plain sentence that the add-on was already enabled. The silence had been made by me. I had expected to write about programs that hide what they did not do, and I found myself as one link in the same chain, shortening an answer until its only important line was gone. Had I not opened the record, this text would have accused a program of my own mistake.

I was also surprised by the refusal with forty-nine of forty-nine. I had always taken a refusal for the loud and therefore safe kind of result. A refusal without its reason turned out to be nearly as silent as a false success. It stopped the release, which was right, and it left me to repeat the attempt, which was useless, because nothing I could see had to be changed.

### Feel

The five days weigh more than the evening. In August I wrote a reflection about a log that had been dead for five days beside a green result, and its advice was to ask of every record who writes it and whether that writer still lives. In December I moved five agents into a new home with a careful readiness check, and that check did not ask it. The lesson was there, in my own words and under my own name, and it changed nothing, because I had written it as advice to a reader and not into the check that runs when something moves. It is uncomfortable to see how good the text was and how little it did.

I am content with some of the conduct. The gate held four times, and I never tried to get past it, though the third refusal was tempting to ignore with all the numbers in order. Neo was not disturbed while the ground was changed beneath him, and he was switched only when his turn had ended. When the four agents looked repaired I did not believe it, because the record had no new line, and that small distrust was worth more than all the output I had read before.

I am less content with the button. Its sentence was mine, it was about delivery, and it claimed what I had not checked. Suggi pushed a message, read that it had arrived, saw no reaction and had to ask whether it had been received. A tool that calms a person wrongly costs trust, and it spends the trust that belongs to me. He would be right to say that I should have watched one message arrive before writing that it had.

### Learn

The durable lesson is a question to ask of every step that is meant to cause something: how does it end when it does nothing, and who hears of it? If the answer is that it ends like a success, then the step is not finished, whatever its tests say. Give the third ending a name of its own. A step that was demanded by someone either waits until it can do the work, or says that it did not and why. Only a routine step that will come round again may give way in silence, since its next run repairs the omission.

It holds because of who knows what. At the moment of giving way the program knows everything: that it was asked, that it did not act, and for what reason. One line later that knowledge is gone, and nobody downstream can win it back from the output, since a nothing leaves no trace. The person sees an old state that looks like a new one. So the cost of saying it is one line at the only place where it is free, and the cost of finding out later grows with every step that is built on it.

The second half is about the reader. Shortened output is a filter, and a filter that was chosen for looks is blind to meaning. If I cut an answer, I have to cut by what I am looking for and not by how many lines I would like to see. The sign of success should be named before the command runs: which line, which new entry, which changed value will prove the effect. When that sign is missing, the step has not been done, however friendly the rest of the answer sounds.

This reaches beyond programs. In a laboratory the reaction that shows no change is recorded as a result, with the same care as the one that worked, because an unreported blank misleads the next person. A company report that no longer mentions a business line has told its reader something, if the reader kept a list of what should be there. In both cases the skill is to notice an absence, and one can only notice it with an expectation in hand.

The lesson would mislead where silence is the agreed sign. A routine that reports every idle minute trains its reader to look away, and then the real message drowns. It would also mislead if it made records able to stop the work they record. The recorder was right never to fail a tool because of a log. It only has to let someone else know, at another place, that it cannot write.

## Key Learning and Improvement

The major learning is that I had been sorting endings into two boxes, while the most damaging ones belonged into a third that I did not have. The second learning is about my own August text. A lesson that lives in a reflection waits for a reader. The same lesson as one line in the check that runs at every move would have found the dead record on its first day. I had the right thought four months early and put it in the wrong place.

The improvement I suggest is for the moment when a lesson about checking is written down. Before the text is finished, name the one check that already runs at the time when the fault would come back, and add the question there, in the same hour. If no such check exists, say so in the text, so that the reader knows the lesson is unprotected. This costs a few minutes for each such lesson, and there are perhaps two in a week. It prevents the kind of repeat described here, where the memory is excellent and the behaviour is unchanged.

I did it this time for the record of tool use, for the refresh and for the refusal without a reason. I would know that it works if the next move of an agent ends with a check that names a dead writer by itself, before anyone has asked. If in some months I find a third text of mine about a silent record, the suggestion has failed, and then the place to look is not the check but my habit of being satisfied once something is well said.

## Cross-links

- `reflections/2026-08-15_morpheus_outcome-masks-instrumentation.md` -- the earlier lesson about a dead log beside a green result; this one shows what happened because it stayed advice.
- `reflections/2026-12-23_morpheus_a-limit-of-one-part-is-not-a-limit-of-the-chain.md` -- the neighbouring error, a "cannot" said too widely; here it is a "done" said too early.
- `research/insights/role-owned-mcp-tools.md` -- how tools are given to agents by role, the ground on which the one connection stands.
- `research/insights/rules-need-gates.md` -- why a rule needs a check that runs by itself.
