# Claude (Cowork)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/claude-cowork.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](claude-cowork.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Anthropic's personal agent is no longer a separate product — **Cowork merged into the Claude app on Sept 16 2026**, so the same Claude that chats now takes a task, schedules it, keeps working in an isolated cloud session after you close your laptop, and drives Chrome through Claude in Chrome — with three named approval modes you pick per task.

> **Update, Oct 28 2026, revised Dec 30:** Cowork is no longer Anthropic's *only* consumer agent. On Oct 21 Anthropic opened a preview of **[Claude Duet](claude-duet.md)**, a separate app in which Claude works as a proactive agent on its own virtual machine with a browser. It left preview on Dec 10 and is now on Pro, Max, Ultra and Team, outside the EEA, the UK and Switzerland. It lives in its own app, apart from the main Claude app. See the [personal agents](../comparisons/personal-agents.md#recent-changes) log.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Anthropic |
| Route | Consumer personal agent |
| Open source | No |
| Form factor | The Claude app on desktop (macOS, Windows, Linux in beta), web and mobile; **Claude in Chrome** extension for browser actions |
| Status | Cowork GA on desktop **Apr 9 2026**; web and mobile with remote sessions (beta) **July 7**; Claude in Chrome GA on every paid plan **Aug 26**; Cowork and chat merged **Sept 16**, rolling out to Pro and Max first. Cowork is on every paid plan; the merged experience is on Pro, Max and Ultra, and on Team and Enterprise where it is turned on ([checked 2026-12-30](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)) |
| Where it runs | Cloud tasks run "in an isolated, temporary environment on Anthropic's servers", created for that session; computer use on your own machine is also available |
| Model | Anthropic's current models (see [Opus 5](claude-opus-5.md), [benchmarks & billing](../comparisons/benchmarks-and-billing.md)) |
| Access | Paid plans: **Pro**, **Max**, **Ultra**, **Team** and **Enterprise** |
| Best for | Chatting and delegating in one app, with work that continues after you close the laptop |
| Main cost | When it uses your own computer there is no sandbox, so you have to choose the approval mode with care |
| Official page | https://claude.com/resources/articles/cowork-is-now-claude |

The map profiles Anthropic's coding agent ([Claude Code](claude-code.md)) and its developer-hosted agents ([Claude Managed Agents](claude-managed-agents.md)) separately. Claude Tag (Claude in Slack) is a Team and Enterprise product, so it is not covered here.

## When To Pick It

- You want **one app** for asking and delegating: no switch between a chat product and an agent product.
- You want work to **continue after you close the laptop**, and to recur on a schedule.
- You want to choose how much the agent may do on its own, per task.

## When Not To Pick It

- You are on Free: Cowork is on paid plans.
- You want the agent to be contained when it uses your own computer. Anthropic says plainly that computer use "has no sandbox between Claude and what's on your screen".
- You want it to run in other Chromium browsers or on mobile browsers: Claude in Chrome does not.

## Permissions And Data

Three approval modes: **Manually approve**, **Automatically approve** (an automated check screens actions for safety) and **Skip all approvals** (nothing checks its actions). Connector settings change this: in Auto, most connector tools you set to "Always allow" run without that check, and a tool set to "Always ask" (rolling out) asks even in Skip. By default it asks before permanently deleting files in folders you connected. In the new Claude experience the choice is Auto, "rolling out as the default on Pro, Max, Ultra, and Team plans", or Manual, the default on Enterprise except in the Chrome side panel: check which one you are on. Anthropic recommends manual approval for sensitive files, new tools and anything hard to undo, such as sending messages or making purchases. In Chrome, a safety classifier validates each action before it runs. Memory works across chat and Cowork (since Aug 25 2026), is listed item by item under Settings → Memory where you can edit or delete it, keeps topics such as health or beliefs out unless you turn on sensitive topics, and is on by default for Free, Pro and Max. Training on consumer plans is your choice: if you allow it, data is retained for five years; if not, the 30-day retention period continues.

## Bottom Line

An agent folded into the default app rather than sold as a separate product, with three explicit modes for the axis that matters most: how much it may do without asking. Pick a mode deliberately; "Skip all approvals" means exactly that.

## Sources

- [Claude Cowork and chat merge into one Claude (Sept 16 2026)](https://claude.com/resources/articles/cowork-is-now-claude) · [Claude in Chrome is generally available (Aug 26 2026)](https://claude.com/resources/articles/claude-in-chrome-generally-available)
- [Claude release notes](https://support.claude.com/en/articles/12138966-release-notes) · [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)
- [Updates to consumer terms](https://www.anthropic.com/news/updates-to-our-consumer-terms)
