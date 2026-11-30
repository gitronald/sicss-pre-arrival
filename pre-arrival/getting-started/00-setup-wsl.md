# Setup: Windows Subsystem for Linux (WSL)

## Why

The rest of this guide uses **macOS / Linux** commands. On Windows, the simplest way to match that is **WSL2** (Windows Subsystem for Linux): a real Linux environment running right alongside Windows. Learning it pays off beyond this program too - if you ever work on a Linux machine, which is the standard for remote/cloud servers, it will feel almost identical to WSL.

## Install

Follow the official installation/setup instructions here:  
**https://learn.microsoft.com/en-us/windows/wsl/setup/environment**  

This includes:
- Installing WSL and a Linux distribution
  - The latest version of Ubuntu should be the default and is what we recommend. If no distribution is installed alongside WSL, you can find additional instructions for installing one [here](https://learn.microsoft.com/en-us/windows/wsl/install).
- Setting up your Linux username and password
- Updating and upgrading your Linux packages, which you should do on a regular basis.

That guide also contains instructions for installing Windows Terminal, which can be useful but isn't required, and instructions for installing a VS Code extension for working inside WSL, which is also covered in our [Install VS Code](04-install-vscode.md) guide. 

From here on out, Windows users will exclusively use Ubuntu (WSL2). Never PowerShell, never Windows Command Prompt, always a WSL terminal.
