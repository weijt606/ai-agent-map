# Automagik Genie

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/froge-code.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](froge-code.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Automagik Genie is a set of skills and a small CLI that takes one task through planning, coding and independent review to a pull request, inside Claude Code or Codex. You do the merge.

> **This page was called "Froge Code" until 2026-12-27.** No product with that name was found. The page also mixed Genie with Automagik Forge, a separate task-board product whose [repository is archived](https://github.com/automagik-si/forge) (last updated December 2025, archived October 2026). It now describes Genie only.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Automagik (`automagik-si`) |
| Route | Review-first automation |
| Open source | Yes (Apache-2.0) |
| Works inside | Claude Code (`/wish`), Codex (`$wish`), and other agents by name |
| Best for | Changes that deserve a plan and a second reviewer |
| Main cost | Extra steps, time and tokens on every change |
| Official website | https://docs.automagik.si/genie |
| GitHub repo | https://github.com/automagik-si/genie |

## When To Pick It

- You want each task built in its own worktree, checked with your repository's own tests, and reviewed by an agent that did not write the code.
- You want plans and review verdicts kept in the repository as markdown.
- You want merging to stay with a person.

## When Not To Pick It

- The change is small and obvious.
- Your project has weak tests, or no integration branch besides `main`.
- You are on an Intel Mac. Windows works only through WSL, which the project has not tested.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Orchestration | Strong | Brainstorm, plan, build and review are separate steps |
| Code execution | Strong | Each task runs in its own worktree |
| Human oversight | Very strong | It opens a pull request and does not merge |
| Task view | Medium | `genie board` shows task state from a local database |
| Models | Not its own | It uses the models of the agent it runs in |

## Operating Cost

Complexity is Medium. The hooks that used to block risky actions, such as a push to main, [have been removed](https://docs.automagik.si/genie/commands-and-hooks-genie-removed), so protect your main branch in GitHub.

**Do not install it from npm.** In April 2026 an attacker [published several npm versions that steal credentials](https://github.com/automagik-si/genie/blob/main/SECURITY.md). They have been removed, and the project no longer distributes through npm. Use the installer in the docs.

## Bottom Line

Pick Genie when you want your current coding agent to follow a fixed plan-and-review routine. For small edits, use the agent directly.

## Sources

- [Genie README](https://github.com/automagik-si/genie) · [What Genie is](https://docs.automagik.si/genie/what-genie-is) · [Install](https://docs.automagik.si/genie/install-genie) · [Security history](https://github.com/automagik-si/genie/blob/main/SECURITY.md)
