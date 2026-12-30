# How To Run Several Coding Agents In Parallel

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/comparisons/parallel-coding-agents.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](parallel-coding-agents.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

Several agents can work on one repository at the same time if each has its own copy of the files. This page shows how to set that up, and which tool to add when terminal windows are no longer enough. If you have not picked an agent yet, start with [how to choose a coding agent](../use-cases/coding-automation.md).

Checked against each project's documentation and repository on 2026-12-28, and Alma on 2026-12-30. We ran the plain git commands below. We did not run the six tools side by side.

## Short Answer

| Your situation | Start with | Why |
| --- | --- | --- |
| Two or three Claude Code sessions | [Claude Code](../agents/claude-code.md) itself | `claude --worktree <name>` gives each session its own copy of the files. Nothing else to install |
| You use Codex in the ChatGPT desktop app | [Codex](../agents/codex.md) itself | Choose **Worktree** when you start a chat |
| Agents from different vendors, compared in one window | [Orca](../agents/orca.md) | Desktop app with a worktree per task, diff review and a phone app |
| One agent should hand work to another | [T3 Code](../agents/t3-code.md) or [Paseo](../agents/paseo.md) | Both let an agent start another one from a different vendor |
| You do not want permission checks switched off by default | [Paseo](../agents/paseo.md) or [Herdr TUI](../agents/herdr.md) | Paseo starts Claude Code and Codex in modes where a model reviews risky actions. Herdr TUI leaves each agent's own settings alone. So does [Alma](../agents/alma.md) by default, but it is very new |
| You live in the terminal or on SSH machines | [Herdr TUI](../agents/herdr.md) | Works like tmux and shows which agent is waiting for you |
| You use a Mac and want review and merge in one app | [Paradev](../agents/paradev.md) | Diff review, pull request checks and merge in the same window |

Start with what your agent already has. Add a tool once you lose track of which session needs you.

## The Basic Setup

A [git worktree](https://git-scm.com/docs/git-worktree) is a second folder for the same repository, on its own branch. Two agents in two worktrees cannot overwrite each other's files.

**With Claude Code**, run one command per terminal ([docs](https://code.claude.com/docs/en/worktrees)):

```bash
claude --worktree login-fix
claude --worktree search-page
```

**With any other terminal agent**, make the folders yourself:

```bash
git worktree add ../app-login -b login-fix
git worktree add ../app-search -b search-page
```

Open one terminal in each folder and start an agent there. When the work is merged, clean up with `git worktree remove ../app-login`. Git refuses to remove a folder that still has uncommitted changes.

**With Codex in the ChatGPT desktop app**, choose **Worktree** below the message box and pick a starting branch ([docs](https://learn.chatgpt.com/docs/environments/git-worktrees)).

Three things surprise people:

- **Ignored files are missing.** A new worktree has no `.env` and no installed packages. Claude Code, Codex in the ChatGPT desktop app, Orca and Paseo all copy the ignored files you list in a `.worktreeinclude` file. Plain git does not.
- **A branch can be open in only one worktree.** Give every task its own branch.
- **Cleanup deletes ignored files.** Neither `git worktree remove` nor Claude Code counts files such as `.env` as work to keep. Copy out what you need first.

## The Six Tools Side By Side

All six are open source and run agents you have already installed and signed in to. None of them includes a model. Alma also has an agent of its own, which needs a model provider you add.

| Tool | Runs on | From your phone | What happens before a command runs | Licence |
| --- | --- | --- | --- | --- |
| [Orca](../agents/orca.md) | macOS, Windows, Linux | iOS and Android app, in beta | [Not asked](https://orca.dev/docs/agents/supported): agents start with prompts switched off until you choose **Manual** | MIT |
| [T3 Code](../agents/t3-code.md) | macOS, Windows, Linux | iOS and Android app | [Not asked](https://github.com/pingdotgg/t3code/blob/main/docs/user/permission-modes.md): new threads start in **Full access** | MIT |
| [Paseo](../agents/paseo.md) | macOS, Windows, Linux | iOS and Android app | Usually [a model reviews the request](https://github.com/getpaseo/paseo/blob/main/packages/server/src/server/agent/providers/codex-app-server-agent.ts), not you: Claude Code starts in auto mode, Codex in Auto-review. To be asked yourself, choose **Always Ask** (Claude Code) or **Default Permissions** (Codex) | Apache-2.0 |
| [Herdr TUI](../agents/herdr.md) | macOS, Windows, Linux, in a terminal | Through an SSH app | Whatever each agent is set to; it adds no rules | Apache-2.0 |
| [Paradev](../agents/paradev.md) | macOS; Linux is experimental | iOS and Android app, on a paid plan | [Not asked](https://github.com/ParadevAI/Paradev/blob/main/apps/docs/content/docs/agents/claude-code.mdx): Claude Code and Codex start with prompts switched off | MIT |
| [Alma](../agents/alma.md) | macOS, Windows, Linux | Android app; iPhone app in beta | Whatever each agent is set to; a switch that turns their prompts off is off by default. Alma's own agent [asks before risky commands](https://github.com/yetone/alma/blob/main/website/docs-src/features/tools.md) on the desktop, but [not on Alma Server](https://github.com/yetone/alma/blob/main/website/docs-src/guide/server.md) | MIT |

Herdr TUI is the original terminal version of herdr, and the one this page covers. There is also a separate [Herdr desktop app](https://github.com/herdrdev/herdr-app) that can show diffs. Its [phone apps](https://herdr.dev/mobile/) work with the desktop version, not with the TUI.

Alma is the newest of the six: its public repository dates from 2026-12-24. It runs agents in [Herdr Core](https://github.com/herdrdev/herdr-core), can also show the ones in Herdr TUI, and gives a chat its own worktree when you ask for it.

**A worktree is not a sandbox.** It keeps files apart. The agents still share your computer, your network and every login on it. With prompts switched off, an agent can run any command you could. Change the default first, or run agents on a machine that holds nothing sensitive.

## The Pairs People Compare

### Orca or T3 Code?

Orca if you want to watch: a worktree per task in one window, a browser beside each agent, notes on the diff. T3 Code if you want to direct: the same conversations on desktop, web and phone, and an agent that can [pass a task to another](https://github.com/pingdotgg/t3code/blob/main/docs/user/subagents.md). Orca has a similar coordinator, but it is [experimental](https://orca.dev/docs/cli/orchestration) and its panel is switched off for now.

### T3 Code or Paseo?

They are close. Both run a server on your machine, with apps that connect to it. Paseo starts Claude Code and Codex in more careful modes and says it has no telemetry. T3 Code sends [usage events](https://github.com/pingdotgg/t3code/blob/main/docs/user/telemetry.md) without prompts or file contents, until you turn that off; the phone app has its own switches. In Paseo, agents can [start other agents by default](https://github.com/getpaseo/paseo/blob/main/public-docs/mcp.md); you can switch that off too.

### Orca or Herdr TUI?

Orca is a desktop app with review built in. Herdr TUI stays in the terminal you already use, and its agents keep running when an SSH connection drops. It can create worktrees, but it has no built-in diff review.

### Why not just Claude Code?

For many people it is enough. Its [agent view](https://code.claude.com/docs/en/agent-view), a research preview, lists background sessions and shows which ones need you. Each session moves to its own worktree before it edits files. [Subagents](https://code.claude.com/docs/en/sub-agents) split up work inside one session. The limit is that [every worker is a Claude session](https://code.claude.com/docs/en/agents). To mix in Codex or OpenCode, open them in their own worktrees yourself, or use one of the tools above to see them together.

## How To Split The Work

- **Start with two.** Add a third when you can review two without a queue. Review is usually the bottleneck, not the agents.
- **Divide by files, not by steps.** "Fix the login form" and "add search" can run together. "Change the database" and "use the new database" cannot.
- **Begin with reading.** OpenAI's [Codex docs](https://learn.chatgpt.com/docs/agent-configuration/subagents) suggest parallel agents for exploring, testing and sorting issues first, and more care when several agents edit code.
- **Racing agents works for hard problems.** Give two agents the same task and keep the better result. T3 Code can [send one prompt to several models](https://github.com/pingdotgg/t3code/blob/main/docs/user/thread-sidebar.md) at once; Orca, Paseo, Paradev and [Alma](https://github.com/yetone/alma/blob/main/website/docs-src/features/legion.md) document how to do it. You use up your plan's limits on each attempt.
- **Merge one branch at a time.** Run the tests after each merge. Worktrees postpone conflicts; they do not remove them.

## Before You Start

- **Check the permission mode** in the tool and in each agent.
- **Expect to reach limits sooner.** Anthropic says that several sessions at once [multiply token use](https://code.claude.com/docs/en/agents).
- **Separate ports and databases.** Two copies of your app cannot both use port 3000, and tests that share a database can break each other.
- **Keep the computer awake.** Agents on a laptop stop when it sleeps. For long runs, use a server.
- **Protect remote access.** Whoever holds a pairing link or code can control agents on your machine. Treat it like a password.

## Next Step

Pick two small tasks that touch different files, and run them in two worktrees with the agent you already use. If you spend more time finding the right window than reviewing, try one of the tools above. For managing agents with goals, budgets and approvals, see [Paperclip](../agents/paperclip.md) and [Omnigent](../agents/omnigent.md). To choose the agent itself, see [terminal coding agents](coding-cli-agents.md).
