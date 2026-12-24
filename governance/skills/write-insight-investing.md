---
name: write-insight-investing
description: "Use when writing an investing insight: a self-contained manual of an investing system, pipeline, or craft lesson."
user-invocable: true
disable-model-invocation: false
---

# Investing Insight Writing

## What This Skill Does

Guides writing an insight to the investing-hub. This skill holds the
PROCEDURE (Feynman loop, read template, write, verify, commit).
The format SPECIFICATION and the compliance checklist live in
`investing-hub:governance/template-insights.md` -- that file is the validator.
This skill references its Insight Checklist as the format gate and does
not restate its items (R8: reference, never duplicate).

## When to Invoke

Invoke when an investing subject -- a database, screening pipeline,
valuation engine, Investing Hub page, data feed, framework's engineering,
or durable investing craft lesson -- needs a standalone reference that any
agent can follow without other context. An insight is a self-contained
manual or blueprint of that subject as it is now; its body follows the
subject (see the template).

Skip for:
- A single session's learning (that is a reflection)
- A company deep dive (that is a company report)
- A subject outside investing (that is a brain insight)
- Unsourced opinions
- A subject that already has an insight -- update that insight instead

## Final Self-Check -- HARD GATE

Confirm ALL items before committing.

- [ ] Procedure completed (Feynman loop, read template, write, verify, commit) (PASS / HALT)
- [ ] Template read before writing: `template-insights.md` opened in step 3 and followed (PASS / HALT)
- [ ] `README.md` (the repo map) read with the template before writing (PASS / HALT)
- [ ] Prior work searched in investing-hub; an existing insight on the subject updated in place instead of a second one (PASS / HALT)
- [ ] File written to the investing-hub clone on the VPS (`insights/`) (PASS / HALT)
- [ ] Live check done: every path, table, figure, and behavior verified this session; `scripts/validate-ids.sh` passes on the file (PASS / HALT)
- [ ] Template validator gate: `template-insights.md` Insight Checklist -- all items confirmed PASS (PASS / HALT)
- [ ] Only intended files committed; Git author and committer match your name/email; no manual push (PASS / HALT)

## Procedure

### 1. Run the Feynman Loop

Before any research or writing, invoke the `loop-feynman` skill.
Complete every step. The blank page (Step 1) MUST precede any
source consultation (Step 3). An agent without that skill follows
`agentic-brain:governance/skills/loop-feynman.md` as written.

### 2. Determine if an insight is warranted

An insight is warranted when an investing subject needs a standalone
reference any agent can follow without other context. If an insight on
the subject already exists, update it in place and keep its `id`; never
write a second one.

Before writing, search investing-hub for prior work (`query-investing-vps`
or `suggi_vps_db` `repo_search`, scope `investing`): insights, frameworks,
screening guides, and company reports on the subject. When the insight
draws on artifacts that carry a `status:`, close the ones it supersedes,
implements, or resolves in the same commit (never invented decisions --
see the template's chain-closure rule).

### 3. Read the format specification and the repo map

Read `investing-hub:governance/template-insights.md` BEFORE writing. ALSO
read `investing-hub:README.md` -- the repo map. It tells you which folder
owns which content and what stays out of git. The template defines the
frontmatter schema, the privacy boundary, the body guidance, and the
complete Insight Checklist. That checklist is the format gate for this
skill. Follow it exactly.

### 4. Generate the ID

Run `date -u +'%Y%m%dT%H%M%SZ'` and capture the output:

```bash
date -u +'%Y%m%dT%H%M%SZ'
```

Paste the exact output into the `id:` field in the frontmatter.
Never type the ID digits by hand. The exec output is authoritative.
An update to an existing insight keeps its `id`.

### 5. Write the artifact

Write ONLY to the investing-hub. NEVER leave artifacts in the workspace.
The repo is private and lives only on the VPS: write directly to
`/srv/investing/investing-hub/insights/<file>.md`, where `<file>` is
`YYYY-MM-DD_<author>_<short-slug>` per the template's Naming Convention.

Outside sources go into a numbered list under `## Sources`. Before the commit move
that list into its own file with the command in the template's Sources section and
stage both files.

### 6. Verify live

Re-read the file. Check every path, table, view, endpoint, count, and
behavior it names against the live system in this session. Then:

```bash
cd /srv/investing/investing-hub
LC_ALL=C grep -nP '[^\x00-\x7F]' insights/<file>.md
bash scripts/validate-ids.sh insights/<file>.md
```

PASS: the grep prints nothing and the validator reports no error.

### 7. Commit on the investing-hub clone -- NO push

Run on the VPS. Stage only your artifact paths and check the staged diff before committing:

```bash
cd /srv/investing/investing-hub
git add <artifact-paths>
git diff --cached --stat
```

Commit with your own Git name and email. Do not change repository or global settings.

```bash
AGENT_NAME="<your Git name>"
AGENT_EMAIL="<your Git email>"
env GIT_AUTHOR_NAME="$AGENT_NAME" GIT_AUTHOR_EMAIL="$AGENT_EMAIL" \
    GIT_COMMITTER_NAME="$AGENT_NAME" GIT_COMMITTER_EMAIL="$AGENT_EMAIL" \
    git commit -m "insight: <short-slug>"
```

Use the returned commit hash to verify both identities. HALT on a mismatch.

```bash
git show -s --format='Author: %an <%ae>%nCommitter: %cn <%ce>' <commit-sha>
```

Do not push: this repository stays on the server, and the watcher only indexes it.
PASS: the exact commit is on `main` and `git status --short` lists none
of your paths.

## Related

- `investing-hub:governance/template-insights.md` -- format specification and compliance validator
- `investing-hub:README.md` -- repo map and house rules
- `agentic-brain:governance/skills/write-insight.md` -- insights outside investing
- `agentic-brain:governance/skills/loop-feynman.md` -- Feynman Loop (prerequisite for all artifact writing)
