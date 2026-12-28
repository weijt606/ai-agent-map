# eve

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/eve.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](eve.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: eve is Vercel's open framework for building agents — an agent is a *directory of files* (instructions, tools, skills, subagents, channels, schedules, connections), and the production parts most teams assemble by hand (durable execution, per-agent sandboxes, approval gates, evals) ship inside the framework rather than beside it.

> **The filesystem is the API.** Vercel's own framing is "Next.js for agents": you declare what the agent does in conventional locations and the framework owns the rest. That makes an eve project unusually readable — you can diff an agent's capabilities in a pull request — and it makes the framework, not your glue code, responsible for restarts, approvals, and isolation.

> **Open source, with two documented ways to run it.** Vercel is the most integrated target. You can also [self-host the Node server](https://eve.dev/docs/guides/deployment/self-hosting) with local or Postgres state, Docker sandboxes and your own model keys; you then operate storage, proxy, sandbox and upgrades yourself. **If you self-host with the local Workflow world, use 0.83.0 or later:** older versions have a [critical flaw that lets anyone run code on the server without logging in](https://github.com/vercel/eve/security/advisories/GHSA-jhmh-wq24-gp3p).

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Vercel (`vercel/eve`, eve.dev) — launched June 17 2026 at Vercel Ship, as part of the Agent Stack |
| Route | Build-your-own platform — production-batteries-included agent framework |
| Open source | Apache-2.0, published to npm as `eve` |
| Implementation | TypeScript on Node; durable execution built on the open-source Workflow SDK |
| Defining idea | An agent is a directory: `instructions.md`, `tools/`, `skills/`, `subagents/`, `channels/`, `schedules/`, `connections/`, `memory/` |
| Models | Any model through AI Gateway, or a provider directly with its own key; MCP servers and OpenAPI-compatible APIs as tools |
| Surfaces | Slack, Discord, Teams, GitHub, Linear, Telegram, Twilio, HTTP — one agent, many channel adapters |
| Best for | A product team building a *durable, long-running* agent as an application, who would otherwise write the session, sandbox, and approval plumbing themselves |
| Main cost | Young and fast-moving (1.0 in November 2026), and smoothest on Vercel |
| GitHub repo | https://github.com/vercel/eve |

## When To Pick It

- You are building an agent **as a product**, not as a script. Sessions checkpoint through the Workflow SDK and survive crashes *and redeploys* — the failure mode that kills most hand-rolled long-running agents.
- You want **approval as a framework primitive**. Set `approval` on a tool (`always()`, `once()`, `auto()` or your own policy) and the run waits for a person. The default is no approval, so set it for anything sensitive.
- You want **isolation you did not have to design**. Every agent gets a sandbox. How strong it is depends on the provider: use the Vercel or Docker sandbox for real isolation.
- You want **subagents with their own context windows**, callable like tools — the standard way to keep a long task from drowning one context.
- You want **evals in the repo**, not in a spreadsheet: `defineEval` gives scored suites you can run locally or in CI alongside the agent they test.
- You want **one agent across many channels**. Channels are adapter files, so Slack, Discord, Teams, GitHub, Linear, Telegram, Twilio, and plain HTTP are configuration rather than separate deployments — rare in this route, where most frameworks stop at the library boundary.
- You want scheduled autonomy: `defineSchedule` puts cron work in the same tree as everything else.

## When Not To Pick It

- You want a coding agent. eve builds agents; it does not sit in your terminal editing your repo. Use [Claude Code](claude-code.md), [Codex](codex.md), or [Pi](pi.md) for that.
- **You want no Vercel-built parts, or a Python stack.** Self-hosting is supported, but the defaults favor Vercel. [LangGraph](langgraph.md), [Pydantic AI](pydantic-ai.md), or a [harness framework](../comparisons/agent-harness-frameworks.md) are more neutral. [Mastra](mastra.md) is another TypeScript option that is not tied to Vercel hosting, but its chat channels and model connections use Vercel's open-source libraries.
- You are not a TypeScript shop. The framework is TS end to end; Python teams should look at [LangGraph](langgraph.md), [CrewAI](crewai.md), or [LlamaIndex](llamaindex.md).
- You want a graph you control step by step. eve's abstraction is a directory and a durable session, not an explicit state machine — [LangGraph](langgraph.md) is the opposite trade.
- You need something with a long production track record. It went public in June 2026 and reached 1.0 in November.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Very strong | Typed `defineTool` functions, MCP servers, and OpenAPI-compatible APIs, all as first-class tools |
| Code execution | Strong | Per-agent sandbox isolates agent-generated code from the application runtime |
| Durable state and memory | Strong | Checkpointed sessions survive crashes and deploys; optional [cross-session memory](https://eve.dev/docs/memory) is configured under `agent/memory/` |
| Orchestration | Very strong | Durable sessions, subagents, schedules, and approvals as framework primitives |
| Multi-agent | Strong | Subagents with isolated context windows, invoked like tools |
| Human approval | Very strong | `approval` on any tool; off unless you set it |
| Scheduling | Strong | `defineSchedule` cron tasks in the project tree |
| Delivery surfaces | Very strong | Eight-plus channel adapters from one agent definition |
| Deployment control | Strong | Vercel or a self-hosted Node server; self-hosting means running state, sandbox and proxy yourself |
| Evaluation | Strong | `defineEval` scored suites, local or CI |

## Architecture Worth Knowing

The whole design collapses into one rule: **conventional locations beat configuration**. `agent/instructions.md` is the always-on system prompt; `agent/tools/*.ts` are typed functions; `agent/skills/*.md` are procedures loaded on demand rather than always resident; `agent/subagents/` are child agents with their own context; `agent/channels/*.ts` bind the agent to a platform; `agent/schedules/*.ts` are cron jobs; `agent/connections/` hold credentialed service integrations. `agent/agent.ts` picks the model. Nothing about the layout is novel on its own — the bet is that standardizing it is what makes agents reviewable and operable by people who did not write them.

Underneath, durable execution comes from the open-source **Workflow SDK**, which is what lets a session outlive a deploy rather than merely a crash. One small but telling detail: the `eve` npm package ships its own documentation to `node_modules/eve/docs`, so a coding agent working in your repo can read the framework's docs locally instead of guessing — the framework is designed on the assumption that agents will be maintaining it.

## Operating Cost

Low to medium, and unusually front-loaded toward *decisions* rather than plumbing. `npx eve@latest init` scaffolds a working project and a terminal UI, and there is no infrastructure to stand up before the first run. The recurring costs are model spend through AI Gateway, sandbox compute, and, if you deploy there, platform costs on Vercel, which is also where the lock-in sits. Read the Vercel dependency as the price of the batteries: the reason you are not writing checkpointing and sandbox lifecycle yourself is that someone else is running them.

## Bottom Line

eve is the clearest statement yet that the interesting layer has moved from *the loop* to *everything around the loop*. Its contemporaries on this route hand you primitives and leave durability, isolation, approvals, and channels as your problem; eve treats those as the framework's job and treats the agent itself as a directory you can read in a pull request. That makes it the strongest build-your-own option on this map for delivery surfaces and human approval. Self-hosting is supported, with Vercel as the smoothest path. If you want the graph under your hands, see [LangGraph](langgraph.md); if you want to own the runtime instead of the abstraction, see [agent harness frameworks](../comparisons/agent-harness-frameworks.md). For the route-level view, see [build-your-own frameworks in the capability matrix](../capabilities/matrix.md#build-your-own-frameworks).
