# SICSS Pre-arrival Materials

Setup guides and a hands-on setup test that get participants' laptops ready
**before** a [Summer Institute in Computational Social Science](https://sicss.io)
(SICSS) begins, so time at the institute goes to computational social science
instead of installing software.

Developed for SICSS-Stanford 2026 (August 10-21, 2026, at Stanford
University) and shared so other SICSS locations, and anyone running a similar
workshop, can reuse them.

## What's here

- [`pre-arrival/README.md`](pre-arrival/README.md): the participant-facing
  guide, and the place to start.
- [`pre-arrival/getting-started/`](pre-arrival/getting-started/): step-by-step
  setup for macOS and Windows (WSL), then Git, the GitHub CLI (`gh`), uv and
  Python, and VS Code.
- [`pre-arrival/tasks/01-setup-test/`](pre-arrival/tasks/01-setup-test/): a
  task in which participants clone their SICSS location repository (see below),
  install its Python environment with `uv sync`, run `setup-test.py` to check
  their tools, and open a pull request with the report it writes.
- `pyproject.toml`: the Python environment the setup test checks
  (numpy, pandas, polars, matplotlib, requests, and jupyter).
- [`organizers/`](organizers/): tools for organizers, covered in the steps
  below: a message asking participants for their GitHub handles, scripts to
  invite them and to list who hasn't submitted the setup test, and a guide
  to reviewing setup-test pull requests.

## Who it's for

Participants with little or no command-line experience. The guides assume a
Mac or a Windows machine running WSL. The setup test also gives participants
practice with the Git and GitHub routine that a SICSS group project relies on:
branches, commits, and pull requests.

## Adopting it for your SICSS location

SICSS runs as a network of partner locations, each hosting its own institute.
These materials assume your location keeps a **SICSS location repository**: a
GitHub repository the organizers create and share with that year's
participants, who clone it, work in it, and open pull requests against it. The
materials here become its starting contents.

1. **Create your SICSS location repository**
   1. Click
      [this link](https://github.com/new?template_name=sicss-pre-arrival&template_owner=gitronald)
      (or the green **Use this template** button at the top right of this
      repository's page, next to the **Star** count, then **Create a new
      repository**), and set the new repository to **Private**.
   2. Keep it private because it's where participants learn Git and GitHub
      together, so their mistakes, questions, and review comments shouldn't be
      public. The project ideas, drafts, and resources shared in it are works
      in progress, too.
   3. Create a `dev` branch. Participants open their pull requests against
      `dev`, which keeps `main` clean.
2. **Update the template files**
   1. In the [setup-test instructions](pre-arrival/tasks/01-setup-test/instructions.md),
      replace `{owner}` and `{repo}` in the clone command, braces included,
      with your repository's owner and name, so participants can copy it as
      is. For example, for our 2026 location's repository I used `gitronald`
      as the owner and `sicss-stanford-2026` as the name.
   2. In the push check, a GitHub Actions workflow at
      [`.github/workflows/check-pushes.yml`](.github/workflows/check-pushes.yml),
      replace the handle in `ORGANIZERS` with your organizers' GitHub handles.
      The push check is described in detail below.
   3. In the [participant guide](pre-arrival/README.md), fill in the
      "Getting help" section with your location's office hours and
      channels, and list any tasks you add under "Tasks".
   4. If you use other packages, add them to [`pyproject.toml`](pyproject.toml).
   5. To move to a newer Python than 3.14, change the version in
      `pyproject.toml`, `.python-version`, and the
      [uv and Python guide](pre-arrival/getting-started/03-install-uv-python.md).
3. **Add participants**
   1. Collect their GitHub handles ahead of time, in an acceptance email or
      pre-arrival survey, for example. Participants can't see anything in the
      repository until they're invited, so the
      [GitHub account message](organizers/github-account-message.md) is for
      pasting into that email: it asks them to create an account if needed
      and send their handle. Keep the handles in a file outside the
      repository, one per line, such as `~/handles.txt`.
   2. Add them as collaborators with write access, so they can push branches
      and open pull requests:

      ```bash
      ./organizers/add-collaborators.sh $(cat ~/handles.txt)
      ```

      [`add-collaborators.sh`](organizers/add-collaborators.sh) checks that
      every handle exists before inviting anyone, so a typo can't invite a
      stranger. You can also add people one at a time under **Settings >
      Collaborators**.
   3. Each participant must accept the invitation GitHub emails them before
      they can clone the repository.

Each participant's report lands in
`pre-arrival/tasks/01-setup-test/participants-output/<github-handle>.txt`, so
the open pull requests show who has finished setting up.
[`missing-setup-tests.sh`](organizers/missing-setup-tests.sh) lists who hasn't
opened one yet:

```bash
./organizers/missing-setup-tests.sh $(cat ~/handles.txt)
```

[Reviewing setup-test pull requests](organizers/reviewing-setup-tests.md)
covers checking each one, writing feedback, and merging, with
[response templates](organizers/response-templates.md) for the common fixes.

**The push check.** Write access also lets participants push to `main` and
`dev` directly, and GitHub's free plan can't block that on a private
repository. Instead, the push check,
[`.github/workflows/check-pushes.yml`](.github/workflows/check-pushes.yml),
fails with a red X on any push to those
branches by someone not in its `ORGANIZERS` list, and GitHub emails the person
who pushed. Each run uses GitHub Actions minutes, which a private repository
on the free plan draws from a monthly allowance (2,000 minutes at the time of
writing). GitHub bills each run as at least one minute, so a cohort's pushes
use a small share of it.

Your SICSS location repository can carry on through the institute, holding
later tasks and shared resources. Group projects are better kept in
repositories of their own, created by each group, so your SICSS location
repository stays a shared space for the whole cohort.

## License and credit

The guides and other text are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see
[LICENSE](LICENSE)), and the code (`setup-test.py`) under the
[MIT License](LICENSE-CODE). If you reuse or adapt the materials, please credit
this repository and its contributors, with a link back to it.
