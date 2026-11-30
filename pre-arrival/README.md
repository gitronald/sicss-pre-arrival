# SICSS Pre-arrival Guide

Welcome! This guide will help you get your machine ready to go **before** you arrive, so we can spend our time together doing computational social science instead of installing software.

## Getting Started

Here are some setup and installation tasks for the key software we'll need. Much of this involves using a *terminal*, a term often used interchangeably with *console*, *shell*, and *command line*. There are [meaningful differences](https://www.geeksforgeeks.org/operating-systems/difference-between-terminal-console-shell-and-command-line/) between these things, but memorizing them isn't that crucial for our purposes. If all of these terms are new to you, you should probably stop here and do some background reading first, starting with Kieran Healy's lesson on [The File System and the Shell](https://mptc.io/content/03-content-shell.html). You might then want to try out [Terminus](https://web.mit.edu/mprat/Public/web/Terminus/Web/main.html), a gamified in-browser lesson on how to navigate a terminal. If you want more guided practice, I'd also recommend Grant McDermott's [Learning to love the shell](https://raw.githack.com/uo-ec607/lectures/master/03-shell/03-shell.pdf). If you want to get even deeper into learning about the terminal, you could also check out the [Course Overview + Introduction to the Shell](https://missing.csail.mit.edu/2026/course-shell/) from MIT's Missing Semester, though that gets fairly advanced towards the end, and we don't expect you to be able to do everything they get into.

Throughout these guides, `~` is shorthand for your *home directory* (also written `$HOME`): `/Users/{username}` on a Mac and `/home/{username}` on Linux or WSL, where `{username}` is the name you log in with. For example, for me it's `/Users/ronalder` on my Mac laptop and `/home/rer` in WSL, so my `~/repos` is `/Users/ronalder/repos` on one and `/home/rer/repos` on the other.

### Initial Setup

- [00 - Setup: macOS](getting-started/00-setup-mac.md) (Mac users only)
- [00 - Setup: Windows Subsystem for Linux (WSL)](getting-started/00-setup-wsl.md) (Windows users only)

### Install Primary Tools

- [01 - Install and Configure Git](getting-started/01-install-git.md)
- [02 - Install the GitHub Command Line Tool (gh)](getting-started/02-install-github-cli.md)
- [03 - Install uv for Python and Virtual Environment Management](getting-started/03-install-uv-python.md)
- [04 - Install Visual Studio Code (VS Code)](getting-started/04-install-vscode.md)

## Tasks

- [01 - Clone, Run, Add, Push, PR](tasks/01-setup-test/instructions.md)
- *(more tasks will be added as the program approaches)*

## Getting help

Your SICSS location's organizers will tell you where to ask questions: office hours, a chat channel, or email.

## FAQ

- **Installs failing with permission errors?** If you hit messages like `Permission denied`, `you do not have permission`, or `sudo: ... is not in the sudoers file` while installing Git, uv, or VS Code, you likely need **administrator rights** on your laptop. On a university- or employer-managed machine, contact IT early - approvals can take a few days. (On Windows, also make sure you've set up [WSL2](getting-started/00-setup-wsl.md) and are running commands in the Ubuntu terminal.)
- **Forgot your WSL sudo password?** Relax! You can reset it from a Windows command terminal (not the WSL Ubuntu one - close all of those first). Instructions for doing this are [available here](https://superuser.com/a/1840923).
