# Paradev

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/paradev.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](paradev.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Paradev (formerly Superset) is an open-source desktop workspace for running many coding agents in parallel. Each task gets its own git worktree, branch and terminal; you bring Claude Code, Codex or any other CLI agent on your own plans and keys, and review, merge and follow the work from one window or a phone. It ships no model of its own. Out of the box it launches Claude Code and Codex with their approval prompts switched off.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Paradev (GitHub org `ParadevAI`; site [paradev.com](https://paradev.com)). The LICENSE and CLA still name "Superset Inc." |
| Route | Workflow / orchestration layer, across many CLI agents rather than on top of one |
| Repository | [`ParadevAI/Paradev`](https://github.com/ParadevAI/Paradev): MIT, TypeScript, 17,112 stars as of 2026-12-03 (repo created 2025-10-21) |
| Open source | Yes (MIT). Contributors sign a CLA adapted from the Apache ICLA. The free plan covers local workspaces, the desktop app and the CLI; remote access, automations, the mobile apps and the Slack and Linear integrations need the Pro plan, and cloud workspaces need Team or Ultra |
| Form factor | Desktop app for macOS (a Linux x64 AppImage is "experimental"; "Windows is not yet available"); a `paradev` CLI (`superset` still works as an alias); a TypeScript SDK; an MCP server; web, iOS and Android apps |
| Agents | 22 agents in the support table, including Claude Code, Codex, OpenCode, Cursor Agent, Gemini CLI, Copilot, Amp, Antigravity, Grok, Pi, Oh My Pi, Kimi Code, Kiro and Hermes, plus "any other CLI agent" added as a custom agent. Integration depth varies (status, resume, usage history) |
| Models and billing | Your own subscriptions or keys: agents "use your own subscriptions and API keys, and Paradev does not proxy model calls." Paradev does not choose a model; each agent keeps its own, with a model picker for nine of them |
| Default safety posture | The built-in Claude preset runs `claude --dangerously-skip-permissions` and Codex runs `codex --dangerously-bypass-approvals-and-sandbox --dangerously-bypass-hook-trust`; chat sessions start in **Full access** for Claude and Codex (`defaultModeId: "bypassPermissions"` / `"agent-full-access"`). The docs: "Worktrees separate files, but do not sandbox processes" |
| Best for | A macOS developer who runs several CLI agents at once and wants worktree isolation, status, diff review and PR merge in one app, with optional phone check-ins and automations |
| Main cost | Permissive launch flags by default; remote, mobile and automations are paid tiers and route through Paradev's relay; Windows is missing; analytics are on until you opt out |
| Docs | [docs.paradev.com](https://docs.paradev.com) (source in the repo under [`apps/docs`](https://github.com/ParadevAI/Paradev/tree/main/apps/docs/content/docs)) |

## What It Is

The README calls it "The open-source workspace for Claude Code, Codex, and any coding agent", and the repo description "an open-source Codex App and Conductor alternative". Its docs reduce it to one rule: "delegate in workspaces, integrate through branches and PRs." It is a desktop app, not a terminal app: "Agents run inside it as a chat or in a terminal. Next to them you get a diff viewer, pull requests, an in-app browser, and a file editor."

Around that it puts:

- **Workspaces**: each one is a git worktree on its own branch with persistent terminals that "keep running and keep their scrollback when you close or update the app". Agents that support it (Claude Code, Codex and others) resume after a crash or restart.
- **Chat or terminal**: Claude Code, Codex, OpenCode and Pi can run as a chat over the Agent Client Protocol, with a **CLI** / **Chat** toggle that keeps the session. Other agents run in a terminal.
- **Status and review**: a sidebar shows which agent is working or waiting on you; a diff viewer lets you send selected lines back to an agent, then commit, push, watch checks and merge.
- **Agents driving Paradev**: the CLI, SDK and MCP server can create workspaces, start agents and read their terminals. A bundled `paradev:orchestrate` skill lets a Claude Code or Codex coordinator split work across worker workspaces, where "the workers can be any mix of agents Paradev runs."
- **Automations** (Pro): run an agent on an hourly, daily, weekly or custom RRULE schedule, or on a GitHub, Slack, Linear, Sentry, Notion, Microsoft Teams or webhook event. Each run opens a workspace to review.
- **Remote and cloud** (Pro, Team, Ultra): reach a workspace on another machine through Paradev Relay, or give each workspace its own cloud machine so it keeps running when the laptop is closed.

To report status, Paradev "wraps agent launch commands and installs lifecycle hooks into their configs". It "never touches model traffic".

## When To Pick It

- You already run several CLI agents and want each task in its own worktree with status, diffs and PRs in one place. The FAQ: "Agents edit separate copies of the working files, so one agent does not overwrite another agent's changes."
- You want to race agents. Give "the same prompt to two or more workspaces, each on its own branch, with the same agent or different agents", then keep the best diff.
- You want event-driven runs without writing glue: a review request, a Sentry issue or a Slack message can start an agent in a fresh workspace (Pro plan).
- You want another agent or a script to drive the fleet through the CLI, SDK or MCP server.
- You are moving off Conductor, Orca or T3 Code. The docs ship migration guides for all three.

## When Not To Pick It

- **You expect the agent to ask before acting.** The built-in Claude, Codex and Antigravity presets "default to their most permissive bypass flags", and Grok, Mistral Vibe, Kiro, Hermes and Devin presets also pass their auto-approve flags. To keep prompts, remove the flags under **Settings → Agents**. Chat sessions start in Full access for Claude and Codex; you can pick "Ask for approval" per session.
- You want an isolation boundary. Worktrees "do not sandbox processes", and processes share the machine's ports and network.
- You are on Windows. Only macOS is supported; Linux is an experimental AppImage.
- You want everything on the free tier. Remote access, automations, the iOS and Android apps and the Slack and Linear integrations need Pro; cloud workspaces need Team or Ultra.
- You need a memory layer. Paradev keeps workspaces, terminals and sessions, and can hand a transcript from Claude to Codex, but memory stays with each agent.
- You want one agent in one terminal. Run [Claude Code](claude-code.md), [Codex](codex.md) or [OpenCode](opencode.md) directly.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Parallel execution | Very strong | A worktree, branch and persistent terminal per workspace; race prompts across agents; local, remote host or cloud machine |
| Agent breadth | Very strong | 22 agents in the support table plus any custom CLI agent; four run as a chat |
| Delivery surfaces | Strong | macOS desktop, experimental Linux, CLI, SDK, MCP server, web, iOS and Android; no Windows, no mobile push notifications yet |
| Coordinated multi-agent | Strong | `paradev:orchestrate` coordinator/worker skill, cross-agent hand-off, subagents shown under their parent for Claude and Codex |
| Review | Strong | Diff viewer with line-to-agent feedback, PR checks and merge in the app, Design mode in the in-app browser |
| Scheduling | Medium | RRULE schedules and event triggers with up to 25 triggers per automation; Pro plan; a local target device must be online at fire time |
| Human approval | Medium | Click-to-approve in chat, a "needs your permission" flag on mobile; but built-in presets pass bypass flags and chat starts in Full access |
| Memory | Weak | Sessions and transcripts; no memory layer of its own |
| Governance | Medium | MIT with a CLA; relay and cloud features are vendor services behind paid plans |

## Operating Cost

Low to start: download the `.dmg`, add a repo, and pick an agent you already have installed and signed in. Git is required and `gh` is optional for PR workflows. The first thing to review is **Settings → Agents**, where the launch commands carry the bypass flags; forks reuse them, since Paradev "passes the agent's launch flags ... so a fork runs with the same permissions as a new session". Paradev also edits agent configs to install lifecycle hooks. Remote access sends workspace traffic through Paradev Relay, and the docs warn that exposing your main workstation "makes everything your local host service reaches (files, terminals, agent runs) reachable by clients you grant access to", so they suggest a separate machine. Product analytics (PostHog) are on when no setting file exists; in the source, session recording and exception capture follow the same switch. A **usage data** setting or `DO_NOT_TRACK=1` turns them off. The SDK reports one event per call unless `SUPERSET_TELEMETRY=0`. Releases ship daily; the latest stable desktop build is `desktop-v2.0.13` (2026-11-30), with a canary channel on top.

## Relationship To The Rest Of This Map

Paradev sits in the same lane as [Orca](orca.md), [T3 Code](t3-code.md) and [Paseo](paseo.md): a desktop workbench that runs the CLI agents you already pay for in parallel worktrees and ships no model. Against those three, Paradev's distinct pieces are per-workspace cloud machines on its paid plans and a 22-agent support table that states how deeply each agent is integrated (Orca's README names more agents, over thirty). It is also at the permissive end by default, along with Orca: both launch Claude Code and Codex with their dangerous-bypass flags, T3 Code defaults new threads to Full access, and Paseo starts Claude Code and Codex in their `auto` modes. [herdr](herdr.md) does the parallel-agent job at the terminal level without a desktop app. For agents run as an organization with goals, budgets and an audit log, see [Paperclip](paperclip.md).

## Bottom Line

Paradev is a good fit if you are on macOS, run several CLI agents on your own subscriptions, and want worktree isolation, status, review and merge in one app, with automations and cloud workspaces available on paid plans. It is not an agent, not a sandbox and not a memory layer. Before pointing it at anything important, strip the bypass flags from the agent presets, decide whether you want analytics on, and keep remote access on a machine that holds only what you mean to share.

For the setup and the other tools in this lane, see [running several coding agents in parallel](../comparisons/parallel-coding-agents.md).

## Sources

- [ParadevAI/Paradev README](https://github.com/ParadevAI/Paradev) · [LICENSE.md](https://github.com/ParadevAI/Paradev/blob/main/LICENSE.md) · [CLA.md](https://github.com/ParadevAI/Paradev/blob/main/CLA.md) · [SECURITY.md](https://github.com/ParadevAI/Paradev/blob/main/SECURITY.md) · [Releases (desktop-v2.0.13, 2026-11-30)](https://github.com/ParadevAI/Paradev/releases) · [paradev.com](https://paradev.com)
- Source defaults: [`builtin-terminal-agents.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/shared/src/builtin-terminal-agents.ts) · [`harness.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/chat/src/core/harness/harness.ts) · [`telemetry.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/agent-setup/src/telemetry.ts) · [`posthog.ts`](https://github.com/ParadevAI/Paradev/blob/main/apps/desktop/src/renderer/lib/posthog.ts)
- Docs: [Install](https://docs.paradev.com/install) · [The Paradev model](https://docs.paradev.com/superset-model) · [Supported agents](https://docs.paradev.com/supported-agents) · [Claude Code](https://docs.paradev.com/agents/claude-code) · [Codex](https://docs.paradev.com/agents/codex) · [Chat](https://docs.paradev.com/chat) · [Agent sessions](https://docs.paradev.com/agent-sessions) · [Orchestration](https://docs.paradev.com/orchestration) · [Automations](https://docs.paradev.com/automations) · [Remote access](https://docs.paradev.com/remote-access) · [Terminal scripts](https://docs.paradev.com/terminal-scripts) · [CLI](https://docs.paradev.com/cli/getting-started) · [SDK reference](https://docs.paradev.com/sdk/reference) · [FAQ](https://docs.paradev.com/faq)
