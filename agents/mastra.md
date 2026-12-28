# Mastra

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/mastra.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](mastra.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Mastra is a TypeScript framework for putting agents into a web product, with workflows, memory, chat channels and a local test screen in one package.

> **Installed Mastra on June 16 or 17, 2026? Check that machine.** Attackers used a maintainer's account to publish [116 malicious packages](https://github.com/mastra-ai/mastra/issues/18061) that stole credentials. They have been removed or marked as unsafe. GitHub's advice for the [affected core version, 1.42.1](https://github.com/advisories/GHSA-pp62-grrw-hvfp), is to treat the computer as compromised and replace every key on it from another computer.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Mastra (Kepler Software, Inc.) |
| Route | Build-your-own system: agent framework |
| Open source | Mostly: the core is Apache-2.0; code in `ee/` folders needs a [commercial licence](https://mastra.ai/docs/license) in production |
| Languages | TypeScript; Node.js 22.13 or later, Bun, Deno or Cloudflare |
| Best for | TypeScript teams adding agents with memory and multi-step workflows to a web product |
| Main cost | Many moving parts to follow, and usage reporting that is on by default |
| Official website | https://mastra.ai/ |
| GitHub repo | https://github.com/mastra-ai/mastra |

## When To Pick It

- Your product is in TypeScript and you want agents in the same codebase, for example with Next.js.
- You need fixed steps and open-ended agents together. [Workflows](https://mastra.ai/docs/workflows/overview) have branches and parallel steps, and can [pause and resume](https://mastra.ai/docs/workflows/suspend-and-resume).
- Memory matters. You get message history, working memory and [observational memory](https://mastra.ai/docs/memory/observational-memory), kept in your own database.
- People should reach the agent in Slack, Teams, Discord, Telegram, WhatsApp, GitHub or Linear. [Channels](https://mastra.ai/docs/channels) cover all of these.
- You want to see what an agent does while you build it. [Studio](https://mastra.ai/docs/studio/overview) runs on your own computer.

## When Not To Pick It

- Your team works in Python. See [LangGraph](langgraph.md), [Pydantic AI](pydantic-ai.md) or [CrewAI](crewai.md).
- You need role-based access or single sign-on for Studio without a commercial agreement. Those [need the enterprise licence](https://mastra.ai/docs/license#what-requires-an-ee-license) in production.
- You will ship Mastra inside software you hand to customers. The published packages contain enterprise code, so [ask first](https://mastra.ai/docs/license#distributing-mastra-in-your-product).
- Missing a scheduled run would hurt. [Schedules](https://mastra.ai/docs/harness/schedules) can skip a run and do not repeat it.
- You want agent runs that recover from a crash without setup. [Durable agents](https://mastra.ai/docs/harness/durable-agents) are in beta, and crash recovery is off by default.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Strong | Typed tools and MCP, as a client and as a server |
| Orchestration | Very strong | Workflow engine with branches, parallel steps, pause and resume |
| Memory | Very strong | Several kinds, stored in a database you choose |
| Multi-agent | Medium | A parent agent [delegates to subagents](https://mastra.ai/docs/subagents); the older agent networks are deprecated |
| Human approval | Strong | [Per tool or per run](https://mastra.ai/docs/agents/human-in-the-loop), off until you set it; needs storage |
| Code execution | Medium | [Local or remote sandboxes](https://mastra.ai/docs/sandbox/overview); the local one is not isolated by default |
| Scheduling | Medium | Timed runs for agents and workflows; delivery is not guaranteed |
| Delivery surfaces | Very strong | Chat and work apps, plus an API server |
| Deployment control | Strong | Your own server, several clouds, or Mastra's hosted platform |

## Operating Cost

Medium. A first project starts with one command. Before production, settle these:

- **Usage reporting:** on by default, [on servers too](https://mastra.ai/reference/cli/mastra#telemetry). It can include the models used and token counts. Mastra says this data is not anonymous, because it can be linked to a project. It also says the token reports contain no prompts or replies. Set `MASTRA_TELEMETRY_DISABLED=1` to stop it.
- **Storage:** the default keeps everything in memory and [loses it when the process ends](https://mastra.ai/docs/storage). Approvals and memory need a real database.
- **Commands:** the local sandbox runs on your own machine with your application's permissions. Turn on isolation or use a remote sandbox for anything you do not trust.
- **Updates:** lock exact versions and review changes to them. The project releases often, and June showed why automatic updates are a risk. Use version 1.76.0 or later of `@mastra/server` and `@mastra/deployer`: older ones have a [serious flaw that needs no login](https://github.com/mastra-ai/mastra/security/advisories/GHSA-8982-g8xm-3x5h). It can expose data between users or break the server until it restarts.

## Bottom Line

A strong choice for a TypeScript product that needs workflows and memory in one package. Turn off usage reporting if you must, connect a database, and check the licence before you use access control or resell it. If you would rather describe an agent as a folder of files, compare [eve](eve.md). For the full picture, see [AI agent frameworks compared](../comparisons/agent-frameworks.md).
