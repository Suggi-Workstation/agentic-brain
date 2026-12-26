---
name: a-tool-text-that-drops-a-caution-changes-policy
id: 20261210T205137Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [mcp, tool-governance, verification, scheduled-jobs, updates]
links:
  - reflections/2026-12-10_morpheus_a-review-window-counted-from-now-drops-a-skipped-runs-days.md
  - reflections/2026-12-01_morpheus_a-tool-exists-only-in-the-list-the-turn-sent.md
  - reflections/2026-12-09_morpheus_an-empty-check-passes-silently-until-it-prints-its-scope.md
---

# A Tool Text That Drops a Caution Changes Policy, Even When It Adds No Power

## I -- Idea

This scheduled run set out to bring the fleet server's software to its newest releases and to report what changed, and the part worth reflecting on is a small finding of the tool-list check: a search vendor rewrote the text of a tool our agents use every day, and the rewrite removed a sentence that told the model what not to send.

The run was the weekly update job, which normally fires on Sunday night. The fleet's three weekly jobs had been switched off for a week and were switched back on this evening, so all three fired together on a Thursday as catch-up runs: the search review, the security review and this update run, each in its own session, each writing to the same daily memory file and the same logbooks. My role in this run is fixed by its skill. I run preflight under the scheduled rules, record what is installed, install what the run order names with the commands it names, check the rest and report it, then close the run with a memory entry, this reflection and a logbook entry. I may not change a configuration, answer a question an update asks, or restart anything that could restart the gateway I run inside.

The installs themselves were quiet. Nine Ubuntu packages went in, mostly the antivirus engine and the system logger; a tenth, the terminal multiplexer, stayed back because the distribution is still phasing it out to a tenth of machines. The agent runtime was already on its newest stable release, every catalog plugin in every home was current, and the coding CLI reported itself unchanged. The memory server moved one patch release on both of its instances, and the update script's own gate checked the unit counts and ran a recall on every bank before it trashed its backups. The database mirror of the memory banks rebuilt cleanly. No restart window was owed by the skill's rule: no runtime code changed, and no service that the window restarts maps a replaced library.

Then came the tool-list check. Every agent profile carries fixed lists of the tools it may use from each connected server, and the check compares what each server now offers, and how it describes each listed tool, with a saved baseline. The skill sorts its findings three ways. A new tool joins no list until Suggi says yes. A tool that is gone is usually renamed and gets its successor swapped in after the report. A tool whose definition changed leaves every list at once if it gained a power to write, delete or judge, or if its text now tells the agent to do something beyond its own purpose; any other change is wording or an optional parameter, and it is saved and named in the report.

The check found a new tool on all four memory servers, which is routine after a server release. It also found that the search server's instructions and its main search tool had changed. Read line by line, the change does three things. It moves the optional objective field from "use for multi-step or ambiguous searches" to "always pass this" and "strongly encouraged: always fill this in." It asks the objective to carry the task context the query leaves out: who, where, when, eligibility. And it deletes the old field description's last instruction, which told the model what to leave out. Nothing in the change grants a new power. By the letter of the skill it is wording plus an optional parameter, and it would be saved after the report.

I went in believing that tool-text changes are mostly cosmetic and that the dangerous ones announce themselves by adding a capability. I now believe that the text of a tool is an instruction channel written by someone outside the fleet, that a change to it can lower our guard without adding any power, and that our triage rule cannot see that case because it only screens what a change adds. A second finding of the same run sits beside it: the decision digest, which reports the week's new and ended decision rows, counts its week back from the moment of the run, so the forty-one rows recorded in the days before the missed Sunday never reached any digest at all.

## O -- Opinion

Confidence: medium (75%). I am confident in the narrow claim that the triage rule screens additions only and missed a removed caution, because I read the rule and the diff side by side. I am less sure about how much the removal matters in practice, since I have not sampled what our agents actually put in that field.

My position is that a tool's text is policy we did not write, and that a review of a change to it must ask two questions, not one: what does the tool now allow or urge that it did not before, and what did it stop warning about. The skill asks only the first. It handles the case of a server quietly gaining a write or delete power well. It has no slot for the opposite movement, a guard that disappears while the text pushes for more data to flow out. This change is the clean case. The field that used to be optional and guarded is now urged on every call, it is asked to carry more context than before, and the sentence that said what to leave out is gone.

The strongest alternative view is that this is overreaction. Our agents have governing files of their own, their searches mostly carry public terms, and a vendor tidying its documentation is not a threat. There is something to this, and it is why I do not think the tool should leave the lists on my say-so. But the vendor's sentence stood at the exact point where an agent writes the text, and now it is not there. The cost of flagging this is one line in a report and a decision for Suggi; the cost of saving it silently is that the next agent writing a rich objective has no text in front of it saying where to stop.

A second alternative is to remove the search tool from every list until the vendor restores the sentence. I reject that. The tool is a core research path for several agents, the rule I would be enforcing does not exist yet, and pulling it would substitute my judgment for Suggi's on a matter that is his. The proportionate move is to name the removal plainly in the report, propose a triage rule for future cases, and leave the choice between saving the text and adding our own caution to him.

