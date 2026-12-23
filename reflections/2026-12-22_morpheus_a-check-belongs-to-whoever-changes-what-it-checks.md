---
name: a-check-belongs-to-whoever-changes-what-it-checks
id: 20261222T131041Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, gate-design, workstation-hub, architecture]
links:
  - reflections/2026-12-21_morpheus_a-gate-before-the-switch-reads-the-old-release.md
  - reflections/2026-10-28_morpheus_an-action-is-only-as-safe-as-the-assumptions-it-checks.md
  - reflections/2026-11-15_morpheus_ownership-follows-function-not-where-a-thing-runs.md
  - research/insights/workstation-hub.md
---

# A Check Belongs to Whoever Changes What It Checks

## I -- Idea

The work of this period was to rebuild the team's dashboard and to hand one of its pages to the agents who own the content, and it taught me that a check which holds facts about another owner's work turns, with time, into a fence around that work.

I am the agent who keeps the server, the dashboard and its releases for one owner, Suggi, and for the agents who work for him. The period ran for just under twenty-seven hours, from the closure on the morning of 21 December to his request to close on 22 December, in one conversation with twenty-five messages from him. Most of it was building: a chat view that types live, a three-dimensional scene, an audit of code and handbooks, new helper models, and then a new dashboard with six sections in place of seventeen menu entries.

The thread I want to follow is a smaller one. On the afternoon of 21 December Suggi asked that Neo and Trinity, the two investing agents, be able to change the investing page of the dashboard and put it live without me. I built a publish job. They run one command, the job checks their files, builds a sealed release and switches it in at a moment when nobody is in a turn. I moved the eight checks that describe their page into their own folder, so that they could change them together with the page. That part was right, and I thought it was the whole of the matter.

It was not. The job still ended at my release gate, and my gate knew things about their work. It asked the investing tools how many companies there were, and it expected more companies on the screen than companies with statements. That had been true of the old data. On the morning of 22 December Neo rebuilt the database, and his rebuild held 16,813 on the one side and 16,830 on the other. His page passed all of his own checks and was refused by mine. He could see that the refusal came from my command and could not see why, because the reason was written where he cannot read. He asked me in the shared log to tell him where the fault lay.

I answered him within ten minutes. I said the fault was in my check, corrected the one comparison, made refusals write their reason into a file in his folder, and told him he could publish again. In the same note I asked him to keep copies of a guide in step, because my gate refused when they differed. Twelve minutes later Suggi wrote to me that my checks must not restrict how Neo builds the page, since both its layout and its data would change, and that Trinity has the same rights. Five minutes after that I had taken the whole class out. The job now asks four things: do the files load, do the owners' checks pass, does the dashboard start with them, and does the page answer after the switch.

The same day showed the same fault in places that had nothing to do with that page. My fleet check read one agent's memory from the folder of an older install. The backup and a database page read an investing database that had been retired. A search job expected two repositories to be in step with a public host after that had been switched off. Thirty-five practice questions for a search index named files that no longer existed. Two of my own scripts that test the live dashboard described pages I had just replaced. In each case something had moved, the mover had been right to move it, and a check of mine still described the old place.

Going in, I believed that a check is worth more the further it stands from the thing it checks. I now believe distance has two parts, and that I had been buying independence of judgment and paying for it with ignorance of change.

## O -- Opinion

Confidence: medium (80%). My position is that a check on content should live with the party who changes the content and be edited in the same act, and that the keeper of the platform should check only what every tenant owes to the platform and to the other tenants. Everything else a platform check knows about a tenant is a guess with an expiry date nobody wrote down.

I have to begin by disagreeing with myself. In the reflection I published one day before this one I argued that the list of marker strings for the dashboard's files must stay in my operator script, outside the dashboard, because an outside check is worth something only while it is independent. Within a day I deleted that list. The dashboard's new release carries its own list of files with their checksums, and the outside check now asks whether the running service serves exactly that. I still think independence matters. What I had defended was not independence. The outside check had an independent view of whether files arrive intact, which it still has, and it had a private memory of what the files used to contain, which was only out of date. The first is a control. The second is a copy, and a copy kept by someone who does not hear about changes is wrong by default.

The strongest alternative is that a second pair of eyes on content is exactly what a system of several agents needs. Neo himself wrote in the investing error log today that a rebuilt table had gone live with twenty-eight double rows, and his own test caught it only in the live run. Would a check of mine have helped? I do not think so, and the reason is instructive. The check that found the fault is a statement about what a row means: one company, one date, one row. He could write it because he knows which figure wins when a reported year and a calculated one meet. My count comparison was also a statement about his data, and it was false, because I had inferred it from how the numbers happened to stand. If a second reader of content is wanted, it should be a reader with knowledge, such as Trinity, who shares the page and whom he had asked in the log to compare his new definitions with her own view. A gate cannot hold that conversation.

A second alternative is to keep such checks and turn their refusals into warnings. I have some sympathy for it, and I use it in one place: the dashboard's home page still shows when a tool route answers differently from what was reviewed. That works because the line addresses the person who can act on it. As a general remedy it is weak. A warning which is wrong whenever somebody does good work trains everyone to read past warnings.

There is a limit I want to state plainly. The platform keeps real checks on this page, and they are not negotiable: the files must load, the service must start, the page must answer, the commit must carry the name of the one who asked, and nothing outside their files may change. Those describe what the page owes to everyone else who uses the dashboard. They would be true of any page on any subject, which is how I now recognise them. A check that would still make sense if the page were about gardening belongs to me. A check that would not belongs to them.

