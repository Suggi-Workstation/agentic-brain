---
name: library-writer
description: "Use when writing a Library topic from the queue."
user-invocable: false
disable-model-invocation: false
---

# Library Writer

## What This Skill Does

Guides the writing process of the library pipeline. This skill holds
the PROCEDURE (locate brain, pick candidate, research, score, write,
log, commit; the watcher pushes). The format SPECIFICATION and the
compliance checklist live in
`governance/template-library.md` -- that file is the
validator. This skill references its Library Topic Checklist as the
format gate and does not restate its items (R8: reference, never
duplicate). The writer receives a candidate topic title + domain
anchor from the discovery queue, performs web search, synthesizes
knowledge, and writes a markdown topic file to the domain folder.

## When to Invoke

Invoke when asked to write a library topic. The writer processes
one candidate topic per cycle.

Skip for:
- Topics already covered by an existing file (>= 80% semantic overlap)
- Topics whose weighted score falls below 7.0 (log FLAG or REJECT)
- Missing anchor or incomplete research (ERROR; leave the candidate pending)
- No proposed candidate (log EMPTY and exit)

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

## Final Self-Check -- HARD GATE

Check each applicable item at its step; verify publication afterward.
For a disposition or log-only outcome verify its reason, queue effect
and receipt instead of a topic. HALT on failure; logging ERROR does not
complete a topic.

