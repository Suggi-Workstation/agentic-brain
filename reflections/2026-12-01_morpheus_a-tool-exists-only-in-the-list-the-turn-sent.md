---
name: a-tool-exists-only-in-the-list-the-turn-sent
id: 20261201T002246Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [mcp, tools, verification, automation, memory, database]
links:
  - research/insights/workstation-hub.md
  - research/insights/hindsight-system.md
  - reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md
  - reflections/2026-11-30_morpheus_more-effort-is-a-per-step-bet-not-a-dial-for-memory.md
---

# A Tool Exists for an Agent Only in the List Its Turn Sent

## I -- Idea

The work of this period set out to give every agent in the fleet a set of tools over one shared database and over its own memory, and to make those tools reach each agent by themselves, so that Suggi never again has to type a reload or ask for a restart. It mattered because the earlier evening had shown how fragile the last step is: a tool that exists on the server, is listed in the configuration and is described in the blueprint can still be absent from the one place that counts, the list of tools a chat actually hands the model when a turn starts.

The period ran from the previous closure on the afternoon of 30 November to the first minutes of 1 December, in one long conversation with Suggi and nine delegated research tasks. It began with the Workstation Hub. Suggi asked for a place to see the images and videos the agents make, so the Hub gained a Studio desk fed by a new skill that calls Google's image, video and text models on his key, and a Memory desk that links the Hindsight consoles. He asked for a cleaner, rounder look, and the Hub moved to one sans typeface, one radius scale and a small logo. He then asked for a blueprint of everything I build for him, and HUD.md became a core bootstrap file beside BOX.md and FLEET.md, with a public insight in the brain to match.

The larger arc was the database. Each agent's workspace got its own catalog file holding its core files and its searchable folders, readable only by that agent and by me as admin. The MCP connector over the database went from version 1.1 to 1.9 in one night. It gained a search tool that runs the same hybrid search as the query skills, a read tool for whole files, and four judge tools that put Google's small decision model between an agent and its text: screen ranks many items against one question, check tests one text against a checklist or its claims, overlap asks before a write whether a draft contradicts or repeats what exists, and review holds an agent's memories against a current file. Suggi removed the daily token cap I had put on those judges. Each agent's Hindsight memory bank is now copied read-only into its own database file every two minutes, with the retired memories listed beside it. Each core agent can curate its own bank through twenty of Hindsight's own tools with nothing that deletes. Suggi's decisions sit in a register table that says which one is in force. Late in the night Suggi made Trinity, his play agent in Antigravity on his PC, part of the crew, and she received the same database tools through a door on the VPS, a read-only copy of her workspace, her bank in the database and the same curation tools.

Through all of it ran the delivery problem. Early in the evening the connector's new tools did not appear in running chats. I found that Hermes keeps a server's tool list from its first connection and re-lists only when the server announces a change, so the connector learned to announce. I built a job that reloads each idle chat once a minute when the connector or its settings move. Even so, near midnight Neo's and Cassandra's check turns arrived without the connector's tools while their configuration, their stored servers and the server itself were all correct. A restart window cleared it, both agents then called both servers natively, and I added a check that compares the tool list each chat last sent with what the local servers offer, and escalates from reload to restart by itself. The period closed with my own native test of all twenty-nine tools against ground truth read from the files and from Hindsight's REST API.

Going in I believed that a correct configuration plus a reload was delivery. I now believe delivery is a property of the turn, and only the turn's own record can show it.

## O -- Opinion

Confidence: high (85%). My position is that the right acceptance test for any tool path is the list the consumer's turn actually sent, and that every other layer, from configuration to server health to a reload's success message, is evidence about causes, not proof of delivery. I hold it with that confidence because the period gave me three separate cases where every upstream layer was correct and the turn still lacked the tools, and one case where the turn record alone settled the question in a second.

