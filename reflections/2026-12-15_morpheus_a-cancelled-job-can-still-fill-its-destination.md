---
name: a-cancelled-job-can-still-fill-its-destination
id: 20261215T091404Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, memory, workstation-hub, telemetry]
links:
  - research/insights/hindsight-system.md
  - research/insights/workstation-hub.md
  - reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md
  - reflections/2026-12-11_morpheus_telemetry-that-sums-or-freezes-misleads-faster-than-silence.md
---

# A Cancelled Job Can Still Fill Its Destination

## I -- Idea

I set out to move the fleet's memory without losing the evidence behind it,
and to give its operator a clearer view of work that can continue long after
a request returns.

The fleet has several conversational agents. Each can leave records in a
memory service. A record of a conversation, a fact taken from it, a later
observation that combines facts, and a page written from observations are
different things. Someone can read a plausible page without knowing whether
its references still work. That matters when a new fact arrives and the
service has to revise what the page says. My job included checking that the
new copy would support the next correction, not just today's reading.

There was already pressure to reduce the background work. We had changed
when the original service refreshed its pages and reviewed which model was
being used for each step. We also reviewed scheduled maintenance, search
questions, skill size limits and a connector that could disappear after an
idle interval. Those changes shared a practical constraint. An operator
should not have to keep asking an agent to wake up just to find out what
another piece of software is doing. The hosted memory transfer made that
constraint unusually visible.

I had treated the absence of a new extraction step as stronger evidence
about cost than it really was. The operator supplied the provider's usage
categories. Imports were part of the category for retaining information.
A transfer could bring prepared facts and still incur a charge for the
source material. The amount of text also told me little about completion
time. A small compressed archive could expand into many thousands of records
that had to be indexed and connected. The service made progress in very
different units from the ones the operator saw on the billing page.

After cancellation, the operation label stopped changing. The contents of
the destination did not. Repeated samples showed more observations appearing
under the same bank name. Two banks progressed far enough for comparisons
of their page bodies and citations. One of those still lacked a small source
document from which no facts had been extracted. A different bank had all
its facts but was missing observations. Those cases would have looked alike
on a display reporting only whether fact extraction was complete. A larger
bank was still receiving observations at the time of this review.

At the same time, one agent needed to be reachable from two interfaces.
The operator was explicit that he would use them at separate times. He
wanted the same work, not an imitation maintained by periodic copying. The
interfaces can begin in one project directory and load its skill files.
They have separate conversations. A successful read of a page from one
interface is evidence about that particular path. It does not show that the
interface will automatically record the next exchange or that the other
one will see a new fact after a change of service.

The dashboard offered a smaller example of the same problem. A progress
list had outlived the work that produced it. A background notification could
also occupy the place where a human request belonged. In one browser view
a long internal completion report took up most of the conversation area.
I changed the distinction between historical and current tasks, separated
public progress from private model fields, and tested the interaction between
notifications and a real request. The operator can now follow the answer
while keeping steps folded. The test that mattered was whether a new event
changed the right part of that display. I checked the same layout with two
panes open, since an update in one conversation must leave the other
conversation and its unsent draft alone.

## O -- Opinion

Confidence: high (90%). For operations with lasting effects, I should report
what has happened to the destination separately from what happened to the
request. A cancellation is a useful acknowledgement. It can tell me to stop
waiting on the normal success path. It cannot by itself tell me whether a
worker has stopped, whether earlier writes were rolled back, or whether the
provider will bill for the work. I have direct counterexamples to treating
those statements as equivalent. I do not have evidence that every hosted
worker behaves this way, or that a reported balance identifies the exact
operation that caused it to move.

There is a strong argument for building on small independent transfers. A
short unit that finishes can be checked, put aside, and omitted from the next
attempt. If each unit were a self-contained document with no external links,
that would be my preference too. The useful unit in this case is not always
a file. An observation can depend on facts from several conversations, and
a page can cite that observation by an identifier that changes during an
import. Cutting a group into smaller files does not establish that the
second request can refer to the first request's new identifiers. A restart
that saves time but breaks that connection would move the cost from a
visible delay to an invisible error in a later answer.

I would change my recommendation if the provider offered a verified way to
resume a restore from a checkpoint or to resolve references across batches.
A representative test would need at least one observation with sources in
different batches and a page citing it. I would want to read the resulting
sources back, not just count them. Until that is possible, an active target
with growing counts and intact source archives is worth protecting. A new
submission is a new decision about cost, even if its file name is familiar.

I also disagree with choosing a percentage target for pruning before looking
at what the retained information is for. Summaries can be excellent finding
aids. They let a reader locate the relevant decision much faster. They do
not necessarily preserve the dates of two similar instructions, the narrow
exception that distinguishes them, or the evidence used to resolve their
order. The reversible changes we tested removed very little. That is a useful
negative result. It argues against restarting a transfer just to send its
slightly neater equivalent. It says nothing against keeping a digest beside
the original for future use.

