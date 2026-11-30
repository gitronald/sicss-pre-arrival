# Install and Configure Git

## Why

Git is the most popular [Version Control System](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) (VCS) out there and is widely used in both academia and industry. The simplest way to explain it is to consider a time you've had a folder full of files named something like: paper_v1, paper_v2, paper_v2 (1), paper_v2 (4), paper_final, paper_final (2), paper_final (2?), paper_final (2) with comments, paper_final__FINAL. This is an unhinged yet common practice. Git more or less solves this problem by offering tools and routines to track the changes you make to files over time in a git *[repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)* (kind of like Track Changes in Word or version history in Google Docs), with little messages that you can attach to each change (called *commits*) that future you will appreciate, and tools/routines to undo those changes, temporarily or permanently return to prior versions, branch off into a new exploration without the current version, etc. 

Git has a ton of commands and options, but we will rarely use more than a small handful of commands. Here's [a cheatsheet](https://wizardzines.com/git-cheat-sheet.pdf) with some common commands. For our purposes, we will mainly use the commands in the left-most column. Note the little warning symbols in some of the boxes throughout the cheatsheet - some of these commands are destructive, so you should try them out on a test repo if you're unsure.

Importantly, Git is not GitHub. Git is a VCS that can be run locally (on your computer) with no internet connection. GitHub is a website that hosts Git repositories remotely (not on your computer), enabling you to share your projects with others and browse projects that others have open sourced. Much of the software you depend on day-to-day probably involves at least some open source components that are available on GitHub. You can also create private repositories on GitHub, and researchers frequently do this to share project-related code and resources with collaborators.

To get started with Git, you need to ensure it's installed on your machine, and then configure it to tell it who you are so your commits are attributed correctly.

## Install

### macOS 

If you haven't completed our [macOS setup](00-setup-mac.md) yet, you'll need to do that now. If you have, you can check if you have a preinstalled version by running `git --version` in your terminal. If that doesn't return a version number, or throws an error, you don't have it yet and you'll need to follow the [instructions here](https://git-scm.com/download/mac) to install it via Homebrew, i.e., by running this in a terminal:

```sh
brew install git
```

### Linux / WSL

Git should be included by default. You can confirm this by running `git --version` in a terminal window. If this doesn't output a version number, you should follow the [instructions here](https://git-scm.com/install/linux) to install it, i.e., by running `sudo apt install git` in a terminal.

## Configure

Last, you'll need to do a one-time setup for Git that involves setting (1) your [user name](https://docs.github.com/en/get-started/git-basics/setting-your-username-in-git), (2) your [user email](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address#setting-your-commit-email-address-in-git) (we recommend using your [GitHub-provided noreply email address](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference#your-noreply-email-address)), and (3) your default branch name, to align with the latest standard (master -> main). To do this, you should *swap your actual user name and email into the placeholders* in the commands below, then run them in a macOS/WSL terminal window. If you don't swap in your details correctly, your commits will be attributed to the wrong account.

```sh
git config --global user.name "Your GitHub username"
git config --global user.email "ID+USERNAME@users.noreply.github.com"
git config --global init.defaultBranch main
```
