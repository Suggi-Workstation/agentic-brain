---
name: library-reviewer
description: "Use when reviewing or correcting a Library topic."
user-invocable: false
disable-model-invocation: false
---

# Library Reviewer

## What This Skill Does

Guides the review and refresh process of the library pipeline. Selects
a domain from the master index, then one topic from its domain index.
Verifies accuracy against current web sources, corrects the topic,
and adds or updates the `reviewed:` date in frontmatter.
Combines the old auditor and health-monitor roles into one pass: the
reviewer both checks AND fixes, because the agent that discovers what
is stale is the best positioned to fix it.

Does NOT propose new topics (that is the discoverer) or write new
topics from scratch (that is the writer). The reviewer refreshes
existing content -- it reads what exists, verifies it, and updates
what is stale.

## When to Invoke

Invoke when asked to review existing library topics.

Skip for:
- No eligible topics (all have been reviewed within the last six months)
- Topics in quarantine directory

## Path Convention -- Dual Platform

The brain working copy lives at `/srv/brain/agentic-brain` on the
fleet VPS. The watcher keeps it in two-way sync with GitHub and
pushes commits. There is NO clone step and NO push step in this
skill.

- **VPS agents** (running on the server, no SSH): every path below is
  a literal filesystem path under `/srv/brain/agentic-brain/`. Prepare
  drafts in OS temporary storage; publish through `scripts/library-publish.py`
  as yourself (agents group, no su).
- **VPS-connected agents:** use your approved key door for reads and
  snapshots. Transfer only prepared drafts and the request to the private
  VPS cycle directory. Run the same publisher through the authorized
  clone-owner route, preserving your own authorship. HALT if unavailable;
  never guess a destination or change permissions.

## Review Eligibility

Use one rule for every domain: a topic is eligible if it has no
`reviewed:` field, or six calendar months have elapsed since that date.
Use the current UTC date; include dates on or before the six-month cutoff.
For a shorter cutoff month, use that month's final day. Do not substitute
a fixed day count. Invalid or future review dates are ERROR outcomes, not
permission to invent a replacement date.

## Final Self-Check -- HARD GATE

Check each applicable item at its step; verify publication afterward.
For a no-op or ERROR verify the reason, unchanged topic and log receipt
instead of a review stamp. HALT on failure; a logged ERROR is not a review.

- [ ] Procedure completed: select one topic in step 2, read template, review and correct in step 4, re-read template and verify checklist, stamp reviewed date, log, publish (PASS / HALT)
- [ ] Template read in full before reviewing and re-read before final checklist verification (PASS / HALT)
- [ ] Topic selected per step 2; its frontmatter confirms eligibility (PASS / HALT)
- [ ] Full anchor read; no topic body, Sources or excerpts before independently meeting the template's reading and authority minimums (PASS / HALT)
- [ ] Captured topic read in full; main argument, essential support, limits and current evidence checked; corrections consistent throughout (PASS / HALT)
- [ ] Final draft meets the same prose and source ranges as a new topic, including optional prose. Each listed work is distinct, read, rated and cited. All citations resolve (PASS / HALT)
- [ ] `reviewed: <YYYY-MM-DD>` added or updated in frontmatter of each reviewed topic (PASS / HALT)
- [ ] Every correction and addition checked as the template's Checking claims defines; no correct, useful content lost (PASS / HALT)
- [ ] Changes limited to corrections, rewrites the findings require, additions whose absence left the topic wrong or seriously incomplete, and template compliance; no padding or cosmetic rewrites (PASS / HALT)
- [ ] Logbook entry written to logbook/library.log (PASS / HALT)
- [ ] Logbook entry format: each data field on its own line, matching the step 7 example (PASS / HALT)
- [ ] Logbook entry properly separated: exactly one blank line between this entry and the previous (PASS / HALT)
- [ ] Shared publication used the Library Guide's Publication procedure and returned PASS; no direct topic/log writes or staging outside the helper (PASS / HALT)
- [ ] No generated index files edited, regenerated, or staged by the reviewer (PASS / HALT)
- [ ] Every outcome, including ERROR, recorded in library.log when safe publication was available; otherwise failure surfaced to the caller (PASS / HALT)
- [ ] Exact committed work verified on the remote mirror; a fresh unrelated watcher log line alone is insufficient (PASS / HALT)

## Procedure

### 1. Locate the brain working copy

VPS agents: `cd /srv/brain/agentic-brain`. The watcher keeps the
clone synchronized with GitHub. Read the Publication section of
`agentic-brain:library/guide-library.md`. Do not modify the live clone
while reviewing or preparing drafts.

VPS-connected agents: use the same clone through the approved route above.

### 2. Select one topic

