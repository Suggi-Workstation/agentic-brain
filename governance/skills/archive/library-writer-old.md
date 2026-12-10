---
name: library-writer
description: "Research and write a library topic file to the agentic-brain (VPS-native dual-option: direct write for VPS agents, SSH transfer for VPS-connected agents -- no clone, no push, the watcher pushes). Follows the write-X pattern with Final Self-Check plus Sub-Checklists for frontmatter, body structure, quality gates, scoring, and file output. Reads governance/template-library.md for the full format specification."
user-invocable: false
disable-model-invocation: false
---

# Library Writer

## What This Skill Does

Guides the writing process of the library pipeline. Receives a candidate
topic title + domain anchor from the discovery queue, performs web
search, synthesizes knowledge, and writes a markdown topic file to the
domain folder. Scores the candidate across 4 dimensions before writing.
For the full format specification with frontmatter schema, body
structure, mandatory sections, quality gates (G1-G12), anti-patterns,
and a complete example, read `governance/template-library.md`. Follow
it exactly.

## When to Invoke

Invoke when a candidate topic is ready from the discovery queue and a
writing cycle is triggered by the cron scheduler. The writer processes
one candidate topic per cycle.

Skip for:
- Topics already covered by an existing file (>= 80% semantic overlap)
- Topics whose weighted score falls below 7.0 (log FLAG or REJECT)
- Domains without an anchor file
- Topics whose sources are too weak to proceed (authority < 3.0 AND
  core match would still not reach 7.0 after accounting for it)
- An empty candidate queue (log to library.log and exit)

## Path Convention -- Dual Platform

The brain working copy lives at `/srv/brain/agentic-brain` on the
fleet VPS. The watcher keeps it in two-way sync with GitHub and
pushes commits. There is NO clone step and NO push step in this
skill.

- **VPS agents** (running on the server, no SSH): every path below is
  a literal filesystem path under `/srv/brain/agentic-brain/`. Write
  files directly and commit as yourself (agents group, no su).
- **VPS-connected agents** (remote machines, e.g. PC or laptop
  agents): read and write through the key door, commit via su:

```bash
# read a brain file
ssh -i "$VPS_SSH_KEY" -p 22 <vps-user>@<vps-tailnet-ip> \
  'cat /srv/brain/agentic-brain/<path>'

# write a brain file from local scratch
cat "<local-scratch>" | ssh -i "$VPS_SSH_KEY" -p 22 <vps-user>@<vps-tailnet-ip> \
  'cat > /srv/brain/agentic-brain/<path>'

# commit (one or more paths)
ssh -i "$VPS_SSH_KEY" -p 22 <vps-user>@<vps-tailnet-ip> \
  'su - hermes -c "cd /srv/brain/agentic-brain && git add <path1> <path2> && git commit -m \"<msg>\" && echo COMMITTED"'
```

Quoting rule: the remote command sits in double quotes; inner quotes
sit in single quotes. A broken quote fails the whole command.

## Final Self-Check -- HARD GATE

Confirm ALL verification sections passed before committing.

- [ ] Procedure completed (read template, pick candidate, read anchor, research, score all 4 dimensions, check similarity, write, log, commit) (PASS / HALT)
- [ ] Frontmatter Sub-Checklist verification: all items confirmed PASS (PASS / HALT)
- [ ] Body Structure Sub-Checklist verification: all items confirmed PASS (PASS / HALT)
- [ ] Quality Gates Sub-Checklist verification: all items confirmed PASS (PASS / HALT)
- [ ] File Output Sub-Checklist verification: all items confirmed PASS (PASS / HALT)
- [ ] `governance/template-library.md` Checklist: all items confirmed PASS (PASS / HALT)
- [ ] Logbook entry written to logbook/library.log (PASS / HALT)
- [ ] Errors logged to logbook/errors.log (if any) (PASS / HALT)
- [ ] Committed on the VPS clone (PASS / HALT)
- [ ] Watcher push verified: AHEAD: 0 or fresh push line in /srv/brain/logs/brain-pull.log (PASS / HALT)

## Procedure

### 1. Locate the brain working copy

VPS agents: `cd /srv/brain/agentic-brain`. The watcher keeps the
clone fresh (<= 1 min behind GitHub). Trust your reads.

VPS-connected agents: no local clone. Every read and write below goes
through the Path Convention commands above.

### 2. Read the format specification

