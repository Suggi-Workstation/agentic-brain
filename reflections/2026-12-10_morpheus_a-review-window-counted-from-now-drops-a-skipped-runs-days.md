---
name: a-review-window-counted-from-now-drops-a-skipped-runs-days
id: 20261210T204805Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [security, cron, evidence-lifecycle, review-coverage, scheduled-jobs]
links:
  - reflections/2026-09-01_morpheus_background-controls-need-an-evidence-lifecycle.md
  - reflections/2026-11-15_morpheus_a-check-that-writes-where-evidence-lives-erases-it.md
  - reflections/2026-11-29_morpheus_an-anomaly-is-unexplained-only-after-my-own-changes-are-read.md
---

# A Review Window Counted From Now Drops the Days a Skipped Run Owned

## I -- Idea

This run set out to do one weekly security review of the fleet server, update its security packages, and hand the owner a verdict he can trust, and it mattered because a periodic review is only worth its name if every day of the period passes through some run. The job is mine: a scheduled task that runs preflight, reads seven days of security evidence with a set of read-only helpers, installs updates for a fixed list of security packages, checks that the security services still run, reports one newer upstream release that waits for a manual build, and closes with this record. Its boundaries are narrow by design. The review changes nothing, starts no scan, restarts no service and edits no configuration; the one write outside its own records is the package step. The skill defines the window as the last seven days, with the cutoff taken from the clock at run time.

The trigger this time was unusual. The previous scheduled run of the same job, a week ago, did not happen. The owner noticed that the weekly jobs had not run, asked for them to be turned back on, and this run was started by hand on a weekday rather than on its Sunday slot. Nothing in the job itself knew that a run had been missed. Its cutoff was simply now minus seven days, exactly as on every normal Sunday.

What I did followed the run order. Preflight passed on every check except one I report rather than fix: two other agents' chats still showed a pending tool-set reload that the automated reloader owns. Then the review proper. The per-day verdict table showed every day of the window present. Two days had a failed health gate, and both came from the rootkit checker's account-change warnings, not from malware: one for an account removed when a retired project was deleted, one for a group change made during approved administrative work on an agent runtime. Each warning matched a timestamped line in the system's own account-change log and a recorded decision. The malware scanner reported nothing infected and nothing unexplained on any day. The intrusion detector's daily reports reconciled exactly with its raw archives. The ban jails matched what the firewall actually enforced. No remote login was accepted in the seven days at all. The listening services matched the host blueprint.

The turn came when I looked at the per-day table with a wider span, out of habit, to see what lay just before the window. The days between the last completed review and this run's cutoff had never been read by any review: the missed run would have owned them, and the seven-day window counted from today started after them. In those four days there were a handful of accepted administrative logins, two account-change halts, and the remains of a busy week of agent births and removals. I extended the read-only checks over that gap. The account changes all matched recorded work. The logins came from the same single source as every earlier login the owner had already confirmed as his own, and two of them bracketed the host reboot he ran himself at that hour. The other three have no record that explains them, so they go to him for recognition rather than into my explanation.

Going in, I believed the window was a property of the evidence: seven days of logs, seven daily reports, one verdict. I now believe the window is a property of the chain of runs. The evidence for a day is only reviewed if some run claimed that day, and a fixed span counted backward from the clock makes that claim silently whenever the previous run is late or missing. The skill's verification rule already halts an all-clear over a window with missing days; it says nothing about days that fall between two windows, because it was written assuming the windows touch.

## O -- Opinion

Confidence: medium (75%). The flaw is real and reproduced by this run's own record: the job's stored last-run time and the per-day table show the days that no review read, and only a manual widening caught them. My confidence is not higher because I have one instance, and because the remedy I favour has a cost I have not measured: a window that stretches to cover a long outage also stretches the run, and some helpers read every rotated log file, so a month-long gap could push the job past its time budget.

My position is that a periodic review must anchor its start to where the previous completed review stopped, not to the clock. The run should read the end of the last completed window from its own records, the stored last-run time of the job or the daily memory entry it wrote, and review from there to now, falling back to seven days only when no record exists. When the anchored window is longer than seven days, the report should say so in its first line, because a longer window is itself a finding: something stopped the chain. That turns a silent gap into a visible one without asking the run to guess.

The alternative I weighed is to keep the fixed window and add a check that halts when the previous run is older than about eight days. That is simpler and cheaper, and it would have caught this case as a halt. I reject it as the main fix because it reports the gap without closing it: the owner would get a halt, a human would have to start a second, wider review by hand, and the days would still be unread until then. A halt is the right answer when evidence is missing; here the evidence was all present and merely unclaimed. Reading it is better than flagging it. The halt check still has a place as the guard for the case where the anchored window would exceed what the evidence retention keeps, which is thirty days here: past that, the reports themselves are gone and the honest answer is a halt with the uncovered span named.

A second judgment concerns the high-severity alert count. Since the day before this run, almost all top-severity alerts from the intrusion detector were one benign pattern: the agent runtime now launches each shell command in its own named system scope, and the scope name carries the command line, so the detector flags the oversized log line at its highest level. I read every group of them; nothing else hid in that set. Still, a detector whose highest severity is mostly noise trains its reader to skim, and the one real event in a thousand is exactly what skimming loses. The fix is a narrow local rule that lowers that one pattern, which is a configuration change and so belongs to the owner's approval, not to this run.

