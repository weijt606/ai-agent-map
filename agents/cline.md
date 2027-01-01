# Cline

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/cline.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](cline.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Cline is an open-source coding agent for your editor. You decide which types of action need your approval, but check the settings first: by default, the current extension's code does not ask before editing files.

> **Acquired by Replit (2026-12-16):** Replit announced it has acquired Cline, and the whole team joins Replit. Cline says the code stays open source under Apache 2.0. New Cline account sign-ups closed the same day, subscriptions will not renew, and Cline credits and ClinePass can be used only until **January 15, 2027**. The announcement mentions no change to running Cline on your own provider keys. Sources: [Replit](https://replit.com/news/replit-acquires-cline), [Cline](https://cline.bot/announcement).

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Cline (owned by Replit since Dec 16 2026) |
| Route | Editor-native coding agent with approval settings |
| Open source | Yes, [Apache-2.0](https://github.com/cline/cline/blob/HEAD/LICENSE) |
| Best for | High-control local editor workflows |
| Main cost | You have to set the approvals you want, and each one interrupts the work |
| Official website | https://docs.cline.bot/ |
| GitHub repo | https://github.com/cline/cline |

## When To Pick It

- You want to choose which types of action need your approval.
- You want code edits, terminal work, and browser debugging in one editor-centered loop.
- You expect MCP to be part of the tool story.

## When Not To Pick It

- You want background work to be the main way of working. Cline can [run agents on a schedule](https://docs.cline.bot/cli/scheduling), but those runs approve their own tool calls.
- You expect it to ask before every change without setting that up. See the approval defaults below.
- You need a centrally managed team cloud agent platform.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| File editing | Strong | Editing inside the editor is first-class |
| Terminal execution | Strong | Good for live command workflows |
| Browser use | Strong | Especially useful for UI debugging |
| MCP | Strong | A key extension path |
| Human approval | Strong once set | Separate switches for reading, editing, commands, browser and MCP |

## Approval Defaults

Checked 2026-12-31 by reading, not by running it. In extension v4.1.30, [the default settings](https://github.com/cline/cline/blob/v4.1.30/apps/vscode/src/shared/AutoApprovalSettings.ts) approve reading, editing, browser and MCP actions automatically, and ask before commands. The CLI [approves all tools by default](https://docs.cline.bot/cli/cli-reference). Cline's [getting-started guide](https://docs.cline.bot/usage/ide) still says every file edit and command needs your approval, so the guide and the code disagree. Check the auto-approve settings before you give it real work.

## Operating Cost

Complexity is Medium. Installing it is easy. Deciding which actions should wait for you, and living with the interruptions, takes more thought.

## Bottom Line

Cline lets you decide, by type of action, where a person has to agree. Set that up yourself instead of relying on the defaults, and keep the change of owner in mind.
