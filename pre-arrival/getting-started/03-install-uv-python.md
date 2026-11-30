# Install uv for Python and Virtual Environment Management

## Why

`uv` is a single, blazingly fast tool for installing different Python versions and packages, and managing project-specific **virtual environments** (isolated sets of packages, so projects don't clash). You will hopefully never have to know how complicated and frustrating this was in the past, e.g., via `pip`, `conda`, or `poetry` (which was a big improvement), and we will be using it exclusively here.

## Install

The official [installation guide](https://docs.astral.sh/uv/getting-started/installation/) offers several installation options. You're free to go in and select one, but our recommended routes are listed below.

### macOS

Install `uv` by running this `homebrew` command in the Terminal:

```sh
brew install uv
```

### Linux / WSL

Install `uv` by running its official standalone installer in a WSL/Ubuntu terminal:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Install Python

Hooray, we can now install any version of Python we want in a way that won't junk up our system installation or create a mountain of maintenance debt and uncertainty. On either macOS or WSL, install Python 3.14 (we will generally default to this latest version) by running this in a terminal:

```sh
uv python install 3.14
```

- You can learn more about the available python versions, their current status, and their release schedule here: https://devguide.python.org/versions/

## Test

Make a test folder and initialize a `uv` environment to confirm it works by running these commands in a macOS/WSL terminal:

```sh
# Create and enter a test folder
mkdir test
cd test

# Create a uv environment
uv init

# Add a package
uv add polars

# Run in-line python to print the version of that package
uv run python -c "import polars; print('uv + Python work:', polars.__version__)"
```

- These commands should create a new `test/` directory, enter it, create the required scaffolding for a uv environment (`pyproject.toml`, `README.md`, `.python-version`, `main.py`), and then add a `uv.lock` file that tracks the installed package details.
- Once done, you can delete the test directory. If you're new to the terminal, the safest way is through your regular file manager (Finder or File Explorer) - there is generally no recycle bin for the terminal: when you remove files there, they disappear into the ether.