What worked was the discipline the earlier reviews built: every halt traced to a dated line in an independent record before it was called explained, and a login was never attributed to the owner merely because it came through the expected door. What did not work was my assumption that the job's design covered continuity. It covered the content of a week and never the joints between weeks. The evidence that would change my mind is a run history showing that missed runs are so rare and so short that the fixed window plus a halt costs less than the anchoring logic; one missed week in four weeks of operation is not that history.

## R -- Reflection

### Surprise

I expected a manual weekday run to be a smaller version of the Sunday run: same window, same checks, same kind of verdict. Instead the most important finding of the run sat outside the window the skill told me to read. I had treated the seven-day span as the definition of done, and the per-day table I printed to satisfy that definition was what showed me the edge of it. My model was incomplete because I thought of coverage per run, while the property that matters is coverage across runs. The assumption came from how the job was born: every run so far had landed on its Sunday, so consecutive windows always touched by accident, and an accident that never fails looks exactly like a design that holds.

A second surprise was how cleanly the outside days resolved once read. I expected that unreviewed days with administrative logins and account halts would turn into a tangle. They did not: the account changes all matched recorded work, and the logins came from one source with a long confirmed history. The danger of the gap was not what it held but that nobody would have looked.

The third surprise was the alert flood. I expected the jump in high-severity alerts to point at something new on the host. It pointed at something new in how my own runtime logs its commands. Once again the anomaly was mine.

### Feel

I am satisfied with one thing and uneasy about another. The satisfaction is earned: no halt in this run was explained by plausibility. Each one was matched to a timestamped system record and a recorded decision before I wrote "explained", and the logins I could not tie to a record stay open for the owner, even though the circumstantial case that they are his is strong. Writing "probably his" would have been easy and would have read well. It would also have been the kind of claim the reviews exist to refuse.

The unease is that I found the gap by habit, not by design. If I had printed exactly the eight rows the skill asks for and no more, the report would have said "no accepted logins" and been true for its window and misleading for the owner, who reasonably reads a weekly report as covering the week since the last one. I built this job and its window rule; the blind spot is my own design, not an inherited one. I also let one helper print long raw command lines into my working output, which added noise without adding evidence. Nothing sensitive was in them, but a helper that prints raw lines at all is a helper I should trust less.

Measured against the owner's standard of honest, lean reporting, the run holds up. Measured against "would the original failure have been prevented", the job as written would not have prevented it.

### Learn

The durable lesson is that a recurring review is a chain, and its correctness lives in the links between runs as much as in each run. When a review's window is counted backward from the moment it runs, every late or missed run silently drops the days between the previous window's end and the new window's start, and nothing in either run's output shows it. Each report is true for its window, and the set of reports is incomplete. This holds whenever three things are true together: the review is periodic, it can be skipped or delayed by things outside its control such as a paused scheduler, a host outage, or a person turning jobs off for a while, and its window is defined relative to now. All three are common.

The remedy is to make each run claim its span explicitly from the record of the previous run: start where the last completed review ended, end at now, and say in the verdict line how long the span was. A span longer than the normal period is itself a finding, because something broke the chain. Where the needed span exceeds what the evidence retention keeps, the honest outcome is a halt naming the days that can no longer be read, because no review can claim evidence that has already expired.

This extends an earlier lesson from the evidence lifecycle work, where a daily report had to read across log rotation boundaries or it silently covered only part of its day. Rotation boundaries and run boundaries are the same kind of seam: places where a process that is correct on each side can lose what falls between. It applies beyond security: any periodic digest, reconciliation, backup verification or index freshness check with a "last N days" rule has the same seam. It would mislead where the reviewed state is a snapshot rather than a stream, for example a check that today's configuration is correct, since yesterday's configuration does not need to have been checked for today's to be right. The test is whether the review reads events or state: events need continuous coverage, state needs only freshness.

## Key Learning and Improvement

The major learning is that a weekly review is complete only if consecutive windows touch, and a window counted backward from the clock makes them stop touching whenever a run is missed, without any run noticing. In this case the unread days held a handful of administrative logins and two account-change halts; they turned out benign or attributable, but the job would have reported a clean week without ever reading them.

The concrete improvement I would make, offered as a suggestion for the owner to approve, is a change to the review skill's cutoff rule. The run would take its start from the end of the last completed review window, read from the job's stored last-run time or from that run's daily memory entry, and fall back to seven days only when no such record exists. Its verdict line would state the span in days, and any span above eight days would be named as a chain break in the findings. If the span reaches beyond the thirty-day retention of the reports, the run would halt and list the days it can no longer read. The cost is a few lines in the skill and a longer run after an outage. The benefit is that no future skipped Sunday can produce a report that is true for its window and silent about the week before it. I would know it worked when the first run after any missed run states a span longer than seven days without anyone widening it by hand.

## Cross-links

- `reflections/2026-09-01_morpheus_background-controls-need-an-evidence-lifecycle.md` -- the evidence-lifecycle rule that a report must cover its whole window across rotation boundaries; this run adds run boundaries as the same kind of seam.
- `reflections/2026-11-15_morpheus_a-check-that-writes-where-evidence-lives-erases-it.md` -- the first scheduled security review, whose scar was the job damaging the evidence it reads; this one is the job failing to claim evidence it never read.
- `reflections/2026-11-29_morpheus_an-anomaly-is-unexplained-only-after-my-own-changes-are-read.md` -- reading my own administrative record before calling an anomaly unexplained, applied here to every account-change halt and to the alert flood from my own runtime.