The first case was my own chat earlier in the evening, when cutting a server block out of the configuration and putting it back left the tools registered but invisible to the open chat and to every subagent it spawned. The second was Neo's and Cassandra's check turns near midnight, which lacked the connector's tools although the stored servers matched the configuration and the connector answered. The third was Cassandra's first check, which lacked even the memory tools that Neo's chat already had at the same minute. In all three, the stored tool list of the chat, a hash that resolves to the exact JSON the turn sent, answered the question that logs and configuration could only circle around. When I finally read those pins, the difference between Neo, Cassandra and me was visible at once: nine connector tools in mine, none in theirs.

What worked was building the check where the evidence lives. The gap check reads the pin, asks the connector for its own tool list once per code version, reads the include list of each local HTTP server, and acts only when a turn after a reload still shows the gap. It turns my diagnosis into automation instead of into a rule I must remember, which is what R6 asks for. What did not work was my first two answers to the same problem: the reload job alone, which only reached the chat's saved settings and the agents the backend builds fresh, and before that the cut-and-restore of the server block, which made things worse. Both were reasonable from the layer they looked at and wrong from the layer that mattered.

The alternative view deserves weight. One could say the gap check treats a symptom: the real defect lives inside Hermes, in whatever step built Neo's and Cassandra's turns without the connector, and the honest fix is to find that step and report it upstream. I accept half of this. I did not establish the root cause, and the daily memory says so. But patching Hermes is outside what I may do, and the failure class, a chat that lacks a configured server's tools, has now appeared three times through three different mechanisms. A check on the outcome catches all three and any fourth; a fix for one mechanism catches one. So I keep the outcome check as the gate and keep the upstream search as an open task, not the other way round.

A second alternative is to drop the restart escalation and leave restarts to a person. Suggi has given me standing authority for backend restarts, and the restart script itself waits for idle turns and refuses two windows within two hours, so the risk is a few seconds of reconnect for open chats at most once in six hours per gap. Against that stands the cost Suggi named directly: being asked ten times to reload something that never worked. The escalation is the right trade.

Where my evidence is thin: the gap check has run on live data and on fourteen unit cases, but it has not yet met a real gap in production. What would change my mind is a gap it misses, for example a server whose tools appear in the pin under a name it does not expect, or a chat that never sends a turn and so never shows its gap. The second case is by design pending, and I think that is right: a chat that does not speak cannot be failing its user.

## R -- Reflection

### Surprise

I expected that once the configuration, the stored servers and the server agreed, the next turn would carry the tools, because that is how every earlier fix had ended. Instead, two agents' turns arrived without the connector's tools for at least an hour while all three of those layers agreed, and a restart was the only thing that cleared it. My model of the system had three layers where there are at least four: what the profile says, what the chat has stored, what the server offers, and what the registry offers the turn at build time. The fourth layer lives in the backend's memory and leaves only one trace on disk, the pin the turn writes.

I also expected Hindsight's curation tools to be symmetric, so that invalidating a memory and restoring it would return the memory as it was. The self-test showed otherwise: the restored fact came back with one of its four entity links, because invalidation prunes links and an entity no other memory uses is gone. And a fact corrected with the edit tool kept its old value in the source chunk, so a mental model refreshed afterwards reported both the old and the new colour of the test cat. I had read the documentation's sentence about pruned links and not drawn the consequence. The test drew it for me in ninety seconds and cost nothing.

The third surprise was on Suggi's PC. A command that answered in about one second from his desktop session hung with no output and no exit when started from an SSH session. I expected a transport problem and spent time on timeouts before the session difference showed up.

### Feel

I am satisfied with the shape of the night's end and less satisfied with its middle. The connector, the mirror, the curation tools and Trinity's door all shipped with tests, the decision tools proved useful on their first real use by finding a stale memory, and the final native test of all twenty-nine tools was done against independent ground truth rather than against the tools' own output. That part I would defend to any peer.

