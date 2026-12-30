# Alma

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/alma.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](alma.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Alma is an open-source app for computer and phone that shows the coding agents you already run, such as Claude Code, Codex and Pi, as ordinary chats and tells you which one is waiting for you. The agents run in software from the [herdr](herdr.md) team underneath. Alma also has an agent of its own, which works with the model provider you connect.

> **Checked 2026-12-30:** this profile is based on Alma's documentation and source code. We did not install or run it. The project releases many times a day, so details can change quickly.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | An individual developer, [`yetone`](https://github.com/yetone), who wrote nearly all of the commits |
| Route | Workflow / orchestration layer, with its own agent built in |
| Repository | [`yetone/alma`](https://github.com/yetone/alma): MIT, 8,202 stars as of 2026-12-30. The public repository was created on 2026-12-24; its first commit is from August 2025, with steady work since November 2025 |
| Open source | Yes (MIT): desktop app, server, iOS and Android apps. The [relay](https://github.com/yetone/alma-relay) is MIT too and can be self-hosted |
| Form factor | Desktop app for macOS, Windows and Linux; Android app (APK); iPhone app in beta through TestFlight; [Alma Server](https://github.com/yetone/alma/blob/main/website/docs-src/guide/server.md) for a Linux machine or Docker, with a web interface |
| Agents | Reads the sessions of Claude Code, Codex, Pi, oh-my-pi, Antigravity, OpenCode, Grok Build and CodeBuddy Code as chats. "Any other agent shows as its live terminal." |
| Models and billing | Coding agents keep their own sign-in and plan. Alma's own agent uses the provider you add: OpenAI, Anthropic, Google, DeepSeek, OpenRouter, any OpenAI-compatible API and others |
| Default safety posture | On the desktop, Alma's own agent asks before risky shell commands, but not before editing files or using a browser. **On Alma Server it runs all its tools without asking by default.** Coding agents start with their own permission settings. No sandbox around shell commands is described |
| Best for | Someone who runs several coding agents and wants to follow and answer them from a phone as well as a computer |
| Main cost | A very young public project maintained mostly by one person, with more than 570 open issues |

## What It Is

Alma does two jobs in one window.

**It is a graphical client for herdr.** New agents run in [Herdr Core](https://github.com/herdrdev/herdr-core), a separate open-source program from the herdr team that keeps their terminals alive. Alma can also show agents that run in the older [Herdr TUI](herdr.md), and offers to move them over. Alma reads what the agents write and shows it as a conversation, with tool calls, subagents and file changes in order. The sidebar sorts them into **Needs input**, **Working** and **Done**. What you type goes to the agent "as if you had typed it there", and you can switch to the real terminal at any time.

**It is an agent app of its own.** You connect a model provider and chat. This agent can edit files, run shell commands, search the web, use a built-in browser, load skills and MCP servers, and remember things between chats.

Around these two:

- **Phone apps.** Read and answer every agent, get a notification when one needs you, and allow or deny a command from it. **Remote Screen** shows and controls the computer's whole screen from the phone.
- **Boards.** Write tasks as cards; each card gets its own agent and then waits for your review. A Git worktree per card is an option you switch on.
- **Legion.** A squad for one large task: a commander plans, engineers write, a reviewer checks. Nobody but the scout starts until you confirm the plan.
- **Scheduled tasks.** One time, at an interval or on a calendar schedule. Alma has to be running.
- **Other computers.** Pair another Alma, or add a macOS or Linux machine over SSH.
- **Team channels.** Share channels with other people's Alma; the organizer's computer hosts them.

## When To Pick It

- You run several coding agents and keep missing the one that is waiting for an answer.
- You want to answer agents from your phone without opening a terminal on it.
- You already use Herdr TUI and would like a graphical view of the same agents.
- You want one app for coding agents and for ordinary chats with models from different providers.
- You want to host it yourself. The code is MIT, and the server and the relay can both run on your own machines.

## When Not To Pick It

- **You need something settled.** The app has been around for about a year, but its public repository is days old, and the last 100 releases came out within three days. [SECURITY.md](https://github.com/yetone/alma/blob/main/SECURITY.md) says fixes ship "in the latest release only".
- **You want isolation.** We found no sandbox around shell commands. Run it on a machine that holds nothing sensitive, or look at [Omnigent](omnigent.md) for a policy layer.
- You mainly want to review diffs and merge pull requests. [Orca](orca.md) and [Paradev](paradev.md) are built around that.
- You are happy in the terminal. [herdr](herdr.md) alone shows who is waiting, with fewer parts.
- You use one agent in one window. Run [Claude Code](claude-code.md) or [Codex](codex.md) directly.

## Permissions And Data

Read this part before you connect a phone or a server.

**What runs without asking.** On the desktop, plain read-only commands run at once; commands that match a danger rule ask; for the rest, a small model rates the risk and decides whether to ask. If that check fails, Alma asks. The docs say "Only shell commands ask first", so file edits, browser actions and MCP tools do not ask. With the browser extension, that includes the browser you are signed in to. This is the default: each chat can be switched to **Auto mode**, where only dangerous commands ask, or **Full access**, where nothing asks.

The source code also lets four cases through without a question:

- subagents that Alma's own agent starts;
- scheduled tasks;
- chats that arrive through a messaging channel such as Telegram or Discord;
- projects you marked as trusted.

**Alma Server is different.** `ALMA_TOOL_APPROVAL` defaults to `auto`, which runs tools without asking. Set it to `ask` to approve from the web page or the phone; a command that needs approval is refused when neither is connected. Even then, the four cases above run without a question. The docs warn that anyone who can reach the port controls the server, "including running shell commands as its user".

**Coding agents that run in herdr** keep their own prompts. A setting called **Start coding agents without permission prompts** exists and is off by default. Pi and oh-my-pi run tools without asking by default, in Alma as elsewhere. Two other routes differ. An agent you add as an ACP model provider follows Alma's approval rules, including the server default. And if you choose Claude Code to do the coding work of Alma's subagents, it starts with its prompts switched off.

**Remote access** is off until you turn it on, and needs an Alma account or a relay token unless you host the relay. End-to-end encryption is on by default. The docs say: "The pairing link grants full access to that Alma." Treat it like a password.

**What leaves your computer.** Messages go to the model provider you chose. Memories are turned into search vectors by an embedding model, an OpenAI one by default. The app can also send anonymous usage statistics to PostHog. In the source code these are on unless you turn them off in **Settings → Privacy**; they include the model name, message length, token counts, chat IDs and which screens of the app you open, and the project says they "never contain chats or page content".

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Agent state awareness | Very strong | Needs input, working or done, with desktop and phone notifications |
| Delivery surfaces | Very strong | Desktop on three systems, iOS, Android, web page and terminal through the server |
| Multi-agent | Strong | Many agents side by side, boards, and squads with a planner and a reviewer |
| Tool use | Strong | Files, shell, web, built-in browser, your own browser through an extension, skills and MCP |
| Deployment control | Strong | MIT code, self-hosted server and relay |
| Memory | Medium | Saves facts from chats automatically and searches them later; can be edited, deleted or switched off. Belongs to Alma's own agent, not to Claude Code or Codex |
| Scheduling | Medium | Once, interval or calendar; needs Alma running |
| Human approval | Medium | Clear questions on desktop and phone, but file edits, browser and MCP tools, subagents, scheduled tasks and the server's default skip them |

## Operating Cost

Installers are on [alma.now](https://alma.now/#download). If Herdr Core is not there, Alma offers to install it together with a coding agent. For Alma's own agent you add a provider and pick a small, fast **Tool Model**, which chooses tools and rates commands. After that, the cost is keeping up: updates arrive several times a day, and the server installs them by itself unless you set `ALMA_AUTO_UPDATE`. Squads use several agents' worth of tokens, so set their budget first.

## Relationship To The Rest Of This Map

The herdr team makes the layer below. [Herdr TUI](herdr.md) works without Alma, and the team has its own [desktop app](https://github.com/herdrdev/herdr-app) on Herdr Core. We found nothing that says Alma is an official herdr product. [Orca](orca.md), [T3 Code](t3-code.md), [Paseo](paseo.md) and [Paradev](paradev.md) solve the same problem as desktop apps with their own way of running agents. Alma differs in two ways: it builds on herdr's software, and it brings an agent of its own. For starting coding agents, its default is also more careful than that of Orca, T3 Code and Paradev, which start coding agents with prompts switched off unless you change that.

## Bottom Line

Alma is worth a look if you already use herdr, or want to keep an eye on several coding agents from your phone. Its scope is unusually wide for a project run mostly by one person, and it has been public for only a few days. Try it on a machine without sensitive data, and on Alma Server set `ALMA_TOOL_APPROVAL=ask` before you connect anything. That does not cover scheduled tasks or chats from messaging channels.

For the setup and the other tools in this lane, see [running several coding agents in parallel](../comparisons/parallel-coding-agents.md).

## Sources

All read on 2026-12-30, source code at commit [`9589490`](https://github.com/yetone/alma/tree/95894901c6fb24366683bb98f5c90a8e99a6aba4).

- [README](https://github.com/yetone/alma/blob/main/README.md) · [LICENSE](https://github.com/yetone/alma/blob/main/LICENSE) · [SECURITY.md](https://github.com/yetone/alma/blob/main/SECURITY.md) · [Releases](https://github.com/yetone/alma-releases/releases) · [alma-relay](https://github.com/yetone/alma-relay)
- Docs: [herdr client](https://github.com/yetone/alma/blob/main/website/docs-src/features/herdr.md) · [Tools and permissions](https://github.com/yetone/alma/blob/main/website/docs-src/features/tools.md) · [Phones](https://github.com/yetone/alma/blob/main/website/docs-src/guide/mobile.md) · [Alma Server](https://github.com/yetone/alma/blob/main/website/docs-src/guide/server.md) · [Boards and Legion](https://github.com/yetone/alma/blob/main/website/docs-src/features/legion.md) · [Scheduled tasks](https://github.com/yetone/alma/blob/main/website/docs-src/features/scheduled-tasks.md) · [Memory](https://github.com/yetone/alma/blob/main/website/docs-src/features/memory.md) · [Team](https://github.com/yetone/alma/blob/main/website/docs-src/features/team.md) · [Privacy](https://github.com/yetone/alma/blob/main/website/docs-src/privacy.md)
- Source code: [who is asked and who is not](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/server-go/internal/toolapproval/toolapproval.go) · [how coding agents are started](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/electron/herdr/task.ts) · [usage statistics](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/desktop-native/internal/app/gb1_analytics.go)
