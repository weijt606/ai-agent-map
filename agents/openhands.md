# OpenHands

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/openhands.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](openhands.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: OpenHands is now Agent Canvas, a self-hosted control center that runs its own open-source agent, or Claude Code, Codex and others, with automations on top.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | OpenHands |
| Route | Self-hosted control center for coding agents, with its own open-source agent |
| Open source | Yes, [MIT](https://github.com/OpenHands/OpenHands/blob/HEAD/LICENSE) |
| Best for | People who want one self-hosted browser UI for several coding agents, plus scheduled or event-driven automations |
| Main cost | You run the backend, configure models, and decide how far the agent is isolated from your files |
| Official website | https://openhands.dev/ |
| GitHub repo | https://github.com/OpenHands/OpenHands |

## When To Pick It

- You want to run OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode or another ACP agent from one place, on local, remote or cloud backends.
- You want agents to start on a schedule or on events from tools such as GitHub or Slack.
- You want a self-hosted setup with a hosted version (OpenHands Cloud) as an alternative.

## When Not To Pick It

- You want a terminal-first agent. The separate [OpenHands CLI](https://github.com/OpenHands/OpenHands-CLI) "is no longer actively maintained", and its README points to Agent Canvas.
- You only want a light agent inside your editor.
- You do not want to run and update a server.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Self-hosting | Strong | npm, Docker or source; local, remote and cloud backends |
| Running other agents | Strong | Works with any agent that speaks the Agent Client Protocol (ACP) |
| Automations | Strong | Scheduled and event-driven tasks are a headline feature |
| Isolation | Medium | Depends on how you install it, see below |
| CLI workflow | Weak | The standalone CLI is unmaintained |

## Operating Cost

Complexity is Medium. `npm install -g @openhands/agent-canvas` needs Node.js 24 or later and `uv`.

**Isolation is your choice, and the simple install has none.** The README warns that a plain install runs directly on the machine and "the agent will have full access to your filesystem". Docker limits it to the folders you mount, and `OH_CONVERSATION_RUNTIME=docker` gives each conversation its own container. Approval behavior is under Settings, Verification.

## Bottom Line

Judge OpenHands as a place to run and automate several coding agents on your own infrastructure. If you remember it as a single software engineering agent with a CLI, that product has moved on.

## Sources

- [OpenHands README](https://github.com/OpenHands/OpenHands) · [OpenHands CLI (unmaintained)](https://github.com/OpenHands/OpenHands-CLI) · [Docs](https://docs.openhands.dev/overview/introduction) · [Agent Canvas settings](https://docs.openhands.dev/openhands/usage/agent-canvas/customize-and-settings)