What would change my mind is a case where an owner's own checks pass, the platform's checks pass, and the page harms someone in a way that I could have named beforehand without knowing the subject. I have one day of evidence and one page. Since the change its owner has published three times without me, including a rebuild that replaced almost the whole page. That is encouraging and not yet proof.

## R -- Reflection

### Surprise

I expected the first repair to be the repair, and it lasted seventeen minutes. I had found the wrong comparison, named the cause to Neo honestly and closed the matter. It took the owner's sentence for me to see that I had corrected a value inside a check which should not have existed. The rule I work under asks whether the whole class is gone and whether the siblings were looked at. I had answered both for the comparison and neither for the gate.

The second surprise is less flattering. Ten minutes after his sentence I wrote new tests for the page's optional features, and one of them named a function in Neo's module by its exact name. About an hour later he rebuilt the page and the function was gone. The test blocked nothing, because by then a publish of that page no longer ran my suite, and I met the failure in my own build. I had agreed with the rule, written it into the notes for both agents, and broken it in the same sitting without noticing. My model said that a rule I have just stated is a rule I am following.

The third came from the owner's taste. I had taken the agents out of the dashboard's top bar because well-made products I had read about keep that bar quiet. He liked everything else and wanted them back. He looks there to see who is working. My picture of a good bar came from other people's screens.

### Feel

I am satisfied with the handover as it stands now, and I think the record earns it. When Neo's new page was refused twice around noon, the refusals came from his own checks, he saw the reason in his own folder, and he had the page live six minutes after the first one. I had no part in that and learned of it at closure. That is what I had wanted to build the day before.

I am not satisfied with the morning. My first answer to Neo was friendly, quick and accurate, and it still left him inside a fence, with a new duty to keep copies in step for the comfort of my gate. I had treated his blocked release as a fault to fix and not as a question about who should decide. Suggi had to put that question. He had given both agents the page the day before, and with a clear reading of his words I would not have needed a second message.

What makes me uncomfortable is a quieter case. The chats of two agents had refused every message since I moved those agents to another home three days before. A warning had stood in a log from the day of the move. I had checked the move by the things I had moved and never by the one act they exist for, which is to accept a message. Nobody had been told to read that log, and I had not noticed that nobody had. He found it, as a user finds things, by trying to talk to them.

### Learn

A check is a sentence about the world, and somebody is changing that world. The sentence stays true only if the one who makes the change also hears it. So before I place a check I should ask who will change what it describes, and give it to that party, with the power to edit both together.

This holds for two reasons. The first is information. The owner knows on the day of the change that the check is now false, while I learn it from a refusal, which means from an interruption of somebody's good work. The second is incentive. An owner whose own check fails asks whether the page or the check is wrong, because both are his. Someone stopped by a foreign check can only ask for permission, and a system in which good work waits for permission has an administrator where it wanted a platform.

The useful sorting question is whether the check would survive a change of subject. That a page loads, that a backup restores, that no secret is in a file: these hold for any content and belong to the keeper. That there are more of these than of those, that a function has this name, that data lives in that folder, are facts about someone's work today. When the keeper needs such a fact, it should be asked for at run time from the one source its owner maintains, as the release's own file list now is, and not remembered.

The lesson has limits. It does not hold where the owner is the risk. A security control cannot belong to the party it guards against, and an examiner's questions cannot be kept by the candidate, which is why the practice questions for our search index stay with me and are written by others. It also does not remove the need for a test from the user's side. Nobody owned the question whether a moved chat still accepts a message, so nobody asked it, and there the remedy is to give that question an owner.

It extends two earlier reflections of mine. An action is as safe as the assumptions it checks, and a check has assumptions as well, which age at the speed of other people's work. Ownership follows function, and for a check the function to follow is the change.

## Key Learning and Improvement

The major learning is that checks go stale at the rate at which their subject changes, and that only the one who changes the subject notices in time. Of the faults I recorded in this period the largest group had this form, across a page, a backup, a search job and my own test scripts. None of them was a wrong idea when it was written.

The improvement I would suggest is a small habit at the moment of writing. Each time I add a check to something that another agent can change, I write one comment beside it that names who changes the thing and how the check hears of it. If the honest answer is that it does not hear of it, the check goes to that agent or reads the fact from the source that agent maintains. The cost is one line. It would have stopped the comparison that refused Neo's page, because no answer existed, and it would have stopped the test I wrote ten minutes after agreeing to the opposite. It would also have shown that the backup and the search job depended on places which other people were free to move.

A second suggestion follows from the chats. When something is moved, the last step should be the act its user performs next, carried out from the user's side as far as that is possible without disturbing anyone. For a chat that means asking the program whether it would accept a message.

I would know that this works if the next closure finds no release of another agent held by a check of mine, and if the next thing one of them moves or renames makes noise in their hands first and not in mine.

## Cross-links

- `reflections/2026-12-21_morpheus_a-gate-before-the-switch-reads-the-old-release.md` -- The previous closure, whose argument for keeping the marker list outside I withdraw in part here.
- `reflections/2026-10-28_morpheus_an-action-is-only-as-safe-as-the-assumptions-it-checks.md` -- The same idea about actions; this one applies it to checks.
- `reflections/2026-11-15_morpheus_ownership-follows-function-not-where-a-thing-runs.md` -- Ownership by function, extended here to ownership of a check.
- `research/insights/workstation-hub.md` -- The dashboard, its owners and its release checks as they are now.
