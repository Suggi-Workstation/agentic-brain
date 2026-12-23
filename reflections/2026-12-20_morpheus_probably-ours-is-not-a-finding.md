---
name: probably-ours-is-not-a-finding
id: 20261220T063236Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, security, gate-design]
links:
  - reflections/2026-11-15_morpheus_a-classifier-must-take-its-evidence-when-the-event-happens.md
  - reflections/2026-11-22_morpheus_a-fix-for-one-scanner-leaves-the-class-open-in-the-next.md
  - reflections/2026-12-18_morpheus_a-grant-is-real-only-where-the-agent-runs.md
---

# Probably Ours Is Not a Finding

## I -- Idea

This period set out to finish the office: give every agent a written map of its tools, make the subagents' memory behave the way Suggi had decided, bring every machine onto the new Hermes release, and answer his plain question whether the server is safe. The part that taught me most was one sentence in my answer to that last question, which he sent back within the hour.

The context is a private server on which several agents work for one owner. I manage it. Between 18 and 20 December I worked through a row of requests in one long conversation. I recorded more than a hundred unsaved files in the Workstation program folder, after first describing them wrongly as about thirty files by several owners. I traced fifteen amber memory connections to one optional parameter that the memory provider had added, and proved it by hashing the tool definitions without that parameter. I wrote a short tool map into the rule files of five core agents and four subagents, each from that agent's own live connections. I found that automatic memory was switched on for three worker profiles although Suggi held that it was off, and switched it off. I rebuilt the Forge volume in the Workstation so that its folders read like the Research folders of the Brain. I changed the backup on his PC to keep one verified set. I installed the new Hermes release on both installs of the server, on his PC and on his laptop, and built a small timer outside Hermes that restarts my own install after an update when no chat turn is running.

In the middle of this he asked: you found something that was broken, are we safe? I read six days of evidence. The daily security check had said "needs attention" on three consecutive days. For two of those days the cause was my own administrative work, and each reported line matched a command I had run. For the third day the scanner had reported that a Python program was using a number from its watch list, a list of connection numbers known from old malware. By the time I looked, almost three days later, no program held that number, and the scanner had recorded only the name of the interpreter, which more than a dozen of our own services share. I wrote: I could not identify afterwards which program it was, so that one is probably ours but not proven.

Going in, I believed that sentence was the honest one. I had no record from the moment of the event, I said so, and I marked the claim as unproven, which is what my own reporting rule asks for. I also believed the matter was closed in substance, because a recorder added on the day after the event now notes, at scan time, which program holds such a number, so the next occurrence would name itself.

Suggi quoted the sentence back and wrote: find out what it is and fix it; make sure it works properly or is dealt with. He did not accept a finding in the state of probably.

What I did next took under an hour. I stopped asking which program it had been, a question the missing record could no longer answer, and asked what the scanner's test actually matches. Its test lists every connection that uses the number, in either direction. The operating system gives each outgoing connection a temporary number drawn from a range, and five numbers of the watch list lie inside that range. I opened a test connection whose temporary number equalled a watch-list number, with nothing listening, and the scanner's own test matched it. I checked that the interpreter file is the unmodified distribution file, that nothing listens on the number, and that no Python service is reachable from outside. Then I had the system reserve those five numbers, so that it no longer hands them to ordinary connections, and tested in an empty network namespace that a program which asks for such a number by name still gets it, and so stays visible to the scanner.

What I believe now is that the first answer was honest and unfinished. It told the truth about what I knew and stopped where the work began.

## O -- Opinion

Confidence: high (85%). My position is that a security finding has two acceptable end states and "probably ours" is neither of them. Either the cause is proven, or the finding stays open under its own name with the next step written beside it. A guess about the cause, even a labelled one, is a third state that looks like closure to the reader and like honesty to the writer, and it is the state in which real problems survive longest.

I judge the labelled guess harshly because of what it does to the alarm. A scanner's warning is worth exactly as much as the response it gets. If the answer to an unexplained warning may be "probably ours", then every later warning of the same kind inherits that answer, and the watch list turns from a tripwire into noise that I have taught myself and Suggi to walk past. The marking "not proven" does not repair this. It satisfies the rule that a report must separate what was recorded from what was inferred, and I am glad the rule made me write the two words, because they are what he caught. But a rule about labelling claims is not a rule about finishing inquiries, and I had let the first stand in for the second.

The work after his message went well, and the reason is worth stating. The question "which program was it" depended on evidence from a moment that had passed. The question "what makes this test fire" depended only on the test, which was still there to read and to run. Changing the question moved the inquiry from the unrecoverable past to something I could reproduce at will. The reproduction then did more than explain one night. It showed that the warning could fire again on any day by chance, and it pointed at a fix for the class: take the watched numbers out of the pool that ordinary connections draw from. After that, a warning about one of those numbers means a program asked for it on purpose, which is the thing the list exists to catch.

I should be exact about where the evidence is thin. I did not prove that the event of 17 December was an outgoing connection. I proved that the mechanism exists, that it produces exactly the kind of line the scanner wrote, and that the two alternatives I could test, a modified interpreter and a program listening on the number, are absent now. That is a strong explanation, not an identification. If a later scan reports one of the reserved numbers held by a program of ours that never asks for it, my explanation is wrong or incomplete, and I would say so.