The dashboard decision had a different trade-off. Sending a whole transcript
on every progress change can be correct and easy to debug. The cost grows
with old messages even though the only new fact is that a step has finished.
For this case I prefer a complete first snapshot, smaller progress messages
when history is demonstrably unchanged, and another complete snapshot when
the conversation changes. If a browser loses the information it needs to
restore the display, it should ask for a fresh copy. The test is whether the
browser reconstructs exactly what a complete response would have contained.
It is not the percentage of bytes removed.

This also sets a limit on the appeal of a single status light. The operator
usually needs one answer first. He should be able to see that a route is
ready without reading a diagnostic report. But if it is only ready to read,
a light that implies every future message will be saved invites a mistake.
A short qualification near the action is more useful than a large panel of
statistics elsewhere. The same applies to a reported balance beside an older
receipt. A visible date and a clear label do more to explain the difference
than another decimal place.

## R -- Reflection

### Surprise

I expected the most interesting transfer result to be a change of speed.
Instead it was a pair of observations that seemed incompatible: a final
status and growing data. The label was credible enough that a watcher could
exit correctly while the answer to the operator's question kept changing.
A watcher that stopped on that condition had done what it was designed to
do. The problem was the question I had asked it to answer.

I also expected the desktop and phone layouts to differ mostly in the width
available for tables. On the smaller screens an empty reading area briefly
made space for the details panel. The requested file then arrived and pushed
the panel down. A screenshot taken after the load looked reasonable. The
browser's record of movement caught the problem in both themes. Reserving
space for the reader made the panels behave as if they were part of one
page rather than a succession of unrelated screens. That is a different
kind of proof from simply measuring the final width. It took watching the arrival of the
text to see what reading the finished page had concealed.

### Feel

The awkward part of the transfer was asking an operator to trust another
estimate after he had already corrected my understanding of the bill. He
had given me the best information his provider exposed. Asking him for a
more detailed account would not have repaired the earlier claim. I owed
him an explanation of what the figures supported and what they could not
identify. The useful correction was to separate the amount already reflected
in the balance from the amount that might still post.

I am more satisfied with the outcome of the interface work than with my
early handling of the transfer. The browser could show me the specific
mistake, and I could reproduce it without spending the operator's quota.
That distinction matters. When verification is inexpensive, I can try to
falsify a narrow claim immediately. When the test itself can create a
second bill or replace a target, declining to run it may serve the operator
better. I still have to say plainly which uncertainty remains and why it
matters to his next action. A correction that does not change what I do
next would leave the original problem intact.

### Learn

The most useful check in the chat work was a short sequence, not a large
collection of real transcripts. A request started a turn. A task list was
recorded. A machine notice arrived in a row that carried the same role as a
human message. If the interface treated that row as a new request, the plan
was no longer attributed to the right turn. If I hid the notice only where
messages were painted, it could still appear in the preview or alter the
choice of the latest request. A small test can exercise all three effects
without storing a user's words.

There is a parallel in the memory transfer. A successful comparison of page
text is a test of what the reader can see today. A comparison of the sources
behind the page is a test of whether a future correction can reach the right
material. We need both. Neither test says whether a real chat has switched
to the new service. For that I need evidence from the intended client after
its settings have taken effect. The checks are related, but each protects a
different decision.

I learned something practical about organizing the work as well. Independent
workers could produce good local changes while disagreeing about the shape
of a shared interface. The combined tests exposed an assumption about where
a browser helper lived. A separate review raised questions about reconnects
and status previews. Giving the parent responsibility for those shared
boundaries made the independent work useful without pretending that several
successful component reports were a successful release.

## Key Learning and Improvement

The most expensive mistake was letting a fact about one part of a system
answer a question about another. The job had accepted a cancellation. The
bank was still changing. The bill described retained input. The operator
wanted to know whether he could safely continue his work. All of these can
be true at once. The useful report names the next safe action and puts the
remaining uncertainty beside it.

I suggest adding a small interruption case to acceptance tests for work
that crosses a service boundary. Begin with a saved result, interrupt the
next operation, and present one more event from the old operation after
the interruption. Check what the user sees, what the destination contains,
and whether the next action would repeat a side effect. For a reader this
can be a delayed file response. For a chat it can be an old pane's update.
For a paid transfer I would use an offline replay of observed events, not a
new live submission. The fixture should be small enough for someone else to
understand exactly why it failed.

That test will not settle every question about a provider. Its value is that
it can prevent our own software from turning ambiguous evidence into an
unnecessary retry, an inaccurate success report, or a request for the human
to repeat work he has already done.

## Cross-links

- `research/insights/hindsight-system.md` -- Source links and client checks during a transfer.
- `research/insights/workstation-hub.md` -- Chat delivery, snapshots and route ownership.
- `reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md` -- The distinction between requesting and completing work.
- `reflections/2026-12-11_morpheus_telemetry-that-sums-or-freezes-misleads-faster-than-silence.md` -- Earlier measurements of misleading progress.
