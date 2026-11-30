# Install the GitHub Command Line Tool (gh)

## Why

The GitHub command line tool [`gh`](https://cli.github.com/) is incredibly useful for managing GitHub operations (distinct from Git operations) from a terminal. We'll use it to authenticate with GitHub and, later, to open pull requests in the [setup test](../tasks/01-setup-test/instructions.md).

## Install

### macOS

Install by running this command in the Terminal, using Homebrew (which you should've [already installed](00-setup-mac.md)):
```bash
brew install gh
```

### Linux / WSL

`gh` unfortunately isn't in Ubuntu's default repositories, but we're not about to let that stop us. To install it, we're going to follow GitHub's [official, yet sketchy-looking instructions](https://github.com/cli/cli/blob/trunk/docs/install_linux.md), and run this in a WSL/Ubuntu terminal: 
 
```sh
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
	&& sudo mkdir -p -m 755 /etc/apt/keyrings \
	&& out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
	&& cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
	&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
	&& sudo mkdir -p -m 755 /etc/apt/sources.list.d \
	&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
	&& sudo apt update \
	&& sudo apt install gh -y
```

- An unofficial guide with more extensive details on each step of this clunky process is [available here](https://scottspence.com/posts/install-github-cli-in-wsl).

## Authenticate

To complete our installation, we need to use `gh` to authenticate with GitHub, so we can push and pull from our ever-growing fleet of repositories without ever worrying about generating tokens or SSH keys. Of all the ways to authenticate with GitHub from the terminal, this is the easiest. To do so, on either macOS or WSL, follow these steps:

1. Start the login flow by running this in a macOS/WSL terminal:
   ```bash
   gh auth login
   ```
2. Answer the prompts:
   - **GitHub.com** (not Enterprise)
   - **HTTPS** as the protocol
   - **Yes** to authenticate Git with your GitHub credentials
   - **Login with a web browser**
3. Copy the one-time code it shows, press Enter to open the browser, paste the
   code, and authorize. `gh` saves your credentials and configures Git to use them.  
4. Test it by running this command; it should report that you're logged in to `github.com` as your username:
    ```bash
    gh auth status
    ```
