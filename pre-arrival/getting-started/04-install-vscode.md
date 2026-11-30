# Install Visual Studio Code (VS Code)

## Why

Visual Studio Code (VS Code) is a user-friendly, free, and highly extensible and customizable text editor. It's technically not an Integrated Development Environment (IDE) out of the box, but that's probably the easier way to think of it: it's a place you can view and write code, documentation, papers, etc., as well as run terminal commands and scripts. It also ships with a git interface that is very useful for reviewing the changes you've made before committing them, among other things.

Importantly, VS Code is not Visual Studio: a much heavier application that most of us will never need.

## Install

### macOS

Follow the [official installation instructions](https://code.visualstudio.com/) for macOS. It is helpful to open VS Code from the terminal (by running `code`), and for macOS, that requires [an additional step](https://code.visualstudio.com/docs/setup/mac#_configure-path-with-vs-code) after installing the program. You only need to do one of the two provided options for setting that up: either via the Command Palette within VS Code, or by manually editing your `~/.zprofile`.

### Windows

Use the official installer available for download [here](https://code.visualstudio.com/). This is the only exception to our "always in WSL" rule: you will install this as a Windows application.

By default, opening VS Code in Windows will not open it in WSL. You will almost never want this behavior, so immediately install the [WSL VS Code extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) so that VS Code can run inside WSL instead, and always ensure that your VS Code is working within WSL before starting on any tasks. An official guide to doing this, and what it looks like, is [available here](https://code.visualstudio.com/docs/remote/wsl).

## Add Extensions

Open VS Code and click the **Extensions** icon (the four squares), then search for and install the following.

### Essential

- [Python (by Microsoft)](https://marketplace.visualstudio.com/items?itemName=ms-python.python): this will make working with Python files in the text editor much easier.
- [Jupyter (by Microsoft)](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter): this will make working with Jupyter notebooks in the text editor possible, and much easier.

### Helpful

- [VS Code Icons](https://marketplace.visualstudio.com/items?itemName=vscode-icons-team.vscode-icons): this will make the VS Code Explorer side bar much easier to visually parse.
- [Markdown All in One](https://marketplace.visualstudio.com/items?itemName=yzhang.markdown-all-in-one): this will make working with markdown files in the text editor much easier, and allow you to generate a local preview of how your markdown would be rendered (e.g., on GitHub).
- [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop): this will make working with latex and bib files in the text editor much easier, and will allow you to create a setup that closely mirrors the experience you would get on [Overleaf](https://www.overleaf.com/), except with all the conveniences and tools available in your VS Code setup, and without requiring an internet connection. It requires a LaTeX distribution, such as [TeX Live](https://tug.org/texlive/) or [MacTeX](https://tug.org/mactex/).
