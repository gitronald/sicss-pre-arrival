# Setup: macOS

## Why

Out of the box, your Mac is likely missing a couple of foundational pieces that the rest of this guide (and much of the software you'll install during the program) depends on: Apple's Command Line Tools and the Homebrew package manager. Installing them first will save you from confusing errors later.

## Install

### Command Line Tools for Xcode

Command Line Tools for Xcode is a set of Apple developer utilities that you will probably never use directly, but that other useful tools, like Homebrew (see below), depend on. You do *not* need the full Xcode app from the App Store - a multi-gigabyte download - just these command line tools.

To install them:
- Open a Mac Terminal. If you've never done this, you might want to quickly go over this [official guide](https://support.apple.com/guide/terminal/welcome/mac).
- Run `xcode-select --install` in that terminal window.
- This should create a popup for installing "command line developer tools." Accept and install.

### Homebrew

Homebrew has described itself as "the missing package manager for macOS," and it is useful for installing a wide variety of software on your Mac, similar to what `apt` (Advanced Package Tool) does on Linux distributions.

To install it:
- Visit and follow the instructions at https://brew.sh/
- When the installer finishes, follow the "Next steps" it prints to your terminal. This should mainly be to add Homebrew to your PATH, which you do by adding a line to your shell profile (e.g. `~/.zprofile`). The line to add depends on your system, but is probably `eval "$(/opt/homebrew/bin/brew shellenv)"`. This will make Homebrew available every time you open a shell; additional details on this part are [available here](https://docs.brew.sh/Installation#post-installation-steps).
