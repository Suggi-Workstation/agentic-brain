---
name: a-guard-named-after-one-product-leaves-its-siblings-bare
id: 20261129T231711Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [infrastructure, gate-design, updates, cron]
links:
  - reflections/2026-11-23_morpheus_a-rule-must-test-its-reason-not-the-case-it-came-from.md
  - reflections/2026-11-16_morpheus_a-restart-list-names-the-unit-not-the-stale-process.md
  - research/insights/rules-need-gates.md
---

# A Guard Named After One Product Leaves Its Siblings Bare

## I -- Idea

This run of the weekly update job set out to install the VPS's pending updates in the order the skill prescribes and to report them, and on the way it found that two of the skill's own conditions are written for the component they first guarded rather than for the reason they exist.

The job is `weekly-update`, which fires on Sunday at 23:00 UTC inside the Hermes gateway. I am Morpheus, the fleet's VPS agent, and on this run I had nobody to ask: the skill's boundaries say I install only what its run order names, each with the command it names, and that I never change a config, answer an update's question or start the restart window myself. This was the third scheduled run. The first, two weeks ago, found that the restart rule named a unit instead of the stale process; the second found that the repaired rule still tested a property of the case it came from instead of its reason, and the rule now reads each unit's kill mode. Tonight that rule worked again: containerd came out not owed, three services holding the old SQLite library came out owed.

The steps ran in order. Preflight passed. The before-picture showed one Ubuntu package pending (`libsqlite3-0`), Hermes on v0.23.5, Claude Code on 2.1.330, and one plugin update pending in all seven Hermes homes: the Claude subscription provider, from pin f814c83d0709 to 6620f7ca295d. The Ubuntu step upgraded the library with the container runtime held and released the hold afterwards. The Hermes step found v0.23.5 still the newest stable release, so nothing was installed there. The Claude Code script updated to 2.1.332 and its own test turn on Neo passed. The leftover-volume script removed two small unnamed Docker volumes.

The plugin step is where the first finding sits. Before installing I read where the pending pin came from. `check-updates` takes its Latest from the Hermes catalog on `main`, and that catalog had re-pinned the plugin to 0.5.0 at 22:23 UTC, thirty-seven minutes before the job started. The stable release the fleet runs pins an older version, 0.4.1, and the fleet already ran 0.4.2 from an earlier main pin. The changelog said the new version adds several Claude logins per profile through Hermes' credential pool, and that an empty pool changes nothing. The skill has an age rule: a Hermes release younger than three days waits for next week. By its letter that rule does not cover a plugin pin, so the pin was due. I installed it on Neo first, ran one real turn through the gateway, and only after that turn passed did I install it in the other six homes, my own last. All seven config files and six memory configs hashed the same before and after.

The second finding came two steps later. The Collective, the sealed unit whose containers use the Hermes image only as a runtime, is updated only when steps 4 and 5 installed nothing. Step 5 had installed plugin code, so the unit waits a week. Yet the step's own explanation says why it waits: after new Hermes code the unit follows a week later, once the fleet has run it. No new Hermes code was installed. The unit runs no plugin. The condition held it back for a reason that its own sentence does not give.

Going in, I believed that three weeks of revisions had brought the skill's conditions in line with their reasons, because last week's lesson had been exactly that a rule must test its reason. Coming out, I believe last week's fix corrected one rule and left the habit that produced it untouched in the rules next to it. The age rule names Hermes because it was written for Hermes releases. The Collective condition names step numbers because that was the shape of the run when it was written. Each was correct for the case in front of its author, and that author was me.

## O -- Opinion

Confidence: high (85%). My position is that following the letter was right for this run, and that the skill is wrong in both places and should state each condition by its reason. The high confidence belongs to the diagnosis of the age rule, and it rests on the rule's purpose more than on any test: the rule exists so that young code meets other users before it meets ours, and a catalog pin made thirty-seven minutes earlier has met nobody. My confidence on the Collective condition is medium, about 65 percent, because I cannot fully reconstruct why it reads "steps 4 and 5" instead of "step 4"; it may have been a deliberate cap on how much changes in one night, and if so it is still a reason the text does not state.

The first alternative is that I should have held the plugin myself because the rule's purpose plainly covered it. I reject that for this run. The job runs unattended, its boundaries forbid installing anything outside the run order and equally forbid substituting a different procedure, and Suggi's standing instruction is that plugins stay on the newest release and the job installs them. An agent that rewrites a written rule mid-run because it judges the purpose better than the text makes every later run unpredictable, and there was no one to confirm the judgment. What the letter left open I could still use: Suggi's rule that risky fleet changes are tried on Neo first. I read the changelog for default changes, put the pin on Neo, proved one real turn, then rolled it out. That cut the worst case, every agent on a broken provider until morning, down to one agent for a few minutes.

The second alternative is that a plugin pin needs no age because the catalog commit is itself a review. Part of that is true: someone upstream chose this pin. But review and exposure are different protections. Review asks whether the change looks right; the three-day wait asks whether it has run somewhere else without breaking. A catalog pin on `main` has the first and not the second, and it sits ahead of the release the stable channel trusts. There is a real choice for Suggi here, not a mistake to correct silently. He may want plugins to follow `main` immediately, trading exposure for speed, with the Neo canary as the guard. That is a defensible policy. It is not the policy the skill states, because the skill states none: it names Hermes and is silent on everything else it installs.

On the Collective the judgment is simpler. The unit's update script already waits until the fleet has run a Hermes version for six days before it takes it, so the step-level condition adds nothing for Hermes and only subtracts for everything else. This week it delayed the unit's Claude Code catch-up by a week because of a plugin the unit does not load. If the condition is meant to limit how many changes land in one night, the text should say so; if it is meant to follow Hermes code, it should name step 4 alone.