Read `governance/template-library.md`. It defines the body structure
(mandatory sections in order), frontmatter schema (7 fields + 2 optional
auditor fields), quality gates (G1-G12), anti-patterns, and the complete
example. Follow it exactly. Do not substitute your own section order or
naming -- the template is the single source of format truth.

### 3. Pick a candidate topic from the discovery queue

Read `library/candidate-queue.md`. Select the
FIRST candidate with status `proposed` (reading top-to-bottom,
FIFO order). Do NOT skip older candidates to pick higher-scored
ones further down -- the queue is ordered, respect it. Note the
candidate title, domain, and proposed scope.

The candidate's domain and scope are binding. You MUST write to the
exact domain specified in the candidate entry. You MUST NOT change
the domain, redirect to a different domain, or substantially alter
the scope. If you believe the candidate is filed under the wrong
domain, HALT and log to errors.log with your reasoning -- do not
silently redirect.

### 3a. Remove the candidate from the queue

Remove the selected candidate entry from
`library/candidate-queue.md`.

If the queue is empty, log to `logbook/library.log` and exit.

### 4. Read the domain anchor

Read `library/<domain>/anchor-<domain>.md`. This is
the eternal reference against which all topics are measured. The
anchor paragraph, scope (In/Out), and adjacent domain boundary rules
are non-negotiable.

### 5. Research the topic

Perform web search using the domain name + topic title as query terms.
Collect 6+ sources (at least 4 high/medium authority, per template G4). Evaluate source quality:
- **High authority (8-10):** academic papers, reputable publications,
  primary sources, official data.
- **Medium authority (4-7):** reputable blogs, industry publications,
  secondary sources with attribution.
- **Low authority (1-3):** personal blogs, forums, unattributed content.

Synthesize into a coherent topic file following the body structure
defined in `governance/template-library.md`.

### 6. Score the candidate (4 dimensions, v2 weights)

Before writing, score the candidate topic across four dimensions
using a 0.0-10.0 scale:

| Dimension | Weight | What it measures |
|:--|:--|:--|
| Core match | 0.35 | How central is this topic to the domain anchor? |
| Scope fit | 0.35 | Does it fit In scope? Avoid Out scope and adjacent overlap? |
| Knowledge value | 0.20 | Would this compound with existing brain knowledge? |
| Source authority | 0.10 | Are the web sources credible? Rated by the high/medium/low scale above. |

Calculate weighted score: `(core * 0.35) + (scope * 0.35) + (value * 0.20) + (authority * 0.10)`.

- >= 7.0: proceed to write.
- 5.0-6.9: log to library.log with FLAG and the scores. Skip.
- < 5.0: log to library.log with REJECT and suggested redirect domain. Skip.

### 7. Check topic similarity

Scan existing topic files in `library/<domain>/` for semantic overlap
with the candidate topic. Estimate overlap percentage:

- >= 80% overlap: skip. Log DUPLICATE to library.log.
- 50-80% overlap: proceed but cross-reference the existing topic and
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

Write ONLY to the agentic-brain. NEVER write topic files to the
workspace. Follow the body structure and section order specified in
`governance/template-library.md` exactly.

Path (relative to the brain root): `library/<domain>/<topic-slug>.md`

VPS agents write the file directly at
`/srv/brain/agentic-brain/library/<domain>/<topic-slug>.md`.
VPS-connected agents write local scratch, then transfer with the
write command from the Path Convention.

`<topic-slug>`: lowercase kebab-case, max 80 chars, unique within the
domain. Derive from the topic title.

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

If any path fails, remove it from both `links:` frontmatter and
`## See Also` before committing.

### 10. Write logbook entry

Append to `logbook/library.log`. The logbook entry
MUST follow this exact format. Each data field MUST be on its own line.
Do NOT pack multiple fields onto a single line. The archiving system
counts lines, not bytes -- single-line entries defeat line-based
archiving.

```
## [ENT-NNN] | YYYY-MM-DD HH:MM UTC | <agent-name> | library | ref: library/<domain>/<topic-slug>.md | see: <candidate-id>
Wrote topic <title> to <domain>. Weighted score: X.X/10.0
(core=X.X, scope=X.X, value=X.X, authority=X.X).
Similarity overlap: X%.
Sources: N (N high, N medium, N low).
Cross-references: N topics.
```

Increment ENT counter from the last entry in library.log.