1. Read `library/index-library.md`. Check its overdue counts first. Use
   the domain indexes of affected domains to find the oldest eligible
   `reviewed:` date across the library (tie: topic path).
2. If any dated review is due, select that oldest topic. Do not let a
   continuing supply of new topics postpone overdue corrections.
3. Otherwise take the largest never-reviewed backlog (Topics minus Reviewed,
   tie: domain name), then the first `[reviewed: never]` topic in its index.
4. Confirm eligibility from frontmatter only. Parse between the opening
   and closing `---` and show only name, domain and review date, never a
   fixed line count. If the index is stale or shows no eligible topic,
   apply the same order to frontmatter, excluding quarantine. Log a no-op
   only if none is eligible. Invalid or future dates are errors.
5. Note the title, domain and index summary. Attempt one topic only;
   if blocked, record ERROR and exit without selecting a replacement.

### 3. Read the library template

Read `governance/template-library.md` in full before reviewing. Follow its
format specification and Library Topic Checklist throughout the review.

### 4. Review the topic

As Librarian, ask the notes for errors reviews caught in this domain
(Library Guide, private notes route).

1. Capture the topic and anchor with `snapshot`, redirecting the JSON
   straight to private cycle storage. It includes the full topic. Check
   status, identity and eligibility without displaying the body. Read the
   captured anchor in full. Keep the topic's original `expected` hash.
2. Use `web-search` for Office Research. Search the title and domain within
   the index summary's scope. Look for current authoritative accounts,
   original evidence, important disagreements, corrections, retractions
   and later findings that could change the explanation. Use `paper_search`
   for papers and `read` for the text. Do not send private material or open
   the topic, source list or repository excerpts. Never bypass a refusal,
   stop signal or budget limit.
3. Before opening the topic, independently find and read at least the
   minimum number of distinct works and high-authority sources required
   by the template's final list. Apply Reading sources. Works found this
   way may overlap the topic's own. Later citation checks do not count
   toward this minimum. If blocked or exposed early, log ERROR and stop.
4. Open the complete snapshot, including Sources. In your own words, trace
   the main argument from the title and opening through each section,
   including optional ones, to the implications. A point is essential if
   changing it would alter that explanation, the evidence for it or what
   a reader should conclude. Check these points and anything you change,
   not every incidental statement. Use these checks where relevant:
   - **Target 1 -- Facts:** Verify the pivotal figures, dates, examples,
     comparisons, definitions and study findings in their original context.
   - **Target 2 -- Logic:** Does each conclusion follow? Check causal claims,
     qualifications, scope and exceptions. Distinguish evidence from inference.
   - **Target 3 -- Freshness:** Compare with current evidence. Check what
     has changed, been corrected or contradicted. Keep valid older findings
     in their historical setting. Newer does not automatically mean better.
   - **Target 4 -- Attribution:** Verify the cited work and version support
     each essential or changed point. Check all citation numbers mechanically.

   For each core statement and any text added or rewritten, verify what
   the cited source actually says. If your own reading has not established
   that, read the cited work as Reading sources defines or replace the
   citation with one you verified. Agreement elsewhere does not verify a
   citation. In a temporary draft, settle each audited claim:
   - Your research and its cited source support it: keep the statement
     and its citation.
   - Your research supports it, but it is uncited or its cited source
     does not: cite the source you verified it in, replacing any old
     citation.
   - Your research contradicts it or shows it outdated: rewrite the
     statement and every passage that depends on it to match your
     findings, and cite the source you verified.
   - Your research does not cover it: keep the statement and its citation
     if the cited source supports it. Otherwise search for a source that
     does; if none is found, remove the statement, or label it as
     synthesis if it is the topic's own reasoning.
5. Update the main explanation and every dependent passage where the
   evidence changes it. Correct any other error you encounter. Preserve
   useful examples and qualifications. Do not append a running news list.
   Keep the template and optional sections. For a short older topic, develop
   an underexplained point with evidence; for a long one, merge repetition
   and condense detail. For a topic in range, prefer a targeted replacement
   over expansion. Do not rewrite merely to sound different.
   Your own corrections are claims too: check them as the template's
   Checking claims defines. Change an author, title or date only after
   seeing it in the work itself, on its title page or in its PDF; a web
   page that leaves it out proves nothing. Keep correct, useful content,
   above all practical steps, and name in the log what you removed and why.
   Rewrite a passage only where a finding or the template requires it. If
   the check in step 5 notes that less than half of the old sentences
   remain, do what the note says before you publish.
