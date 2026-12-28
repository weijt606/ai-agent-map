# Devin Desktop (formerly Windsurf)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/windsurf.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](windsurf.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Devin Desktop is the editor that used to be called Windsurf. Cognition renamed it on June 2, 2026 and replaced its Cascade agent with Devin Local. Pick it if you want one desktop app for coding by hand, running local agents in parallel and handing work to Devin in the cloud.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Cognition |
| Former name | Windsurf, until June 2, 2026. windsurf.com now redirects to the Devin Desktop page |
| Route | Editor-centric: a VS Code-derived editor with a local agent, a view of all your agents and a link to Devin in the cloud |
| Open source | No |
| Best for | Developers who want to keep an editor in front of them while several local and cloud agents run |
| Main cost | Closed product, usage limits that depend on the plan, and extensions from Open VSX rather than Microsoft's marketplace |
| Current version (2026-12-27) | v3.18.13 (2026-12-25) |
| Platforms | macOS, Windows 10+, Linux with glibc 2.28+ |
| Official website | https://devin.ai/desktop |

## What Changed From Windsurf

| Windsurf | Devin Desktop |
| --- | --- |
| Cascade was the built-in agent | Removed in v3.9.19 (September 8, 2026). Devin Local, which shares its harness with Devin CLI, replaces it. Old Cascade conversations no longer open; the September release offered a prompt to continue them in Devin Local |
| Memories and workflows | Rules and skills. Existing `.windsurf/rules` and `.windsurfrules` files still load |
| Prompt credits | Usage measured by tokens, since March 2026. Pro has a daily and weekly allowance, Max a weekly one, and Teams draws on a shared credit pool. Enterprise follows its own agreement |
| Editor-first start screen | The Agent Command Center, which lists local and cloud agent sessions together. The full editor is still there, one switch away |
| JetBrains plugin | Maintenance mode. Cognition recommends running Devin over ACP instead |

Cognition says plans and access stay the same, and that settings, extensions and keybindings can be migrated on first run. The app's file name also changed (`Devin.app`, `Devin.exe`, `devin`), so managed computers may need a new allowlist entry.

## When To Pick It

- You want an editor plus a place to watch several agents. The Agent Command Center shows local sessions and Devin cloud sessions in one list.
- You want to use other agents inside the same app. Codex CLI, Claude Agent, OpenCode, Junie and Gemini CLI connect through ACP on the Free, Pro, Max and Teams plans; on Enterprise they are off by default. You install each agent yourself and pay its provider directly.
- You already pay for Devin and want to start or follow its cloud work from your editor.
- You used Windsurf and were happy with it. This is the same product line, and the update arrives in the app.

## When Not To Pick It

- You need open source. Look at [Continue](continue.md) or [Cline](cline.md).
- Your workflow depends on Cascade memories or workflows. They have to move to rules and skills. Cognition shipped a migration wizard for this; we could not confirm that it is still in the current version.
- You depend on extensions that exist only in Microsoft's marketplace. Check Open VSX first.
- You mainly work in JetBrains IDEs. The old plugin is no longer the recommended path.
- You need to run it fully offline today. An air-gapped build exists, but it is a beta documented for federal deployments.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Editor workflow | Very strong | VS Code-derived, with its own Tab completion model |
| Local agent | Strong | Edits files, runs commands, uses MCP and can work in a git worktree. Changes stay there until you merge them yourself |
| Multiple agents | Medium | Several sessions side by side, third-party agents through ACP, cloud sessions in the same list. Subagents are still labeled preview |
| Human approval | Medium | Five modes: Code, Smart, Ask, Plan and Bypass Permissions. In Code mode, edits inside the workspace are approved automatically, while commands, web fetches and MCP tools ask first. Smart mode is still rolling out. Allow, ask and deny rules refine all of them |
| Sandboxing | Medium | Limits on files and network at operating-system level, when you turn it on. The session then runs in an Autonomous mode that asks when it needs more access |
| Memory | Limited | Rules and skills that you write. The Devin Local docs describe no learned memory |
| Extension compatibility | Limited | Open VSX by default |

## Devin Desktop Or Devin

[Devin](devin.md) is the cloud agent: you hand over a task and review the result. Devin Desktop is the app on your computer. It can start and follow Devin's cloud sessions, but its own agent runs locally. Pro, Max and Teams include Devin's cloud sessions, which draw on the same usage; access is still rolling out. On Enterprise, an admin has to enable it.

## Operating Cost

Complexity is Medium. The editor is easy to start with. The work is in setting permission rules, moving old Windsurf memories and workflows, and learning how fast your usual model uses up your allowance, which local and cloud work share. When it runs out, Free users wait for the reset, while paid plans can buy more.

## Bottom Line

Judge it as Devin's desktop app, not as the Windsurf you may have read about: the agent, the billing and the first screen have all changed. If you want the closest alternative, compare it with [Grok Build desktop app (formerly Cursor)](cursor.md) and [Google Antigravity](antigravity.md).

## Sources

Checked on 2026-12-27 against Cognition's own pages. We did not test the app.

- [Windsurf is now Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop) and the [transition FAQ](https://docs.devin.ai/desktop/devin-desktop-faq)
- [Changelog](https://docs.devin.ai/desktop/changelog), [Cascade (legacy)](https://docs.devin.ai/desktop/cascade) and [install requirements](https://docs.devin.ai/desktop/install)
- [Devin Local](https://docs.devin.ai/desktop/devin-local/overview), its [modes](https://docs.devin.ai/desktop/devin-local/modes), [worktrees](https://docs.devin.ai/desktop/devin-local/worktrees) and [customizations](https://docs.devin.ai/desktop/devin-local/customizations)
- [Agent Command Center](https://docs.devin.ai/desktop/agent-command-center), [Devin in Devin Desktop](https://docs.devin.ai/desktop/devin), [ACP agents](https://docs.devin.ai/desktop/acp), [recommended extensions](https://docs.devin.ai/desktop/recommended-extensions), [plans](https://docs.devin.ai/admin/billing/self-serve), [usage quotas](https://docs.devin.ai/desktop/accounts/quota) and the [air-gapped build](https://docs.devin.ai/federal/air-gapped/overview)
