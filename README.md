# Giga CLI

[中文](https://www.giga.com/coding/docs/giga-cli.html)

Giga CLI is a new CLI agent that can help you with your software development tasks and terminal operations.

> [!IMPORTANT]
> Giga CLI is currently in technical preview.

## Key features

- Shell-like UI and raw shell command execution
- Zsh integration
- [Agent Client Protocol] support
- MCP support
- And more to come...

[Agent Client Protocol]: https://github.com/agentclientprotocol/agent-client-protocol

## Installation

> [!IMPORTANT]
> Giga CLI currently only supports macOS and Linux. Windows support is coming soon.

Giga CLI is published as a Python package on PyPI. We highly recommend installing it with [uv](https://docs.astral.sh/uv/). If you have not installed uv yet, please follow the instructions [here](https://docs.astral.sh/uv/getting-started/installation/) to install it first.

Once uv is installed, you can install Giga CLI with:

```sh
uv tool install --python 3.13 giga-cli
```

Run `giga --help` to check if Giga CLI is installed successfully.

> [!IMPORTANT]
> Due to the security checks on macOS, the first time you run `giga` command may take 10 seconds or more depending on your system environment.

## Upgrading

Upgrade Giga CLI to the latest version with:

```sh
uv tool upgrade giga-cli --no-cache
```

## Usage

Run `giga` command in the directory you want to work on, then send `/setup` to setup Giga CLI:

![](./docs/images/setup.png)

After setup, Giga CLI will be ready to use. You can send `/help` to get more information.

## Features

### Shell mode

Giga CLI is not only a coding agent, but also a shell. You can switch the mode by pressing `Ctrl-K`. In shell mode, you can directly run shell commands without leaving Giga CLI.

> [!NOTE]
> Built-in shell commands like `cd` are not supported yet.

### Zsh integration

You can use Giga CLI together with Zsh, to empower your shell experience with AI agent capabilities.

Install the [zsh-giga-cli](https://github.com/MoonshotAI/zsh-giga-cli) plugin via:

```sh
git clone https://github.com/MoonshotAI/zsh-giga-cli.git \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/giga-cli
```

> [!NOTE]
> If you are using a plugin manager other than Oh My Zsh, you may need to refer to the plugin's README for installation instructions.

Then add `giga-cli` to your Zsh plugin list in `~/.zshrc`:

```sh
plugins=(... giga-cli)
```

After restarting Zsh, you can switch to agent mode by pressing `Ctrl-K`.

### ACP support

Giga CLI supports [Agent Client Protocol] out of the box. You can use it together with any ACP-compatible editor or IDE.

For example, to use Giga CLI with [Zed](https://zed.dev/), add the following configuration to your `~/.config/zed/settings.json`:

```json
{
  "agent_servers": {
    "Giga CLI": {
      "command": "giga",
      "args": ["--acp"],
      "env": {}
    }
  }
}
```

Then you can create Giga CLI threads in Zed's agent panel.

### Using MCP tools

Giga CLI supports the well-established MCP config convention. For example:

```json
{
  "mcpServers": {
    "context7": {
      "url": "https://mcp.context7.com/mcp",
      "headers": {
        "CONTEXT7_API_KEY": "YOUR_API_KEY"
      }
    },
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

Run `giga` with `--mcp-config-file` option to connect to the specified MCP servers:

```sh
giga --mcp-config-file /path/to/mcp.json
```