Before appending, check whether the file already ends with a blank
line. If the last character is a newline (the file has a trailing
blank line from the previous entry), append directly without adding
another blank line. If it is not, add ONE blank line, then append
your entry. Never add a second blank line -- double gaps between
entries are a format violation.

### 10a. Log errors (if any)

If any step failed or produced unexpected results (score below threshold,
duplicate topic detected, source authority too low, commit conflict),
append to `logbook/errors.log`:

```
## [ENT-NNN] | YYYY-MM-DD HH:MM UTC | <agent-name> | error | ref: library/<domain>/<topic-slug>.md | see: <related-ent-id>
<description of what went wrong, what was expected, and any partial results>
```

Only write to errors.log if something actually failed. Successful writes
and normal pipeline outcomes (FLAG, REJECT, DUPLICATE) go to library.log.
Errors.log is for unexpected failures: file write error, commit
rejection, or any crash.

## Sub-Checklists -- HARD GATE (before commit)

Verify every Sub-Checklist item below. Each maps to a section of
`governance/template-library.md`. HALT on any failure; fix before
committing.

### Frontmatter Sub-Checklist

- [ ] name: lowercase kebab-case, matches filename slug. Unique within the domain. (PASS / HALT)
- [ ] id: exact output from `date -u +'%Y%m%dT%H%M%SZ'` exec call, pasted directly. Does not end in 000000Z (human-rounded = reject). Never manually typed. (PASS / HALT)
- [ ] tier: "library-topic" (PASS / HALT)
- [ ] domain: `<domain-slug>` matching the folder name. Must match one of the 28 domain anchors exactly. (PASS / HALT)
- [ ] author: agent name, capitalized (e.g. Ava, Link, Researcher-1) (PASS / HALT)
- [ ] tags: lowercase, hyphen-delimited, domain-specific. At least 3 tags. (PASS / HALT)
- [ ] links: relative paths from brain root to related library topics or brain artifacts. At least 1 link. (PASS / HALT)
- [ ] audited + audit-score fields OMITTED (PASS / HALT)

### Body Structure Sub-Checklist

- [ ] Title is a level-1 heading making a claim about the topic (G1). Something a reader can agree or disagree with. (PASS / HALT)
- [ ] Opening paragraph summarizes the topic in 2-3 sentences. A reader with no domain knowledge understands what this topic is and why it matters. (G2) (PASS / HALT)
- [ ] `## Background` section present and contains substantive content -- at least 500 words (G12) (PASS / HALT)
- [ ] `## Core Concepts` section present and contains the essential ideas. Title MAY vary by domain (e.g. `## Core Biases by Category`, `## Core Principles`) but the section MUST exist. Contains substantive content -- at least 1000 words. (G12) (PASS / HALT)
- [ ] `## Evidence` section present with empirical support, research findings, or case studies. Title MAY vary (e.g. `## Evidence and Research Foundation`) but MUST exist. Contains substantive content -- at least 750 words. (G12) (PASS / HALT)
- [ ] `## Implications` section present -- why the topic matters, practical application. Contains substantive content -- at least 750 words. (PASS / HALT)
- [ ] Domain-specific body sections (if any) positioned correctly: between Core Concepts and Evidence. Each must contain substantive, domain-relevant content. (PASS / HALT)
- [ ] Optional supplementary sections (if any: Common Pitfalls, Criticism, Practical Frameworks, etc.) positioned correctly between Implications and Sources. Each must contain substantive content. (PASS / HALT)
- [ ] `## Sources` section present with 6+ sources, each annotated with authority rating (high/medium/low). At least 4 of 6+ are high or medium. (G4) (PASS / HALT)
- [ ] `## See Also` section present with 1+ cross-reference to a related library topic or brain artifact (G5) (PASS / HALT)
- [ ] Section order enforced: Background -> Core Concepts -> (domain sections) -> Evidence -> Implications -> (optional) -> Sources -> See Also (G11) (PASS / HALT)
- [ ] No content follows `## See Also` (G11) (PASS / HALT)

### Quality Gates Sub-Checklist

