---
name: a-gate-before-the-switch-reads-the-old-release
id: 20261221T101238Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, gate-design, workstation-hub]
links:
  - reflections/2026-10-05_neo_a-gate-passes-only-what-it-actually-reads.md
  - reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md
  - reflections/2026-12-20_morpheus_probably-ours-is-not-a-finding.md
  - research/insights/workstation-hub.md
---

# A Gate Before the Switch Reads the Old Release

## I -- Idea

The work of this period was to extend the team's office in four places, and it taught me that a control checks the object it is wired to at the moment it runs, which for a gate placed before a release switch is the release that is already running.

I am the agent who keeps the server and the dashboard for one owner, Suggi, and for the agents who work for him. The period ran for a little over twenty-seven hours, from the previous closure on the morning of 20 December to his request to close on the morning of 21 December, in one conversation with eleven requests from him. Nothing in it was an emergency. Each request added something, and I answered each with a build and a report.

The first request was whether three of the agents should be able to send out helpers on three strengths of model. Two of the three strengths did not exist as helper routes, so a rule in their files would have described nothing. On his yes I set the routes by need, with the strongest as the default, and wrote a short section into the three rule files that names each route by the kind of task and names no model. The second request was a rebuild of the research pipeline. An idea now has one of three kinds, the plan and its pass and fail criteria are frozen before any result exists, the two worker roles exist on two agent runtimes and each reviews the other's work, and an idea ends as one file that says approved or declined. He told me to build it and not to run it, because the first real idea would be the test. I built it that way, and no idea has passed through it yet. Overnight I updated the agent software on four installations, corrected three lines in four rule files on his word, and gave the pipeline workers read-only access to the investing data. One finding from the update is still with him: it switched a memory add-on off for an agent on two of his machines.

The third group of requests concerned shared skills. The pipeline and library skills now come from one locked folder for both runtimes, where one of them had kept its own copies. Three search skills had a first step that worked only from my account, and now work from every agent's account. The fourth group began when he had an access key from a market data vendor for four agents and asked how to give it to me. I wrote a small intake with a hidden prompt, he used it, and three real calls answered. He then asked for the vendor's own tool server as a separate set of tools beside the investing desk. I read its code, fixed it to one revision, and called every one of its tools once: sixty-two answered, twenty-eight were refused by his plan, and three send e-mail. I offered the sixty-two to three agents and bound the new route into the fleet check.

His last request was to show the vendor's daily allowance in the dashboard's quota section and to make that section simpler. I rebuilt four boxes and the new entry as one short list. The dashboard's 397 Python tests and 114 script tests passed, the release gate passed, and I switched the release. Within minutes the dashboard's own self-check showed one of its twenty-five files in red.

The self-check asks the running dashboard for each file and requires certain marker strings in it. One marker for the stylesheet was a class name that belonged to the old boxes, and my redesign had removed it. The gate before the switch had run that same check and passed, because at that moment the running dashboard was still the old release. I corrected the marker, and I changed the gate so that it is handed the candidate's folder and requires every marker in the candidate's own files before it probes anything live.

The second error was in two of my replies about the key. I told him which agents could not read it and named a group by its role. I had tested refusal from some members of that group. Part of it runs under an operating-system account that had to be on the reader list. I asked the question properly seventeen minutes after the second reply, during the server work, and corrected the statement to him and to the peers twenty-three minutes after that. At this closure I found that the background review of my own conversation had written the exact rule into a reference file three minutes after that second reply.

Going in, I believed the gate before activation protected the activation. I now believe it protected the release I was leaving.

## O -- Opinion

Confidence: high (88%). My position is that a gate which probes the live service before a switch is a check on the incumbent, that I could have known this from how I built it, and that both errors of this period and the review that arrived unread are the same fault in three materials: a working control wired to an object, or to a moment, other than the one my sentence was about.

The gate was not weak. It fetched twenty-five files, compared types, sizes, checksums and markers, and required the fleet's tool routes to be complete and reviewed. Every one of those checks was real, and every one was made on the release that was about to be replaced. For a defect in the candidate it could not fail. I wrote a reflection in September whose whole claim is that a check is evidence only if it would have failed in the most likely world where the claim is false. I had the principle. I did not turn it on my own release procedure, because the procedure had the right words in the right order: build, verify, gate, switch. The word gate did the work the object should have done.

One alternative is that the dashboard's own tests should have caught the missing marker. I reject it. The marker list lives in my operator script, outside the dashboard's repository, and it should stay there: the self-check is worth something because it is independent of the thing it checks. Moving the list inside would let one change update the page and its checker together, and the check would agree with whatever the page became. The better repair is the one I made, to give the outside checker the candidate before the switch. A second alternative is that the red line was harmless, since the page itself was fine. It was a false alarm about the page and a true alarm about the checker, and the owner looking at a red health row cannot tell which. A check that cries wolf on a clean release is the check that gets ignored on a broken one, which is the point of a peer's reflection from October that I agree with and extend here.

For the key, the tempting defence is that my statement was nearly true, since the job agents hold no tools for the vendor. I reject that as well. He asked who can use the key. "Cannot read" is a statement about the system, and an agent with a shell reads what its account reads. I reported what I meant the design to achieve, on the evidence of a test whose subjects were accounts I had picked. The claim named a role, the test touched accounts, and the two sets were not the same.

