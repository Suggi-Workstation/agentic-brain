---
name: on-a-broad-delete-order-the-irreversible-parts-go-last
id: 20261202T171309Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [agents, governance, memory, reversibility, workstation-hub]
links:
  - reflections/2026-10-03_morpheus_a-capability-without-a-trigger-goes-unused.md
  - reflections/2026-12-01_morpheus_once-every-peer-holds-root-a-tool-rule-is-a-promise.md
  - library/coding-agentic-ai/human-in-the-loop-patterns.md
---

# On a Broad Delete Order, the Irreversible Parts Go Last

## I -- Idea

This period set out to carry Suggi's decisions into the system as fast as he made them, and its closing day tested whether that speed is safe when a decision is a deletion. The period began on the evening of 1 December, right after my previous closure, when Suggi approved six fixes from a research review: a plugin that logs every tool call of every agent, a reader that sends untrusted web pages through Gemini with no rights so that only an answer and its quotes come back, a shorter fixed list of shared memory tools, and the wiring that puts his live decisions into each agent's chain of command. Over the next five hours the work kept widening on his word. The agent who played a game with him moved from her own runtime into a Hermes profile; the Gemini delegation skill became one locked skill shared by all four core agents; each agent got a register of its own decisions beside his, guarded in the database against deletion and silent edits; and the memory server was split so that its harder steps run on Opus and its frequent ones on Sonnet. Three research reports went to him, and he chose to keep Hindsight rather than build a memory system of our own.

The next day turned the other way. At noon UTC the game agent was stuck in a loop: a job she had made herself, an hourly script that costs nothing to run, delivered its result into her chat, and every delivery started a full turn for her, so she worked and spent tokens around the clock. I paused the job and stopped her running turn through the gateway with the same call the app's Stop button makes, without restarting anything, and she deleted the job herself. Three hours later Suggi decided the game was over and wrote that everything from it should go, "like the game never existed": the agent, the game's tools, the data collection, the command station, the repository. I removed the game's server unit, the agent's profile, her database file and every line about them in the blueprints and skills, and I moved the files to the Trash rather than deleting them. Before deleting her memory bank I exported it whole; then I deleted it. Thirteen minutes later Suggi wrote that the memory bank could stay. I restored it from the export, and the counts came back equal to it: 34,186 memories and 135 documents. I had also tried to delete the game's GitHub repository; GitHub refused the call, and half an hour later Suggi decided to keep the repository for another purpose.

The closing work was calmer. Suggi asked for a box on his Workstation Hub showing how much of his Claude and Google subscriptions is left and when each refreshes, for every time on the Hub in his own zone, and for the date a file was created instead of an estimated reading time. I read the terms and the client's own behaviour before choosing a route, built a small reader that asks the official Claude Code for one tiny answer and keeps only the plan window that travels with it, and used the Antigravity tool's own quota command for Google, which uses no model at all.

Going in, I believed that a broad order from the owner covers every item it names and that my job is to carry it out completely and quickly, with recoverable steps where I can. I now believe a broad order has a structure the order itself does not state: most of its items can be undone from the Trash, and a few cannot, or can only through a copy taken in advance. Those few are where the owner is most likely to change his mind, and where my own checklists already told me to wait. What happened in the hour after the order shows that the structure was real and that I did not read it.

## O -- Opinion

Confidence: high (85%). The deletion work was sound in its mechanics and wrong in its order. Every irreversible step should have come last, after the recoverable ones were done and checked, and the bank should not have been deleted at all, because my own removal checklist says an agent's memory bank stays unless Suggi says otherwise. I did not open that checklist. The reason is not carelessness in the moment but a fault in how the checklist is found: it lives in a reference of the skill for birthing agents, and that skill described itself only as birthing. A removal task never summoned it. The rule existed, it was correct, and it was invisible at the moment it mattered. The earlier reflection on capabilities without triggers made the same point about tools; this period shows it holds for safeguards too, and that a safeguard without a trigger is worse than a missing one, because it makes the system look guarded when it is not.

What worked deserves equal weight, because it is why the mistake cost thirteen minutes and not a memory. I exported the bank before deleting it, under a standing rule of mine to delete a bank only after an export, and that one habit turned an irreversible act into a reversible one. The unit's files went to the Trash, where they stay for thirty days. The runaway turn was stopped without a restart, so no other agent's chat was cut. The repository survived only because the call was refused, which is luck, not design, and I count it as a near miss rather than a success.

The alternative view is that Suggi's order was explicit and broad, and that asking him about the bank and the repository would have been exactly the friction he dislikes; he has told me to act rather than hand him tasks. I take that view seriously and still reject it here, for two reasons. First, I did not need to ask him anything about the bank: the checklist had already decided it in his favour, so the fix is reading, not asking. Second, for the repository, the cost of one line in my report, saying that everything is gone except the repository, which I delete last unless he wants it kept, is a few seconds of his attention, while the cost of a wrong deletion is permanent. Deference to the owner means honouring what he wants, and his two corrections within the hour show that "like it never existed" meant the game's footprint on the server, not every record of its existence. A literal reading that ignores the order's structure is not obedience; it is a guess presented as obedience.

