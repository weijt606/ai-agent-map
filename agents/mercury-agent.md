# Mercury Agent

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/mercury-agent.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](mercury-agent.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Mercury Agent is a self-hosted personal agent that runs as one background service and follows you across desktop, terminal and chat apps, with permission modes and a daily token budget.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | cosmicstack-labs |
| Route | Self-hosted multi-channel agent with permission controls |
| Open source | Yes (MIT, TypeScript) |
| Surfaces | Desktop app (macOS, Windows, Linux), terminal, web dashboard, Telegram, Discord, Slack, Signal; WhatsApp as a plugin |
| Phone | iPhone and Android apps have to be built from source; they are not in the app stores yet |
| Models | 15+ providers with fallback, including Anthropic, OpenAI and local models; an optional hosted Mercury Cloud |
| Best for | One always-on assistant across devices, with limits on what it may do and spend |
| Main cost | You keep a service running that can reach your files and accounts, and must update it |
| Official website | https://mercuryagent.sh/ |
| GitHub repo | https://github.com/cosmicstack-labs/mercury-agent |

## When To Pick It

- You want to start a task on a laptop and continue it from a chat app, with one shared memory.
- You want to choose how much it may do alone: **Ask Me**, **Auto** (a reviewer model decides; version 1.5.6 or later) or **Allow All**. A command blocklist and folder limits stay on in every mode.
- You want a daily token budget.
- You also want coding in the same agent (`mercury code .`).

## When Not To Pick It

- You only want a coding agent for single tasks.
- You do not want to run and update a background service.
- You need a vendor-managed product with support commitments.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Permissions | Very strong | Three modes, plus a blocklist and folder limits |
| Memory | Strong | "Second Brain" stored in a local SQLite file |
| Scheduling | Strong | Runs in the background with scheduled tasks |
| Channels | Very strong | Desktop, terminal, web and several chat apps |
| Model choice | Strong | 15+ providers and local models |

## Operating Cost

Complexity is Medium. **Use version 1.3.0 or later.** In October 2026 the project published [six security advisories](https://github.com/cosmicstack-labs/mercury-agent/security/advisories), one of them critical, all fixed by 1.3.0. Decide on a permission mode before you connect chat apps, and be careful with Allow All.

## How It Compares

- [Hermes Agent](hermes-agent.md) puts more weight on skills, memory and delegation to subagents.
- [OpenClaw](openclaw.md) is a broader gateway for channels and devices, with more open defaults.
- [Goose](goose.md) is centered on extensions and local work, not on being reachable from chat apps.

## Bottom Line

A serious option if you want a personal agent with clear limits and many ways to reach it. For coding alone, start with a coding agent.