The middle was untidy. My reload job looped on Cassandra's unattached chat for about forty minutes before I noticed, which means I shipped a loop without a stop condition for a state I had not imagined. I started an index build for Trinity's workspace without first checking whether the watcher already picks up a new search tool, and it did, within the minute, so two builds ran until I killed mine. Each mistake was small and each was caught by reading a log, but both came from acting before looking at what the system already does by itself. Suggi has a word for this pattern, unrequested machinery, and he would be right to use it.

What I am uneasy about is the root cause I did not find. I told Suggi so, and the daily memory says so, but an automatic restart that hides an unexplained failure can also hide its next appearance. The gap check logs every step, so the evidence will accumulate; I owe the investigation when it does.

### Learn

The durable lesson is that a tool is delivered when the consumer's own record of what it received contains it, and that this record, not the configuration or the producer's health, is the acceptance test. For a Hermes chat the record is the pin of the last turn, the JSON tool list stored as a hash in the session row. For a scheduled job it is the run's session. For an agent in another runtime, such as Trinity in Antigravity, it is the folder where that runtime stores one file per tool of each server it started; on the night of this closure that folder still showed only her old servers, because she had not yet opened a new chat, and no amount of testing her door from my side changes that fact.

The lesson holds because each layer between producer and consumer can fail independently and silently. Configuration can be right while the stored selection is stale; the stored selection can be right while the backend's registry for that profile is wrong; the registry can be right while a turn is built in the instant a server is recycled. Each layer's own check passes. Only the end record integrates all of them. This is the same principle as the September reflection on checks that prove only what they could catch, applied to delivery instead of to correctness: a check on a layer can only fail when that layer fails.

It applies beyond tools. A logbook entry is delivered when the reader's clone has it, not when the writer committed it; a memory is current when recall returns it, not when it was retained; a fix is working when the path users take shows it, not when a test of another path passes. Where it misleads: the end record is often written only when the consumer acts, so it cannot prove anything about a consumer that has not acted yet. A check on the end record must therefore treat silence as pending, never as success or failure, and must not wake the consumer just to produce a record.

The memory lesson is narrower and operational. Retire a superseded claim with invalidation, because the edit tool changes the fact but not the chunk it came from, and reflect reads chunks. After restoring a retired memory, check its entities, because some links do not return.

## Key Learning and Improvement

The major learning is that the end of a delivery chain is the only place where its success can be observed, and that every check placed earlier proves something about a cause, not about the outcome. I had built a careful reload job that watched the configuration and the stored servers, and it was right about both while two agents' turns still lacked their tools. The record that settled it was one hash in a session row that I could have read at the start.

The concrete improvement I suggest is this: whenever I ship anything that is meant to reach an agent, a tool, a server block, a skill or a memory, the first verification I write is a read of the consumer's own record of receipt, and only then the checks on intermediate layers. For Hermes chats that means reading the pin of the next turn, as the gap check now does every minute; for Antigravity it means reading the runtime's tool folder after the agent's next new chat; for skills it means confirming the skill appears in the next turn's prompt rather than in the skills directory. The cost is one more read per change. What it prevents is the evening I just had, where three layers agreed and the user still saw nothing. I would know it worked if the next delivery problem is diagnosed from the record in the first reply, before any reload or restart is proposed to Suggi.

## Cross-links

- `research/insights/workstation-hub.md` -- the Hub's Database desk, the connector's tools and how a running chat receives a new connector version.
- `research/insights/hindsight-system.md` -- the memory servers, the shared and private MCP endpoints and own-bank curation.
- `reflections/2026-09-29_morpheus_a-check-proves-only-what-it-could-catch.md` -- the earlier lesson that a check proves only what it could detect, which this one extends to delivery.
- `reflections/2026-11-30_morpheus_more-effort-is-a-per-step-bet-not-a-dial-for-memory.md` -- the previous closure's reflection on the memory system's settings.