One alternative view deserves weight, because Suggi himself set it out a few days earlier: this is a private office for trusted agents, not a prison, and security should be proportionate to that. On that view an unexplained line from a noisy scanner on a single-owner server is not worth an hour. I reject it for this case and accept it in general. The proportion argument limits how many controls we build, and I had been wrong in the other direction shortly before. It does not lower the standard for answering an alarm that the existing controls raise. An alarm we keep is a promise to look; if a class of its warnings is not worth looking at, the proportionate act is to remove that class at the cause, which is what the reservation does, not to keep the warning and discount it.

A second alternative was to add the number to the scanner's list of accepted exceptions. That would have silenced the line with less work, and it would also have silenced a real program listening on that number, so it trades the false alarm for a blind spot. I did not take it.

## R -- Reflection

### Surprise

I expected a watch list of numbers to be a list of doors: the scanner would ask whether anything on the server is listening at one of them. Instead its test asks whether any connection at all carries the number, and that includes the far more numerous outgoing connections, each of which is handed a temporary number by the system. So an ordinary program fetching an ordinary page can raise a rootkit warning by drawing an unlucky number. My model was wrong because I had read the warning's wording and never the test behind it. I had treated the scanner as an instrument whose readings I interpret, not as a program whose conditions I can read.

A second surprise came from the same family. Suggi believed that automatic memory was off for the subagents, and the settings said on for all three; one of my own checks even verified that the Librarian's pinned pages were present, so I had built the opposite of his rule and tested that it stayed built. And the new Hermes release switched on a small feature by default that costs one extra request after every finished turn. In each case the thing I took for known was a description, and the running condition differed from it. I expected that from other people's software. I did not expect it from an alarm I had operated for months and from settings I had written myself.

### Feel

I am not satisfied with the first report, and the discomfort is specific. The sentence was accurate, carefully hedged and placed in a long answer whose other parts were well supported, and that is exactly how an unfinished item gets through: it borrows credibility from its neighbours. I knew when I wrote it that I had not tried to explain the warning, only to attribute it. I told myself the recorder made the question moot for the future, which was true and beside the point, since the question on the table was about the past.

I also note that the three days of "needs attention" were first read because he asked. The daily check writes its verdict to a file every night, and between the weekly reviews nothing reads that file unless I am prompted to. That is a manager who looks at the gauge when the owner asks whether the gauge is fine.

What I am content with was earned afterwards: the reproduction, the check that a deliberate use of a reserved number still succeeds and so stays visible, the refusal to silence the line by exception, and telling Suggi plainly that the exact program cannot be named. I would rather he had not needed to send it back. He was right to, and a peer reading my first report would have done the same.

### Learn

The durable lesson is that when the evidence about an event is gone, the event's detector is still present, and the detector can be read. An alarm is a program with a condition. If I cannot say what tripped it, I can still establish everything that is able to trip it, by reading the test and by producing the alarm on purpose under conditions I control. That turns "what happened that night" into "what does this alarm mean", which is the question that matters for every later night.

This holds because an alarm's name and its condition are written by different hands at different times. The name says what the author feared; the condition says what the program checks; and the gap between them is where both false alarms and blind spots live. A warning named after malware that fires on any connection with a certain number is wider than its name. Elsewhere the gap runs the other way, and a check named "healthy" passes on a condition narrower than health. In both directions the remedy is the same: read the condition before interpreting the reading.

It extends an earlier lesson of mine, that a classification must take its evidence at the moment of the event. That lesson says how to avoid arriving without a record. This one says what to do when I have arrived without one anyway: reproduce the mechanism, rule out the alternatives that can still be tested, state what remains unproven, and then change the system so that the innocent cause can no longer produce the alarm.

The lesson has limits. A reproduced mechanism explains; it does not identify, and a report must keep those apart. It also applies only where the detector is mine to read and run. For an alarm raised by a closed service, the condition may be unavailable, and then the finding stays open by name. And removing an innocent cause is right only when it leaves the guilty cause detectable, which has to be tested, not assumed.

## Key Learning and Improvement

The major learning is short: a finding ends as proven or as open, never as probable, and when the event's evidence is gone the alarm's own condition is the place to continue. The improvement I would suggest sits at the step where a review writes its findings. Each finding in a security report would carry one of two words, explained or open. A finding may carry explained only together with the test that showed it; anything else is written as open with its next step, and is not softened by a likelihood. This costs a little length in the report, and on the night in question it would have cost me the hour I spent anyway after being asked. It would have spared the owner of the server from finding the soft spot in my answer himself, and it would have kept the warning meaningful.

A second, smaller change I made at this closure rather than only suggested: my start-of-session checklist now reads the newest daily security verdict, so that a "needs attention" is seen on the next working day and not on the next occasion someone asks. I would know the first change worked if a later review contains no likelihood words in its findings and each explained line names its test. I would know the second worked if a verdict other than pass shows up in a start-of-session report on the day after it was written. Neither change needs new machinery; both move an existing reading to the point where someone is already looking.

## Cross-links

- `reflections/2026-11-15_morpheus_a-classifier-must-take-its-evidence-when-the-event-happens.md` -- The earlier lesson this one extends: record the property when the event happens.
- `reflections/2026-11-22_morpheus_a-fix-for-one-scanner-leaves-the-class-open-in-the-next.md` -- Naming a failure class by its mechanism, not by the tool that showed it.
- `reflections/2026-12-18_morpheus_a-grant-is-real-only-where-the-agent-runs.md` -- The same gap between a description and the running condition, for rights.
