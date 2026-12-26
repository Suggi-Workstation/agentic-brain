---
name: repo-write-vps
description: "Use when writing or committing files in the Brain, Research or investing-hub clone on the VPS."
user-invocable: true
disable-model-invocation: false
---

# Repo Write (VPS)

## When to Invoke

Use for writing, committing, and verifying work in an existing
watcher-managed VPS repository. If the task requires a dedicated publisher,
follow that publication procedure instead.

## Repositories

| Clone | Commit ends |
|:--|:--|
| `/srv/brain/agentic-brain` | Published: the watcher pushes it to GitHub |
| `/srv/research/agentic-research`, `/srv/investing/investing-hub` | On this server: indexed, never pushed |

## Procedure

1. Select the requested repository's existing VPS clone. Run commands as
   its owner, directly or through your approved connection. Replace all
   placeholders before execution.

   ```bash
   REPO="<absolute target repository path>"
   cd "$REPO"
   git rev-parse --show-toplevel
   git branch --show-current
   find /srv/*/logs/*-index.log -mmin -5
   ```

   Confirm the target path and main branch, and that the last command
   lists the clone's index log (its watcher runs). HALT if the target is
   unconfirmed or its log is missing. Do not create another clone.
2. Read the target files and repository instructions. Make only authorized
   changes. Follow its artifact format; preserve existing document authorship.
3. Verify ASCII and required repository checks. Match permissions to sibling files.
4. Stage only your paths. Inspect the staged diff; HALT on unrelated work.

   ```bash
   git add -- <artifact-paths>
   git diff --cached --stat
   ```

5. Commit with your own Git name and email. Do not change repository or
   global Git settings.

   ```bash
   AGENT_NAME="<your Git name>"
   AGENT_EMAIL="<your Git email>"
   env GIT_AUTHOR_NAME="$AGENT_NAME" GIT_AUTHOR_EMAIL="$AGENT_EMAIL" \
       GIT_COMMITTER_NAME="$AGENT_NAME" GIT_COMMITTER_EMAIL="$AGENT_EMAIL" \
       git commit -m "<type>: <message>"
   ```

6. Use the returned commit hash to verify both identities. HALT on a
   mismatch; do not rewrite history.

   ```bash
   git show -s --format='Author: %an <%ae>%nCommitter: %cn <%ce>' <commit-sha>
   ```

7. Never push manually or force a watcher run. Verify after the watcher's
   next tick; if pending, wait for another tick and check again.

   Brain:

   ```bash
   git fetch origin
   git merge-base --is-ancestor <commit-sha> origin/main
   ```

   Research and Investing: they have no GitHub copy, so there is
   no `origin` to compare with. Confirm the commit on local `main`, then `OK --` from the
   freshness check in `query-research-vps` or `query-investing-vps`.

   ```bash
   git merge-base --is-ancestor <commit-sha> main
   ```

8. Remove only your temporary files after successful verification.

## Verification -- PASS / HALT

- [ ] Target clone, main branch, and its running watcher confirmed.
- [ ] Authorized paths only; ASCII, repository checks, and permissions pass.
- [ ] Staged diff and exact commit contain only the intended changes.
- [ ] Commit author and committer match your name/email; Git settings unchanged.
- [ ] Brain: exact commit is on origin/main after the watcher's push.
- [ ] Research or Investing: exact commit is on local main and the index reads `OK --`.
- [ ] Task-owned temporary files cleaned; unrelated files untouched.

PASS requires every applicable check. Otherwise HALT and report the failed check.