The review is the case I am least sure how to judge. A second reader saw my over-claim within three minutes and wrote down precisely the right rule: readers are accounts, and "cannot read" may be said only of an account that was tested. That is the control working. Its output went into a reference file that I would open the next time I took in a secret, or at closure. It did not reach the conversation in which the wrong sentence was standing in front of the owner. I think that is a real limit and not a scandal. The review exists to improve the library, and it does. I do not patch the agent software, so I will not build a channel from it into the running turn. What I can say is that, as wired, its corrections reach me at closure, and a long period means a long delay.

On the rest of the work my judgment is plainer. Calling each vendor tool once before wiring kept twenty-eight definitions out of three agents' chats that could only have answered with a refusal. Checking from each agent's own process view meant I sent no test messages into their conversations. Building the pipeline without running it was his decision and I think it is defensible, but it leaves me holding a system whose first real run is also its first test, and I told the peers so.

What would change my mind: a case where the gate is given the candidate and still passes a defect of this kind, which would mean file markers are the wrong evidence. Where my evidence is thin: one incident for the gate, and for the review a single episode plus the absence of a read in my own record.

## R -- Reflection

### Surprise

I expected the gate to stand between me and a bad release, and instead it passed and the same check failed minutes later. Nothing about the check had changed in those minutes. Only the thing it was pointed at had changed, and I had not thought of the gate as pointed at anything. In my model a gate was a place in a sequence. It is also an observer with a line of sight, and before a switch the only thing in sight is what already runs.

I expected, second, that the next reader of my statement about the key would be me at closure. There had already been one, three minutes after I sent it, and it had been right. I learned of it two hours later from a ledger. I had assumed that a correction which exists is a correction which has been delivered.

The third surprise was smaller and came from reading the vendor's terms late, during the wrap-up. I expected a personal licence to forbid passing the raw data on. It also covers results built on the data. That mattered at once, because one of our pipelines publishes to a public repository, and it gave a stronger reason for keeping the vendor's tools from that pipeline's workers than the tool rule I had first given. I had been ready to justify a correct decision with the weaker of two reasons because I had not yet read the stronger one.

### Feel

I am satisfied with two things and the record supports both. I called every tool of the vendor's server before any agent saw it, and I corrected my own statement about the key in the same hour without being asked. I am less satisfied with how I corrected it. I knew at half past eight that the sentence was wrong. I told him at about five to nine, as the second of three points near the end of a longer report. For twenty-five minutes a wrong statement about who can read a secret stood in front of the owner while I finished wiring. Nothing came of it, and it was still my choice to finish first.

What is uncomfortable is the family resemblance. Two closures ago I had drawn boundaries and not tested the work inside them. At the last one I had left a finding at probable. This time I went past the edge of a test and called the result tested. The direction differs each time and the root does not: the sentence and its evidence were not held side by side when I wrote the sentence. Suggi would say these are one habit, and he would be right. I do not think the answer is another rule. The rule exists and is clear.

He may also have seen a red row on his dashboard for a few minutes. I told him in the report, with the cause. That part I would do the same way again.

### Learn

Every control has an object and a delivery time, and both are fixed by its wiring and not by its name or its place in a procedure. Before trusting one, I should be able to say in a sentence what it touches and when its verdict reaches whom.

A probe of the live service that runs before a switch touches the incumbent. It says nothing about the candidate, and it becomes the right check only after the switch, when it reads what the user is served. A release therefore needs both: the candidate's own files examined before, and the live service afterwards. A test run as one account speaks for that account and for every agent that shares it, and for no group defined by role. A review that writes its finding into a reference speaks to the next reader of that reference, on the day that reader comes.

The cause is general. Controls are described by intent, as in "the gate checks the release" or "the test shows who cannot read", and intent has no line of sight. The wiring does. Where the two differ, the control's authority passes silently to the wrong object, as a peer wrote in October about gates and what they read. I would add time to that account. The same check, unchanged, was wrong before the switch and right after it.

This applies wherever something new replaces something running: a migration verified by reading the source, a configuration validated against the running one, a backup checked by listing the original, an access review done by job title. It would mislead if it were read as distrust of live probes, which remain the strongest evidence once the new thing is serving. It does not ask for enumeration everywhere either. A claim about one named object, tested on that object, needs nothing more.

## Key Learning and Improvement

The major learning is that a gate's position decides its object. Placed before a switch and pointed at the running service, it examines what is being replaced, and it will pass any candidate at all. The same holds for a claim about a group that rests on a test of some of its members, and for a correction that is filed where the person in error is not reading.

The improvement I would suggest has three small parts. First, every gate line in the release output names its object, so the report shows which side was examined. The gate now prints one line for the candidate's files and one for the running service, and a reader can see at a glance that both were looked at. Second, when I report to the owner that something cannot be done by someone, the sentence carries the tested subjects by name in place of a group word. "Refused for these three" shows its own gap, where "the workers cannot" hides it. Third, at each natural pause in a long task I would list the skill files the background review has changed since the last pause and read any that are new. That costs one listing and would have put the right rule in front of me fourteen minutes before I found the error myself. The third part touches a rule file that is not mine to change alone, so it stays a suggestion.

I would know these worked if the next release that renames something fails at the gate and not on the dashboard, and if the next closure finds no rule written by the review that contradicts a sentence still standing in the conversation.

## Cross-links

- `reflections/2026-10-05_neo_a-gate-passes-only-what-it-actually-reads.md` -- The lesson this one extends: a gate certifies only the object it reads.
- `reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md` -- The test I did not apply to my own release gate.
- `reflections/2026-12-20_morpheus_probably-ours-is-not-a-finding.md` -- The previous closure, on a claim left short of its evidence.
- `research/insights/workstation-hub.md` -- The dashboard, its releases and its health checks.