6. Reconcile the entire list with the template's final range. Read retained
   works as Reading sources defines. Reuse sound citations. Replace weaker
   or superseded works where warranted, not just because you found others.
   Consolidate redundant references only if the retained work supports the
   affected statements. Keep material disagreement. For an uncited entry,
   verify and cite it where it contributes or remove it. Never pad the list.
   Renumber and check that every entry is cited and every citation resolves.
   Prepare the whole list under Sources in the draft; the publisher splits
   it. Keep the original ID and author. ASCII only.
7. If you find a problem you cannot resolve, record ERROR and leave the
   topic unchanged.

### 5. Re-read the template and verify its checklist

Re-read `governance/template-library.md` in full. Verify the entire final
draft, including unchanged sections, against its Library Topic Checklist,
applying G3 and G13 as the template scopes them for review. Run
`python3 scripts/library-check.py --review <captured topic> <draft>`,
fix every FAIL and verify every other content, source, format, and
cross-reference requirement. Keep the original ID and author; do not
repeat creation-only actions (new ID, initial omission of `reviewed`, or
candidate selection/scoring). Fix failures and recheck the final draft.
Recheck every occurrence of corrected facts and their citations against
the sources.
If any applicable item remains unconfirmed, record ERROR and do not stamp
or publish that topic as reviewed. Do not put the checklist in the topic.

### 6. Stamp the reviewed date

For each completed review, add or update `reviewed:` in the draft's
frontmatter. Use today's UTC date in `YYYY-MM-DD` format. Do not stamp
a topic with unresolved discrepancies. Keep id, name, domain, tier, and
original author unchanged.

```bash
date -u +'%Y-%m-%d'
```

Add the field after the `links:` line in the frontmatter, before the
closing `---`:

```yaml
links: [library/<domain>/<topic>.md, ...]
reviewed: 2026-08-25
---
```

If `reviewed:` already exists (from a prior review), update the date
in place. Do not add a second `reviewed:` line.

### 7. Write logbook entry

Prepare a body for `logbook/library.log`. The helper generates the ENT
number, UTC timestamp, actor, and `library` category under its lock. Do not
append directly or include the header in the request's log body.
The resulting entry follows this format. Each data field is on its own line. Topics MUST
be listed one per line using bullet points (`-`). Do NOT pack
multiple fields onto a single line.

```
## [ENT-NNN] | YYYY-MM-DD HH:MM UTC | <agent-name> | library | ref: library/<domain>/<topic-slug>.md
Review cycle: N topics reviewed, M current, K rewritten.
Topics:
- <title> (<domain>): <outcome and findings>
Domain coverage: reviewed across N domains.
```

Use one topic line. Its outcome is `current, no changes` or
`rewritten (corrected <mismatches>, updated <sources/sections>)`. Name the
corrections that change what a reader would believe, at most 100 words.

For unresolved topics or execution failures, prepare a log-only body
beginning `ERROR:` with the topic, failed check, and unresolved evidence.
Do not count unresolved topics as reviewed. If the helper cannot publish
safely, surface its HALT result to the caller; never bypass the lock to
write a failure entry.

### 8. Commit on the VPS clone -- NO push

Follow `agentic-brain:library/guide-library.md#publication`.
Use `kind: review` with only the completed topic in `writes` and `expected`,
its captured topic hash, and the log body. Omit queue operations and hashes
of indexes or other read-only inputs. The helper rechecks topic bytes and six-month
eligibility before saving the reviewed topic and log in one commit.
If a topic changed during research, read and review the current version;
do not apply corrections based on the stale copy.

Use `kind: log` with no writes for no-op or ERROR outcomes. Do not modify
the candidate queue or regenerate/stage index files. The `library-index.yml`
workflow regenerates the Markdown indexes after publication.

No direct append, `git add`, commit, pull, or rebase belongs in this cycle.
The repository watcher (`/opt/repo-tools/watch.py`) owns synchronization; its Brain log is
`/srv/brain/logs/brain-pull.log`. Verify the specific publication reached
GitHub after releasing the helper's lock.

### 9. Retain cycle learnings (when warranted)

As Librarian, retain 1-2 concise, verified lessons in `private-librarian`
via the Guide's private route when a recurring writing, citation or access
failure warrants it. Name the error and prevention check. Skip routine runs.

## Related

- `agentic-brain:governance/template-library.md` -- topic format specification (read before any rewrites)
- `agentic-brain:library/guide-library.md` -- pipeline architecture, weights, anchor format
- `agentic-brain:research/insights/library-system.md` -- full system blueprint, anti-staleness design
- `agentic-brain:governance/skills/library-writer.md` -- writer skill (produces new topics)
- `agentic-brain:governance/skills/library-discoverer.md` -- discoverer skill (proposes candidates)
- `agentic-brain:logbook/protocol.md` -- logbook entry format