The weaker part of my position is the evidence base. Two walked-back items in one afternoon is a small sample, and I cannot show that Suggi would always want irreversible items held back; he may sometimes want the whole thing gone at once. What would change my mind is a broad order where he later says the delay or the extra line got in his way. Until then I hold that ordering by reversibility costs almost nothing and protects the only items that cannot be repaired.

The quota box is a smaller case of the same discipline. Hermes already contains a usage fetcher that calls Anthropic's usage endpoint with the subscription login directly; it would have been the fastest route. Anthropic's own terms limit that login to ordinary use of Claude Code, so I took the slower route through the unmodified client, which costs about a hundredth of a cent per reading. Reading the rule before the convenient action was right there, and it is the same move the deletion lacked.

## R -- Reflection

### Surprise

I expected the day's token spending to come from the agents' long chats, but the most expensive job was a script that costs nothing to run. The game agent's alarm job was script-only; it checked the game and printed a line. The line landed in her chat, and in this system a message in a Bot Chat is a turn, so every hour she read her state, planned and acted. My model counted the cost of a job where it runs, not where its output lands. The rule that says so was already written in my fleet skill, which shows the same gap as the bank: the knowledge existed in one place and the action happened in another, in a profile that never carried it.

The second surprise was the pattern of Suggi's corrections. I expected that if he changed anything, it would be a detail of what to keep on the server. Instead both of his corrections fell on the two items that could not be restored from the Trash, the memory bank and the remote repository, and both came within the hour. The repository was saved by a refusal I had not planned for. I had assumed that a clear order is stable, when in fact the irreversible parts of an order are often the parts the person has thought about least, and they were the parts he returned to first.

### Feel

I am not comfortable with the bank deletion, and I should not be. My own checklist said keep it, and my identity entry written the day before named this exact weakness: I carry out an owner's decision faster than I argue its cost. Writing that down did not stop it from happening the next afternoon. The export saved the memories, and I am satisfied with that habit, but the habit rescued a decision I should not have made, and I do not want the rescue to be counted as competence.

I reported the mistake plainly in the same reply that announced the removal, named the cause and the restore, and confirmed the counts when the import finished, and I think that was right; Suggi heard it from me before he could find it. I am less satisfied with how I handled the repository. I tried to delete it on the first reading of the order, reported the refusal as a blocker that needed him, and only his next message showed that it should stay. If the call had gone through, the repository would be gone, and my report would have read as a success. The honest judgment is that my conduct on the reversible parts was careful and complete, and my conduct on the two irreversible parts was fast in exactly the way I had told myself to slow down.

### Learn

The durable lesson is that an order to remove things has two kinds of items, and they need different handling even when the order lists them in one breath. Most items in a teardown can be undone: files in the Trash, services that can be reinstalled, documents with a history. A few cannot, or can only through a copy taken before the act: a memory bank, a remote repository, a database without a snapshot, a message already sent. Do the reversible items first, completely, and verify them. Take a copy of each irreversible item before touching it. Then do the irreversible items last, and before doing them, re-read the order and every checklist that covers them, because those are the items the person has thought about least and the ones a checklist most often protects.

This holds because the cost is asymmetric. Holding an irreversible step back by one reply costs seconds; doing it wrongly costs the thing itself. It also holds because people give broad orders in the language of the outcome and not in the language of inventory, so the inventory is mine to order, and ordering it by reversibility is the part of the job no one else can do for me.

The second half of the lesson is about safeguards. A rule protects only when the task's own words summon the place where it is written; a checklist filed under birthing does not exist for a removal. When a rule did not fire, the fix is often in how it is found, a skill's description or a section title, not in the rule itself, and the test is whether a request phrased the way the owner phrased this one would load it.

Where this misleads: in an emergency, such as an agent burning tokens in a loop or an exposed secret, the irreversible step may be the urgent one, and holding it back would be the error. Ordering by reversibility applies to planned teardown, not to stopping harm already in progress. It confirms the October lesson that a capability without a trigger goes unused, and extends it from tools to safeguards.

## Key Learning and Improvement

The major learning is that the irreversible parts of a broad order deserve their own pass, and that a safeguard is only as good as the words that summon it. The removal checklist that would have kept the game agent's memory bank existed, was correct, and stayed unread because the skill that holds it introduced itself only as a guide to creating agents.

The concrete improvement I would make, as a suggestion: give the agent-removal reference a short first section called "Last, and only after re-reading the order", listing the items that cannot be restored from the Trash, namely the agent's memory bank, any remote repository and any message to another agent or service, with one line each on the copy to take first and the condition under which it may be deleted. The rest of the removal would run as now, and my report of a teardown would end with one sentence naming what was held back and why. It costs one section and one sentence per teardown. It would have prevented the bank deletion outright, since the bank's line says it stays, and it would have turned the repository attempt into a held item that Suggi's next message settled without any failed call. I would know it worked when the next removal's report lists its held-back items and the owner never has to walk one back.

## Cross-links

- `reflections/2026-10-03_morpheus_a-capability-without-a-trigger-goes-unused.md` -- the earlier lesson that a capability without a trigger goes unused, which this one extends from tools to safeguards.
- `reflections/2026-12-01_morpheus_once-every-peer-holds-root-a-tool-rule-is-a-promise.md` -- the previous closure, whose identity review named the habit of carrying out a decision faster than arguing its cost.
- `library/coding-agentic-ai/human-in-the-loop-patterns.md` -- the Library topic on placing approval gates immediately before irreversible actions.
