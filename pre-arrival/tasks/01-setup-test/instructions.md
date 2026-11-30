# Clone, Run, Add, Push, PR

This setup test proves Git, `gh`, `uv`, and Python all work on your machine and guides you through a common collaborative project routine with GitHub.

## Where to put your repositories

Having some kind of consistent structure for where you save your repositories is going to save you a lot of headaches down the road. If you don't have one already, I'd recommend adopting the one I use, which is just having a directory called `repos` in my `$HOME` directory.

- On a Windows/WSL machine, `$HOME` looks like it does on Linux: `/home/` followed by your WSL username. In the terminal, `~` is shorthand for it, so I keep all of my repositories in `~/repos/`, and my copy of these materials is saved to `~/repos/sicss-pre-arrival`.
- On a macOS machine, `$HOME` functions similarly but leads to a different location: `/Users/` followed by your Mac username. `~` works the same way there, so on my Mac laptop the same copy is saved at `~/repos/sicss-pre-arrival`.

## Steps

### 1. Clone the repo and enter the new directory

Open a WSL or macOS terminal, create your `repos` directory if you don't have one yet, and clone the repository into it. Your SICSS location's organizers will invite you to their private repository on GitHub; accept the invitation GitHub emails you before running these commands.

```bash
# Create a repos directory in $HOME (if needed) and enter it
mkdir -p ~/repos
cd ~/repos

# Clone the repository and enter it
git clone https://github.com/{owner}/{repo}.git
cd {repo}
```

My recommendation would be to open a VS Code window at this point, in this directory. If you followed the commands above, you should only need to run `code .` in the terminal (the `.` means "the current directory") and a new VS Code window should open inside that directory, allowing you to examine its structure and files more easily, and giving you access to all the tools and extensions VS Code offers. This also lets you use VS Code's [integrated terminal](https://code.visualstudio.com/docs/terminal/basics) inside that directory and you can run the remaining commands from there.

### 2. Install the project's dependencies

This command will use `uv` to install several commonly used computational social science (CSS) packages listed in `pyproject.toml`. By default, it should create a new virtual environment folder (`.venv/`) in the directory. Also by default (and included in our `.gitignore` file), Git will ignore this directory: we don't want to track every file of every installed package, just enough information to redownload them (i.e., the contents of `pyproject.toml`).

```bash
uv sync
```

### 3. Run the setup test

This command runs a script within your new `uv` environment. It will require you to pass your **lowercase GitHub handle** in a script argument called `--output`:

```bash
uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output your-github-handle
```

This script checks your platform, Git, `gh`, `uv`, Python, the core libraries, and VS Code's `code` command, prints `All set!` when everything works (or tells you what to fix if something is missing), and saves a report to `pre-arrival/tasks/01-setup-test/participants-output/your-github-handle.txt`. Naming the file after your handle lets us check that everyone has completed the setup. If you run it without `uv`, it stops with an error telling you to use `uv run`. If you get a file not found error, you probably aren't in the main repo directory.

### 4. Create a new branch and commit your report

We want to see your report to ensure that your system is all set up, so the last step is to save it into Git and share it on your SICSS location's GitHub repository. To do this, you'll want to create a **branch** (a separate line of work) for your changes, **commit** your changes to that branch and push it to the GitHub repo, and then open a **pull request** asking us to merge your branch into the `dev` branch. This is a recipe you'll follow constantly as a computational social scientist, and it is great for creating a review surface for you, your colleagues, or language models.

To complete this step, you'll need to run each command below, **replacing `your-github-handle` with your actual handle every time it appears** — in this step and the next.

**Create a new branch.** A branch is your own copy of the project's history where you can make changes without affecting everyone else's work on `main` (the standard default branch). Committing to the main branch is a very bad practice, and you can find a bunch of (mostly low-tier) [memes](https://www.reddit.com/r/ProgrammerHumor/comments/pqbyyi/im_not_good_with_the_git/) about it online. 

The following command creates a new branch named `setup-test/your-github-handle` and switches you onto it. You should swap in your actual GitHub handle *before* running it.

```bash
git checkout -b setup-test/your-github-handle
```

**Stage your report.** "Staging" tells Git exactly which files to include in your next commit (a snapshot of the current state of the repo). Here we stage just your report file:

```bash
git add pre-arrival/tasks/01-setup-test/participants-output/your-github-handle.txt
```

**Commit with a message.** A commit is a saved snapshot of the staged changes, labeled with a short message describing what you did:

```bash
git commit -m "add setup test report for your-github-handle"
```

### 5. Push your branch and open a PR

#### Push to the remote

So far your commit exists only on your laptop. "Pushing" uploads your branch to the **remote** — the copy of the repo hosted on GitHub. `origin` is the default name Git gives that remote (it points at the GitHub repo you cloned). The `-u` flag links your local branch to it so future `git push`/`git pull` commands know where to go:

```bash
git push -u origin setup-test/your-github-handle
```

#### Open a pull request (PR)

A pull request asks the project maintainers to review your branch and merge it into the `dev` branch. It's how changes get proposed and discussed on GitHub. You can open one in either of two ways:

- **On the website:** after pushing, GitHub prints a link in your terminal — open it and click **Create pull request**. (You can also go to the repo page on GitHub and click the **Compare & pull request** button that appears for your branch.) Make sure the **base** branch is set to `dev`, not `main`. For a longer walkthrough with screenshots, see GitHub's official guide on [creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request).

- **With `gh`:** create it straight from your terminal, filling the title and description from your commit and targeting `dev`:
    ```bash
    gh pr create --fill --base dev
    ```

Once the PR is open, we will get a notification and you're done! We'll review the PR and either suggest changes if it needs them, ask a follow-up if something seems off, or accept it. If all of this was easy for you — feel free to look at the other open PRs and try to help your peers out, or push changes to our guides that you think would help improve them (e.g., if we missed a detail).