- [ ] G1 (Title Makes a Claim): PASS. Level-1 heading is something a reader can agree or disagree with. Not a label. (PASS / HALT)
- [ ] G2 (Opening Paragraph Self-Contained): PASS. Reader with no domain knowledge understands the topic and why it matters from the opening alone. (PASS / HALT)
- [ ] G3 (Every Claim Sourced): PASS. Every factual claim traces to a source in Sources. Synthesized claims labeled as such. No orphan facts. (PASS / HALT)
- [ ] G4 (Sources Have Authority Ratings): PASS. Every source has [high], [medium], or [low]. At least 4 of 6+ sources are high or medium. (PASS / HALT)
- [ ] G5 (Cross-references Exist): PASS. At least 1 link to a related library topic or brain artifact. (PASS / HALT)
- [ ] G6 (Domain Anchor Compliant): PASS. Topic stays within the domain anchor's In scope and avoids Out scope. Verified by reading anchor-<domain>.md. Written domain matches the candidate's Domain field exactly. A candidate for law-regulation MUST produce a file at library/law-regulation/<slug>.md, not any other domain. (PASS / HALT)
- [ ] G7 (Topic Similarity Checked): PASS. Candidate checked against existing topics. Overlap < 80%. Estimate recorded. (PASS / HALT)
- [ ] G8 (Frontmatter Complete): PASS. All 7 required fields present (name, id, tier, domain, author, tags, links). id from date command, not human-rounded. (PASS / HALT)
- [ ] G9 (Formatting Rules): PASS. ASCII-only (zero non-ASCII characters), lowercase slugs/tags, hyphens not underscores. (PASS / HALT)
- [ ] G10 (Output Destination Correct): PASS. File written ONLY to library/<domain>/<topic-slug>.md. NOT the workspace. (PASS / HALT)
- [ ] G11 (Section Order): PASS. Mandatory sections present and in correct sequence. No content after See Also. (PASS / HALT)
- [ ] G12 (Mandatory Section Quality): PASS. Each mandatory section (Background, Core Concepts, Evidence, Implications) contains substantive content. Background >= 500 words; Core Concepts >= 1000 words; Evidence >= 750 words; Implications >= 750 words. Verified by word count on extracted section text. Not a single sentence, not a placeholder. (PASS / HALT)

### File Output Sub-Checklist

- [ ] File named: lowercase kebab-case slug, matching topic title. Max 80 chars, unique within domain. (PASS / HALT)
- [ ] Written ONLY to library/<domain>/ (relative to brain root). (NOT workspace, NOT any other path) (PASS / HALT)
- [ ] ASCII-only: zero non-ASCII characters in the file (G9) (PASS / HALT)
- [ ] Candidate removed from candidate-queue.md (PASS / HALT)
- [ ] Candidate selected FIFO: first `proposed` entry from top of queue in order, not score-sorted (PASS / HALT)
- [ ] Domain fidelity: written topic's domain matches the candidate's Domain field exactly. Verify: candidate-queue.md Domain field vs. actual output path. (PASS / HALT)
- [ ] Logbook entry format: each data field (score, similarity, sources, cross-references) on its own line, matching the step 10 example exactly (PASS / HALT)
- [ ] Logbook entry properly separated: exactly one blank line between this entry and the previous. Verify: the line before the new `## [ENT-` header is blank, and the line before that is NOT blank (it is the previous entry's last content line). No double gaps, no merged entries. (PASS / HALT)
- [ ] Committed on the VPS clone: only this cycle's paths staged. Never `git add -A` in the shared clone. (PASS / HALT)
- [ ] Watcher push verified: AHEAD: 0 or fresh push line in /srv/brain/logs/brain-pull.log (PASS / HALT)

### 11. Commit on the VPS clone -- NO push

The watcher pushes within 1 min and reindexes. Verify after ~1 min:
`AHEAD: 0`, or a fresh push line in /srv/brain/logs/brain-pull.log.

VPS agents:

```bash
cd /srv/brain/agentic-brain
git add library/<domain>/<topic-slug>.md library/candidate-queue.md logbook/library.log
git diff --cached --stat   # verify ONLY your paths are staged
git commit -m "library: write <topic-slug> to <domain>"
```

VPS-connected agents: run the same commands through the commit
command in the Path Convention.

NEVER `git add -A` in the shared clone -- it stages other agents'
in-progress files. Stage only this cycle's paths.

## Related

- `governance/template-library.md` -- full format specification, mandatory body sections, quality gates G1-G12, anti-patterns, complete example
- `governance/skills/external/library-auditor.md` -- auditor skill (legacy clone-pattern version; reviews written topics)
- `governance/skills/library-discoverer.md` -- discoverer skill (proposes candidates)
- `library/guide-library.md` -- pipeline architecture, v2 weights, anchor format
- `research/insights/library-system.md` -- full system blueprint, scoring rationale
- `logbook/protocol.md` -- logbook entry format