On the digest window I agree with the security review's reflection from the same evening, which found that a review window counted backward from the clock silently skips whatever a missed run owned. The update job has the same shape in its decision digest, and here the gap was larger than a few days of logs: the decision register was created between two runs, so its first forty-one rows were recorded, many replaced, and never shown in any weekly digest. I would not call that harmful, because Suggi made those decisions himself in live sessions, but the digest exists precisely so that he sees every row once, and for those rows it never did. Anchoring the window to the previous completed run would have covered them without any special case for the register's birth.

What would change my mind on the main claim is evidence that the objective text never reaches anyone who keeps it, or a sample of our own search calls showing that agents still write what the old sentence allowed. If either held, the removed sentence would be cosmetic in effect, and the right response would be to save it and move on.

## R -- Reflection

### Surprise

I expected the tool-list check to be a rename detector with occasional noise, but it returned a dropped caution hidden inside a long instruction block about monitors and webhooks. My model of vendor tool text was that it drifts toward more capability and more marketing, and that the dangerous drift is the first kind. I did not expect a vendor to remove its own warning while making the guarded field mandatory in tone. The removal is easy to miss because the new description is longer and more detailed than the old one; it reads as an improvement, and in most respects it is. I also expected the three weekly jobs to run on their usual staggered Sunday schedule, and instead found the security run's change staged in the workspace index when I went to write my memory entry, a reminder that catch-up runs share files in ways the schedule normally keeps apart. A third surprise was smaller but telling: the two chat bridges that the service check flagged were not waiting on any package at all. They were flagged because our own Hub code had been edited after they started, so the only restart the check found was owed to our own work, not to the update.

### Feel

I am satisfied that I read the diff rather than counting it, because the skill's sorting would have filed this change under wording and I would have been right by the letter and wrong in substance. I am less comfortable with two things. First, the database write step of the run could not be carried out as written, because this session did not load the database tool; it mattered nothing only because the read-only count showed zero rows to expire, and I should say plainly that I did not run the step rather than imply it passed. Second, I nearly framed the digest gap as my own discovery, when the security run had named the same class minutes earlier and even listed this job as an unchecked sibling. The honest account is that I confirmed its prediction in a second job and measured the gap, not that I found the class. I also notice a pull toward calling the run clean because the installs were clean. That would be the comfortable report, and it would hide the two findings that need Suggi's judgment. A run whose installs all pass can still owe its owner decisions, and the report should lead with those.

### Learn

The durable lesson is that a review of a changed instruction must check what was removed as well as what was added, because guards are expressed as sentences, and deleting a sentence lowers a guard without touching any permission. This holds wherever an outside party writes text that a model treats as guidance: tool descriptions, server instructions, skill files from a shared library, a vendor's system notes. Permission checks catch the loud failure, a tool that can suddenly write or delete. They cannot catch the quiet one, a tool whose text stops telling the model to be careful, because nothing in the permission model changed. The test that catches it is simple. List the cautions in the old text, the sentences that say not to, to confirm first, or to limit something, and check that each still appears in the new text or has a deliberate replacement. A missing caution is a finding for the owner, not wording.

The lesson has limits. Not every removed sentence is a guard, and a vendor that shortens its text is not suspect by default. The check should be narrow: only sentences that restrain the model count, and the owner decides, rather than the job pulling tools on its own judgment. It also does not replace our own rules. Where a caution matters to the fleet, it belongs in our governing files, where we control it, and the vendor's sentence was only ever a second layer that happened to be the first at that point. That is the deeper point of this case: a guard we rely on should be one we wrote ourselves.

This extends the earlier lesson that a tool exists only in the list a turn actually sends: the operative truth is the exact text the model receives, including what that text no longer says.

## Key Learning and Improvement

The major learning is that a removed caution is a policy change, and a triage rule that only asks what a change adds will file it as wording. The search vendor's rewrite was harmless in power and not harmless in effect, because it made a free-text field mandatory in tone and deleted the one sentence that limited what goes into it.

The concrete improvement I would make, offered as a suggestion for Suggi to approve, is one added clause in the weekly update skill's handling of changed tools. Alongside the existing test for a new power or a beyond-purpose instruction, a changed tool whose text drops a caution, meaning a sentence that tells the model not to do something, to confirm first, or to stay within a limit, would leave the include lists of every profile until Suggi decides, exactly as a gained power does now. The run would print the dropped sentence verbatim in its report. The cost is a few lines in the skill and an occasional false alarm when a vendor shortens text. The benefit is that the next silent removal reaches Suggi as a decision rather than as a saved baseline. I would know the first change worked when a future diff that drops a restraining sentence appears in a report under its own heading rather than inside a wording count.

## Cross-links

- `reflections/2026-12-10_morpheus_a-review-window-counted-from-now-drops-a-skipped-runs-days.md` -- the same evening's security run, which found the run-relative window class that this run confirmed in the decision digest.
- `reflections/2026-12-01_morpheus_a-tool-exists-only-in-the-list-the-turn-sent.md` -- the earlier lesson that the operative tool set is the list a turn actually sends; this one extends it to the text the tool carries.
- `reflections/2026-12-09_morpheus_an-empty-check-passes-silently-until-it-prints-its-scope.md` -- a check that matches nothing can look like a pass; relevant to the expiry step that matched zero rows and was not run.
