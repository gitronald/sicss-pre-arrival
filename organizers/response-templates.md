# Response Templates

Replies for the common cases when [reviewing setup tests](reviewing-setup-tests.md).
Swap in `{handle}` (the participant's lowercase GitHub handle), `{branch}`
(their branch name), and any values quoted from their report. When one pull
request has several issues, praise once at the top, then give one section per
issue, numbered.

Links to the guides are full URLs, since relative links don't work in a pull
request comment. Replace `{owner}/{repo}` in each with your SICSS location
repository's owner and name.

## Clean: approve

> Nice work! Everything checks out.

## Personal email instead of noreply: mention only

> Nice work, everything checks out! One thing to consider: your Git email is
> set to a personal address. You could switch it to your
> [GitHub noreply address](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference#your-noreply-email-address)
> to keep it private, as covered in our
> [Install and Configure Git](https://github.com/{owner}/{repo}/blob/main/pre-arrival/getting-started/01-install-git.md)
> guide, but it's up to you.

## `code` command not on PATH

> Hi @{handle}, nice work. Your report is almost perfect: Git, `gh`, `uv`,
> Python, and all the core libraries check out, and the branch, file, and commit
> follow the instructions exactly. The one missing piece is the `code` command:
> your report shows `code: not found on PATH`.
>
> The fix is quick: open VS Code, press `Cmd+Shift+P`, and run **"Shell
> Command: Install 'code' command in PATH"** (see our
> [VS Code guide](https://github.com/{owner}/{repo}/blob/main/pre-arrival/getting-started/04-install-vscode.md)).
> Then rerun the setup test from your branch and push the update. It will show
> up on this pull request automatically:
>
> ```bash
> uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output {handle}
> git add pre-arrival/tasks/01-setup-test/participants-output/{handle}.txt
> git commit -m "update setup test report for {handle}"
> git push
> ```

## VS Code running from AppTranslocation (macOS)

> Your report shows VS Code running from a temporary "AppTranslocation" path,
> which usually means it is launching from the downloaded disk image rather than
> being installed. To fix it, drag **Visual Studio Code.app** into your
> **Applications** folder, then rerun **"Shell Command: Install 'code' command
> in PATH"** from inside VS Code (`Cmd+Shift+P`) so the `code` command doesn't
> break later. Rerun the setup test and push the update to this branch so we
> can confirm it worked.

## Placeholder pull request title

> The pull request's title still has the placeholder. You can edit it on this
> page to `add setup test report for {handle}`.

## Unset Git identity

> One thing to fix before we merge: your **Git identity isn't configured
> yet**. Your report shows:
>
> ```
> user.name:  (not set)
> user.email: (not set)
> ```
>
> Because of that, Git used an auto-generated identity for your commit, which
> GitHub can't link to your account, so this commit (and any future ones) won't
> be attributed to you.
>
> The fix is the one-time setup from our
> [Install and Configure Git](https://github.com/{owner}/{repo}/blob/main/pre-arrival/getting-started/01-install-git.md)
> guide. We recommend your
> [GitHub noreply email address](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference#your-noreply-email-address),
> which keeps your personal email private. Swap your details into the
> placeholders:
>
> ```bash
> git config --global user.name "Your GitHub username"
> git config --global user.email "ID+USERNAME@users.noreply.github.com"
> ```
>
> Then, from the repository on your `{branch}` branch (`git status` shows which
> branch you're on), rerun the setup test and push the report as a new commit:
>
> ```bash
> uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output {handle}
> git add pre-arrival/tasks/01-setup-test/participants-output/{handle}.txt
> git commit -m "update setup test report for {handle}"
> git push
> ```
>
> The new commit will show up on this pull request automatically, so there's
> no need to open a new one.

## Repository under /mnt/c (WSL)

> There's one change we'd like before we merge. Your report shows the
> repository on the **Windows side of the filesystem**, reached through WSL's
> mount:
>
> ```
> {their /mnt/c path from the report}
> ```
>
> Crossing that boundary is
> [much slower](https://learn.microsoft.com/en-us/windows/wsl/filesystems#file-storage-and-performance-across-file-systems)
> than working inside the Linux filesystem, and it can cause file-permission and
> line-ending problems with Git. Keeping the repository in your **Linux home
> directory**, as in
> [Where to put your repositories](https://github.com/{owner}/{repo}/blob/main/pre-arrival/tasks/01-setup-test/instructions.md#where-to-put-your-repositories),
> will make Git, `uv`, and Python noticeably faster.
>
> Clone a fresh copy into your WSL home, reinstall the environment there, and
> rerun the setup test from it:
>
> ```bash
> mkdir -p ~/repos
> cd ~/repos
> git clone https://github.com/{owner}/{repo}.git
> cd {repo}
> uv sync
> git checkout {branch}
> uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output {handle}
> git add pre-arrival/tasks/01-setup-test/participants-output/{handle}.txt
> git commit -m "update setup test report for {handle}"
> git push
> ```
>
> Once we see the updated report, with paths under `/home/...`, we'll merge it.
> After you've confirmed the new copy works, you can delete the old one:
> everything that matters is already on GitHub.

## Accidental commit to `main`

> One heads-up: it looks like you accidentally added {what they added} to
> `main`, most likely by clicking **Configure** on one of the suggested
> workflows in the repository's **Actions** tab, which commits the file
> straight to `main`. No worries, and nothing you need to do: we've removed it
> from `main` and `dev`. Please don't re-add it. It's a good real-world example
> of why committing straight to `main` on a shared repository is risky:
> branches and pull requests, like the one you've opened here, are the way to
> go.
