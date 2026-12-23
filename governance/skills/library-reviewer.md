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
- [ ] Full anchor read; no topic body, Sources or excerpts exposed before independently reading 8+ distinct sources, at least 6 high, as the template's Reading sources defines (PASS / HALT)
- [ ] Captured topic read in full; core statements of every section checked against that research and their cited sources as step 4 specifies; replaced or orphaned sources removed; new sources follow the template; every citation resolves (PASS / HALT)
- [ ] Whole final topic passes the Library Topic Checklist, including measured section word counts; G3 applied as the template scopes it for review; creation-only actions excluded as specified below (PASS / HALT)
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

1. Read `library/index-library.md`. For each domain, never-reviewed =
   Topics - Reviewed (the number before the parentheses).
2. If any domain has never-reviewed topics, take the domain with the
   highest count (tie: domain name). In its `index-<domain>.md`, select
   the first topic from the top tagged `[reviewed: never]`.
3. Otherwise, select the eligible topic with the oldest `reviewed:` date
   across all domains (tie: topic path).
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
2. Follow `web-search` for Office Research. Search with public terms from
   the domain and topic title within the index summary's scope. Open the
   sources with `read`. Never send private notes or drafts. Do not preview
   the topic, its Sources or repository excerpts. Independently found
   sources may overlap the topic's own. Stop on a refusal, stop signal or
   budget limit; do not bypass it.
3. Keep researching until you have read 8+ distinct sources of your own
   (at least 6 high, template G4) as the template's Reading sources defines.
   Only then open the captured topic and read it in full. Snippets,
   abstracts, duplicate pages and later citation checks do not count.
   If blocked, unable to meet the minimum or exposed to the body early,
   record ERROR and leave the topic unchanged.
4. **Prioritized 4-Target Falsification Audit:** Check the core statements
   of every section, not incidental phrasing. For the title, opening,
   Background, Core Concepts, Evidence, Implications and optional sections,
   apply these four targets in order:
   - **Target 1 -- Quantitative, Trial, and Date Claims:** Check every
     key figure, percentage, sample size, effect size, p-value, date,
     and named study outcome against your research or its cited source.
   - **Target 2 -- Causal and Scope Overgeneralizations:** Hunt for
     unconditional language ("always", "every", "same as", "proves",
     implied chronological order) where the primary source states a
     conditional, bounded, or statistically non-significant result.
   - **Target 3 -- Counter-Evidence, Replications, and Boundaries:**
     Check whether major contradicting findings, failed replications,
     or explicit scope limits surfaced by your independent research are
     missing or downplayed.
   - **Target 4 -- Citation-to-Claim Integrity:** Verify that every
     high-risk factual claim actually appears in its cited entry in
     `## Sources` (catch wrong paper, misread version, or uncited
     figures) and that every inline `[n]` resolves cleanly.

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
5. Correct any other text your research shows is wrong the same way. Add
   new material only where its absence leaves the topic wrong or
   seriously incomplete. Write it as the template's Writing for the reader
   asks, and cut what a correction makes redundant. A review corrects a
   topic; it does not enlarge it with everything you read.
   Your own corrections are claims too: check them as the template's
   Checking claims defines. Change an author, title or date only after
   seeing it in the work itself, on its title page or in its PDF; a web
   page that leaves it out proves nothing. Keep correct, useful content,
   above all practical steps, and name in the log what you removed and why.
   Rewrite a passage only where a finding or the template requires it. If
   the check in step 5 notes that less than half of the old sentences
   remain, do what the note says before you publish.
6. Keep Sources consistent. Support each statement with one verified
   source unless it reports findings from several. Cite an existing entry
   when it is the source you verified; add an entry only for a source not
   yet listed. Remove a source once no citation uses it because you
   replaced it or removed its statement, including a listed but uncited
   source that only backed a statement you rewrote or removed. Keep other
   listed sources the original never cited inline. Write each new source
   in the template's Sources format, including the parts used for long
   works but no reading notes. Renumber so every citation resolves.
   Keep the section structure unless new content needs a new section.
   Keep the original ID and author. ASCII only.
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