- [ ] Procedure completed (locate brain, read template, pick candidate, read anchor, research, score all 4 dimensions, check similarity, write, verify cross-references, log, commit) (PASS / HALT)
- [ ] Template read before writing: `template-library.md` opened in step 2 and followed (PASS / HALT)
- [ ] Template validator gate: `template-library.md` Library Topic Checklist -- all items confirmed PASS (PASS / HALT)
- [ ] Candidate selected FIFO: first `proposed` entry from top of queue in order, not score-sorted (PASS / HALT)
- [ ] Only a completed topic or deliberate FLAG, REJECT or DUPLICATE consumed the selected fingerprint; other entries preserved (PASS / HALT)
- [ ] Domain fidelity: written topic's domain matches the candidate's Domain field exactly (PASS / HALT)
- [ ] Logbook entry written to the agentic-brain clone's logbook/library.log (PASS / HALT)
- [ ] Log matches the actual outcome in step 10; for a topic, score, similarity, sources and cross-references each on their own line (PASS / HALT)
- [ ] Logbook entry properly separated: exactly one blank line between this entry and the previous. Verify: the line before the new `## [ENT-` header is blank, and the line before that is NOT blank (it is the previous entry's last content line). No double gaps, no merged entries. (PASS / HALT)
- [ ] Every outcome, including ERROR, recorded in library.log when safe publication was available; otherwise failure surfaced to the caller (PASS / HALT)
- [ ] Library Guide publication returned PASS; the log and all changes for that outcome form one commit (PASS / HALT)
- [ ] Failed or incomplete research did not remove the candidate or publish a partial topic (PASS / HALT)
- [ ] Every source read and cited as the template's Reading sources defines (PASS / HALT)
- [ ] Step 8b done: whole draft checked as the template's Checking claims defines; `library-check.py` exits 0 (PASS / HALT)
- [ ] Exact committed work verified on the remote mirror; a fresh unrelated watcher log line alone is insufficient (PASS / HALT)

## Procedure

### 1. Locate the brain working copy

VPS agents: `cd /srv/brain/agentic-brain`. The watcher keeps the
clone synchronized with GitHub. Read the Publication section of
`agentic-brain:library/guide-library.md`. Use the helper's snapshot command
to capture the queue and research inputs before drafting; read captured
files in full. Capture the prospective topic path as absent before writing.
Do not modify the live clone while researching or preparing drafts.

VPS-connected agents: use the same clone through the approved route above.

### 2. Read the format specification -- the validator

Read `governance/template-library.md` BEFORE writing. It
defines the body structure (mandatory sections in order), frontmatter
schema, quality gates, anti-patterns, an abbreviated example, and the
Library Topic Checklist. The Reviewer adds the review date later.
That checklist is the format gate for this skill. Follow the template
exactly. Do not substitute your own section order or naming -- the
template is the single source of format truth.

### 3. Pick a candidate topic from the discovery queue

Read the captured `library/candidate-queue.md` in full. Ignore commented
examples. Select the FIRST block with `- **Status:** proposed` in FIFO
order, not by score. Match its title and domain to the snapshot's
`candidate` and note its scope. If none is proposed and `candidate` is
null, publish an EMPTY log only and exit. On disagreement, HALT.

The candidate's domain and scope are binding. You MUST write to the
exact domain specified in the candidate entry. You MUST NOT change
the domain, redirect to a different domain, or substantially alter
the scope. If you believe the candidate is filed under the wrong
domain, HALT and record ERROR in library.log with your reasoning. Leave
the candidate in the queue; do not silently redirect.

### 3a. Prepare the candidate disposition

Keep `candidate.sha256` from the queue snapshot used to select this topic.
Do not prepare a replacement queue or remove the live candidate. Submit its
fingerprint as `queue.remove` with the completed topic, or a deliberate
FLAG, REJECT, or DUPLICATE outcome. Unexpected failures leave it pending.

### 4. Read the domain anchor

Read the full captured `library/<domain>/anchor-<domain>.md`. This is
the eternal reference against which all topics are measured. The
anchor paragraph, scope (In/Out), and adjacent domain boundary rules
are non-negotiable.

### 5. Research the topic

As Librarian, ask the notes for errors reviews caught in this domain
(Library Guide, private notes route).

Use `web-search` for Office Research. Search the domain, topic and key
terms, including contrary findings, corrections and recent evidence.
Use `paper_search` for scholarly work and `read` to open the sources.
Use only public terms, never drafts, private notes or the queue.

Read enough distinct works to meet the template's final list range and
high-authority minimum before drafting. Follow Reading sources. Search
hits, abstracts, multiple versions and pages of one work do not count as
separate evidence. Keep the strongest sources for the central explanation,
its limits and alternatives. Stop on a refusal, stop signal or budget
limit. If the evidence falls short, record ERROR and keep the candidate.
Evaluate source quality:
- **High authority (8-10):** academic papers, reputable publications,
  primary sources, official data.
- **Medium authority (4-7):** reputable blogs, industry publications,
  secondary sources with attribution.
- **Low authority (1-3):** personal blogs, forums, open wikis such as
  Wikipedia, unattributed content.

Finish scoring and similarity checks before drafting.

### 6. Score the candidate (4 dimensions; writing weights)

Before writing, score the candidate topic across four dimensions
using a 0.0-10.0 scale:

| Dimension | Weight | What it measures |
|:--|:--|:--|
| Core match | 0.35 | How central is this topic to the domain anchor? |
| Scope fit | 0.35 | Does it fit In scope? Avoid Out scope and adjacent overlap? |
| Knowledge value | 0.20 | Would this compound with existing brain knowledge? |
| Source authority | 0.10 | Are the web sources credible? Rated by the high/medium/low scale above. |

Calculate weighted score: `(core * 0.35) + (scope * 0.35) + (value * 0.20) + (authority * 0.10)`.

- >= 7.0: proceed to the similarity check.
- >= 5.0 and < 7.0: skip drafting; publish FLAG with scores in steps 10-11.
- < 5.0: skip drafting; publish REJECT with a suggested domain in steps 10-11.

### 7. Check topic similarity

Scan existing topic files in `library/<domain>/` for semantic overlap
with the candidate topic. Estimate overlap percentage:

- >= 80% overlap: skip drafting; publish DUPLICATE in steps 10-11.
- >= 50% and < 80% overlap: proceed but cross-reference the existing topic and
  focus on the uncovered portion.
- < 50% overlap: proceed normally.

### 7b. Generate the ID

Run `date -u +'%Y%m%dT%H%M%SZ'` and capture the output:

```bash
date -u +'%Y%m%dT%H%M%SZ'
```

Paste the exact output into the `id:` field in the frontmatter.
Never type the ID digits by hand. The exec output is authoritative.

### 8. Write the topic file

Prepare the topic draft in OS temporary storage, not the workspace or live
clone. Its final destination is ONLY the agentic-brain library. Follow
the body structure and section order specified in
`governance/template-library.md` exactly. Develop one connected explanation:
what the topic means, why it works, what the evidence establishes, where it
fails and what follows. Use optional sections when they clarify that line
of thought. They count toward the same length, not an extra allowance.
Draft the numbered Sources list inline; the publisher separates it.

Path (relative to the brain root): `library/<domain>/<topic-slug>.md`

Publish the validated draft through `scripts/library-publish.py` in step 11.
VPS-connected agents transfer drafts and the request to VPS temporary storage
before invoking the same helper as the clone owner.

`<topic-slug>`: lowercase kebab-case, max 80 chars, unique within the
domain. Derive from the topic title.

### 8b. Check the draft against the sources

Check the whole draft as the template's Checking claims defines. Keep only
works cited in context. Reconcile all citation numbers, then run
`python3 scripts/library-check.py <draft>` and fix every FAIL. If the
body is too short, explain a gap with evidence or a worked example. If
long, cut repetition. Never pad citations or prose to pass.

### 9. Verify cross-references

Before writing the logbook entry, verify every cross-referenced file
actually exists in the brain clone. Hallucinated references to deleted
or assumed files produce broken links that fail G5.

```bash
# Extract paths from the topic's links: frontmatter and See Also,
# then verify each exists
for f in <path1> <path2>; do
  ls /srv/brain/agentic-brain/$f || { echo "MISSING: $f -- remove from topic"; exit 1; }
done
```

If any path fails, correct or remove it in both `links:` frontmatter and
`## See Also`. Verify the complete final draft against the Library Topic
Checklist, including measured section word counts and at least one valid
link. If any check remains unresolved, record ERROR and keep the candidate.

### 10. Write logbook entry

Prepare a body for the agentic-brain clone's `logbook/library.log`.
The helper generates the ENT number, UTC timestamp, actor, and `library`
category under its lock. Do not append directly or include the header in
the request's log body. The resulting entry MUST follow this format.
Each data field MUST be on its own line.
Do NOT pack multiple fields onto a single line. The archiving system
counts lines, not bytes -- single-line entries defeat line-based
archiving.

```
## [ENT-NNN] | YYYY-MM-DD HH:MM UTC | <agent-name> | library | ref: library/<domain>/<topic-slug>.md | see: <topic-id>
Wrote topic <title> to <domain>. Weighted score: X.X/10.0
(core=X.X, scope=X.X, value=X.X, authority=X.X).
Similarity overlap: X%.
Sources: N (N high, N medium, N low).
Cross-references: N topics.
```

For deliberate dispositions, begin the log body with FLAG, REJECT, or
DUPLICATE and record the candidate title, domain, and reason. For unexpected
failures, use a log-only body beginning `ERROR:` and leave the queue unchanged.
If the helper cannot publish safely, surface its HALT result to the caller;
never bypass the lock to write a failure entry.

### 11. Commit on the agentic-brain clone -- NO push

Follow `agentic-brain:library/guide-library.md#publication`.
Use `kind: write` with the topic draft, destination absence in `expected`,
the captured `queue.remove` fingerprint, and log body. The publisher removes
that unchanged, still-first proposed candidate from the current queue and
commits topic, queue, and log together. Concurrent appended candidates remain.
If the selected candidate changed or disappeared, HALT; never substitute the
new head or overwrite an existing topic.

Use `kind: dispose` for FLAG, REJECT, or DUPLICATE with the same `queue.remove`
and log body, but empty `writes` and `expected`. Use `kind: log` with no queue
operation for empty-queue or ERROR outcomes. Do not send whole-queue or index
hashes; unrelated publications and index refreshes do not require redrafting.

No direct append, `git add`, commit, pull, or rebase belongs in this cycle.
The repository watcher (`/opt/repo-tools/watch.py`) owns synchronization; its Brain log is
`/srv/brain/logs/brain-pull.log`. Verify the specific publication reached
GitHub after releasing the helper's lock.

### 12. Retain cycle learnings (when warranted)

As Librarian, retain 1-2 concise, verified lessons on source access or
recurring writing errors in `private-librarian` via the Guide's private
route only when useful beyond this cycle. Skip routine runs.

## Related

- `agentic-brain:governance/template-library.md` -- format, quality gates and Library Topic Checklist
- `agentic-brain:governance/skills/library-reviewer.md` -- reviewer skill (refreshes existing topics)
- `agentic-brain:governance/skills/library-discoverer.md` -- discoverer skill (proposes candidates)
- `agentic-brain:library/guide-library.md` -- pipeline architecture, v2 weights, anchor format
- `agentic-brain:research/insights/library-system.md` -- full system blueprint, scoring rationale
- `agentic-brain:logbook/protocol.md` -- logbook entry format