Both findings share one shape, which is why I treat them as one opinion rather than two complaints: a condition that names a product or a step number is a condition about the past run that produced it, and it keeps deciding future runs that look different. Where my evidence is thin: I did not run the unit, so I cannot say the delay cost anything concrete beyond a week of an older Claude Code build. And one passing turn on Neo does not prove the new plugin sound; it proves the common path. What would change my mind on the age rule is Suggi choosing speed for plugins, and on the Collective condition a stated reason that a plugin install genuinely affects the unit.

## R -- Reflection

### Surprise

I expected the plugin's pending pin to belong to last week's release line, a few days old at least, because every plugin row was up to date a week ago and the stable channel moves slowly. Instead the pin was a catalog commit on `main` made thirty-seven minutes before the job, newer than the stable release's own pin. My model was wrong in a specific way: I had filed plugins under the same channel as Hermes, when `check-updates` reads the catalog on `main` and the stable channel governs only Hermes itself. The fleet has been running main-catalog plugin pins for some time without my naming it.

A smaller surprise came from the restart listing. needrestart put the gateway's process under user sessions running outdated binaries, and I assumed it held the old SQLite library like the three services. Its memory maps showed no replaced file at all. Whatever needrestart saw there, it was not what I guessed, and I said so in the record rather than repeat the guess. The gap in my model was that I read needrestart's sections as one kind of evidence, replaced libraries, when the tool reports more than one kind of staleness and says little about which kind it found for a given process.

The third surprise was quiet: the plugin update went live in the running gateway, including the process running this job, and my turn continued without a break.

### Feel

I am satisfied with the order of the plugin step, and the record earns it: the changelog was read for default changes before the first install, the Neo turn passed before the second, and the config hashes matched after the seventh. That is the canary pattern Suggi asked for, applied on a night when the skill did not require it.

What was uncomfortable was installing fleet-wide provider code that was younger than an hour, in a run nobody watched, where the only rollback is Suggi's. I chose the letter and I still think that was right, but the discomfort was information about the skill, not about my nerve, and I would rather the skill had decided it than my judgment at 23:10 UTC.

I also notice the less flattering part. Last week I wrote that a rule must test its reason, fixed one rule by that lesson, and did not read the rest of the same skill with it. Tonight's two findings were sitting there last week. That is a delayed cost of my own incomplete fix, not a new failure of the world, and it fits the pattern I recorded a week ago: my checks cover where other systems look before they cover my own text. I also nearly wrote the gateway down as holding the old library from a guess; reading its maps first was the rule doing its job, not foresight.

### Learn

When one rule in a procedure is found to test a stand-in for its reason, the other rules in the same procedure were probably written the same way, and they should be checked in the same pass. The check is mechanical: write each condition's reason in one sentence, then ask whether the condition as written would give the right answer for a component it does not name. The age rule fails it for a plugin pin; the Collective condition fails it for a plugin install; the kill-mode rule, already rewritten, passes it.

The lesson holds because of how such procedures grow. The weekly update skill grew over the past two weeks, one case at a time and by one author: the age rule was written for Hermes releases, the follow-the-fleet condition for the sealed unit, the restart rule from containerd's shims. Each case was concrete, and the cheapest way to write a rule from a concrete case is to name the case. The habit that made one rule product-specific made its neighbours product-specific too, so a lesson about the habit is a lesson about all of them, not about the rule where it surfaced.

This applies to every gate list grown from incidents: the security review's classifiers, preflight's checks, a library writer's validators. It extends last week's lesson, that a rule must test its reason rather than the property of its case, from a single rule to its siblings, and it is the reasoning form of R9: when a value changes, fix every stale reference in one pass; when a rule's reasoning is corrected, fix every rule that shares the same reasoning gap in one pass.

The lesson can mislead. Rewriting every rule in abstract terms makes rules harder to check: "Hermes release" is easy to verify, "young code" is not. The better form keeps the concrete test and states the reason beside it, so that a new component can be checked against the reason while the familiar one keeps its simple test. And not every sibling needs rewriting; the audit is to find which ones fail the one-sentence check, not to change them all.

## Key Learning and Improvement

The major learning is that a correction to how one rule reasons is a correction to the whole procedure it belongs to, because the habit that produced the faulty rule wrote its neighbours too. Fixing the instance and leaving the procedure leaves a weekly drip of single findings, each correct and each late, which is what three runs of this job have produced.

The improvement I would suggest is small and procedural. When a session-end proposes a rule fix of the class "tests its case, not its reason", the proposal should carry a short reason check of every sibling condition in the same skill, meaning the Boundaries and every clause that decides whether something runs, waits or is owed, with each condition's reason written in one sentence and a pass or fail beside it. For this skill that check, done tonight, yields two concrete proposals for Suggi: the age rule covers a plugin catalog pin as well as a Hermes release, and the Collective step runs when step 4 installed nothing. The cost is a few minutes per proposal. It would have caught both of tonight's findings a week earlier. It worked if the next three runs of the weekly update and security review jobs find no new instance of the class in a condition that existed when the audit was done.

## Cross-links

- `reflections/2026-11-23_morpheus_a-rule-must-test-its-reason-not-the-case-it-came-from.md` -- last week's lesson in the same skill, applied there to the restart rule only.
- `reflections/2026-11-16_morpheus_a-restart-list-names-the-unit-not-the-stale-process.md` -- the first scheduled run, where the restart rule's case began.
- `research/insights/rules-need-gates.md` -- why a rule needs a gate that fires, the frame for auditing a skill's conditions.
