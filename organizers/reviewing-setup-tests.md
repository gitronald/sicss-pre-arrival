# Reviewing Setup-Test Pull Requests

Each participant finishes the [setup test](../pre-arrival/tasks/01-setup-test/instructions.md)
by opening a pull request against `dev` with their report. For many, it is their
first pull request ever, so the review is also teaching: encourage, explain the
*why*, give exact commands to run, and link to the guides. Never ask a beginner
to amend, rebase, or force-push. The fix is always to correct the setup, rerun
the test, make a new commit, and run a plain `git push`.

The commands below assume you're in a clone of your SICSS location repository,
with `gh` logged in.

## Find who hasn't submitted

```bash
./organizers/missing-setup-tests.sh $(cat ~/handles.txt)
```

It lists every handle with no pull request touching
`pre-arrival/tasks/01-setup-test/participants-output/`. Organizers and test
accounts may also open pull requests; leave them out of the handle list.

To see what's open:

```bash
gh pr list --state open --json number,title,author,headRefName,baseRefName,files --limit 100
```

## Check each pull request

A pull request is ready to merge when it has:

1. **Base branch `dev`**, not `main`.
2. **Exactly one file**:
   `pre-arrival/tasks/01-setup-test/participants-output/{handle}.txt`, named
   after the participant's lowercase GitHub handle. Extra files that are also
   in `git log origin/main ^origin/dev` came from `main` being ahead of `dev`,
   not from the participant (see [Keep `dev` and `main` in step](#keep-dev-and-main-in-step)).
3. **A complete report**: every section present, every core library `ok`, and
   `gh` logged in as the same handle as the file name.
4. **A Git identity**: `user.name` and `user.email` filled in, and the commit
   linked to their GitHub account. An unlinked commit shows an empty `login`:

   ```bash
   gh pr view {number} --json commits --jq '.commits[] | {oid: .oid[0:7], authors: [.authors[] | {name, email, login}]}'
   ```

5. **The repository in a sensible place**: on WSL, paths in the report should
   be under `/home/...`. A clone under `/mnt/c/...` works across the
   Windows/Linux boundary, which is slow and causes permission and line-ending
   problems.
6. **VS Code's `code` command on PATH.** On macOS, a `code` path under
   `/private/var/folders/.../AppTranslocation/...` means VS Code is running from
   the downloaded disk image rather than being installed.

`branch: main` in the report is expected: the instructions run the test before
creating the branch.

**Hold for a fix** (request changes): a wrong file name or path, missing
report sections, a failed check (including a missing `code` command), an unset
Git identity, or a clone under `/mnt/c`.

**Mention only** (approve anyway): a personal rather than noreply Git email,
the branch name's case, the pull request's title (including a leftover
`your-github-handle`), and the commit message's wording.

## Write the feedback

Match the length to the pull request. A clean one gets a single line: "Nice
work! Everything checks out." Save structure for pull requests that need a fix:
a greeting and specific praise, then the issue stated with evidence from their
own report, then the fix as commands they can copy, then what happens next
("the new commit shows up on this pull request automatically").

End on the fix. Don't add a sign-off pointing to office hours or "let me know
if you need help": the last thing a participant reads should be the step they
need to take.

[Response templates](response-templates.md) has replies for the common cases.
Adapt them with the participant's actual values: their path, their branch, and
their handle.

## Post a review

Use GitHub's review feature, not a plain comment. A review carries the approved
or changes-requested state along with the text, and it models the workflow the
task teaches. Assign yourself first, so others can see the pull request is being
handled:

```bash
# Clean, or mention-only: approve
gh pr edit   {number} --add-assignee @me
gh pr review {number} --approve --body "Nice work! Everything checks out."

# Needs a fix: request changes, with a longer reply drafted in a file
gh pr edit   {number} --add-assignee @me
gh pr review {number} --request-changes --body-file {reply-file}.md
```

- **If the reply asks for any change, request changes**, even a small one. An
  approval says "ready to merge" and contradicts the request.
- **Assign, don't request a review.** GitHub clears a review request as soon as
  that reviewer submits, while an assignment stays on a pull request that waits
  days for a fix.
- **Post one review, not a comment plus a review.** Both show in the timeline
  the same way, so posting both is redundant and notifies the participant twice.
- **To correct a review after posting**, edit it rather than stacking a new one:

  ```bash
  gh api repos/{owner}/{repo}/pulls/{number}/reviews --jq '.[] | {id, state, user: .user.login}'
  gh api repos/{owner}/{repo}/pulls/{number}/reviews/{review-id} -X PUT -F 'body=@{reply-file}.md'
  ```

## Merge

```bash
gh pr merge {number} --merge --delete-branch
```

- **Use merge commits**, never squash or rebase. Squashing rewrites the
  participant's commits out of history, which undercuts the exercise, and
  leaves their local branch looking unmerged, a confusing trap for a beginner
  who reuses it later.
- **Merge clean pull requests promptly.** Hold the others until the updated
  report lands on the same pull request.
- **Delete the participant's branch after merging** (`--delete-branch`), and
  only for merged pull requests.
- **After merging a batch, bring `main` up to date with `dev`** using a merge
  commit (`git merge --no-ff dev` on `main`, then push).

## Keep `dev` and `main` in step

- **`main` ahead of `dev`.** Participant pull requests into `dev` then show the
  missing commits as if they were theirs. Get those commits into `dev`; never
  ask participants to rebase. Their diffs shrink on their own once `dev`
  catches up. To check:

  ```bash
  git fetch origin main dev --quiet
  git log --oneline origin/main ^origin/dev   # commits on main missing from dev
  ```

- **Stray commits on `main`.** Participants have write access, and GitHub's
  Actions tab offers one-click commits of starter workflows straight to `main`.
  Remove one with `git revert` on a branch, merged through `dev` and then into
  `main`. Never rewrite history: participants' clones already hold the commit,
  and a revert turns their copy into a harmless no-op. The
  [push check](../.github/workflows/check-pushes.yml) flags these pushes
  with a red X.
- **A stale Files tab.** GitHub caches a pull request's diff and lags after
  `dev` changes. Check with git instead:

  ```bash
  git merge-base origin/dev origin/{their-branch}
  git merge-tree $(git merge-base origin/dev origin/{their-branch}) origin/dev origin/{their-branch}
  ```

- **Placeholder reports.** Look in `participants-output/` for files not named
  after a participant, such as `your-github-handle.txt` from someone who ran the
  test without swapping in their handle. Find how one landed with
  `git log --all --full-history -- {path}`, and remove it through `dev`.
