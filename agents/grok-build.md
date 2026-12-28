# Grok Build TUI

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/grok-build.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](grok-build.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Grok Build TUI is SpaceX's terminal coding agent, run with the `grok` command. Version 2, released on November 30, 2026, joined the older Grok CLI with Cursor's `agent` command. Pick it if you want Grok in the terminal with a way to hand work to the cloud.

> **Two products share one name.** This page covers the `grok` command. The desktop app with the editor is [the former Cursor](cursor.md), a separate install with separate settings and permissions.

> **The public source is not version 2.** `xai-org/grok-build` is Apache-2.0, but it was last updated on September 29, 2026, two months before version 2. It is a periodic copy of an internal repository and does not accept outside contributions. Treat version 2 as closed until newer source appears.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | SpaceX, under the SpaceXSI brand (earlier xAI, then SpaceXAI) |
| Route | Direct execution: the vendor's own terminal coding agent |
| Open source | The older version only: Rust, Apache-2.0, no outside contributions |
| Models | Grok and Composer. `/model` also lists other vendors' models and open models, depending on your plan. `config.toml` can add a compatible endpoint with your own key |
| Best for | Developers who want Grok models in the terminal, in scripts or in an editor over ACP |
| Main cost | Tied to a SpaceXSI account or API key; the current version cannot be read or built from public source |
| Current version (2026-12-28) | 2.0.25 on the stable update channel (2026-12-18). The newest changelog entry is 2.0.13 (2026-12-05) |
| Platforms | macOS, Linux with glibc 2.28+, Windows through PowerShell or WSL |
| Documentation | https://docs.grok.com/build/overview |
| GitHub repo | https://github.com/xai-org/grok-build |

## What Changed In Version 2

| Older Grok CLI | Version 2 |
| --- | --- |
| Its own agent, separate from Cursor's `agent` command | One `grok` command: the Grok interface with an updated version of Cursor's agent underneath |
| Grok by default; other models only through your own endpoint | The model list also has other vendors' models and open models, if your plan includes them |
| No handover to the cloud (Cursor's `agent` already had it) | Cloud send passes the session to a cloud agent. Remote Control lets you follow a local session from a phone |
| Subagents that report to the main agent | Agents can also message each other, and a JavaScript workflow can run many of them |

To update, run `grok update --channel unified` from the older Grok CLI, or `cursor-agent update --channel grok` from the older `agent` command. If `grok --version` starts with `2.`, you have the new one. `grok update --legacy-stable` goes back if you came from the Grok CLI.

## When To Pick It

- You use Grok models and want the agent and the model from the same vendor.
- You want one command for interactive work, scripts and CI (`grok -p`), and editors that speak ACP.
- You start work in the terminal and want to finish it in the cloud or follow it from a phone.
- You are moving from another tool. `/import-claude`, `/resume-claude` and `/resume-codex` bring over settings or sessions.

## When Not To Pick It

- You want to read, change or build what you run. Choose [OpenCode](opencode.md), [Pi](pi.md), [jcode](jcode.md) or [Codex](codex.md).
- You want a tool that favours no vendor. You can add your own endpoints here, but the account, plan and defaults are SpaceX's. [OpenCode](opencode.md) and [Pi](pi.md) are built around connecting many providers.
- You are on the free or Plus plan and want the cloud or phone features. Cloud agents and the phone app start at Premium or come with an older paid Cursor plan.
- You need a settled tool. Version 2 is a month old, and it has its own installer and update channel.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Terminal workflow | Very strong | Full-screen interface with plan and ask modes |
| Code execution | Very strong | Shell, file edits and search, with an optional sandbox |
| Several agents at once | Strong | Built-in subagents, messages between agents and workflows |
| Delivery surfaces | Strong | Terminal, headless runs, ACP editors, cloud send and Remote Control |
| Memory | Medium | Memory across sessions is on by default |
| Extensibility | Strong | MCP, skills, plugins and hooks |
| Model choice | Medium | The built-in list depends on the plan; your own endpoints need manual setup |
| Community development | Not the goal | Outside contributions are not accepted |

## Safety Settings To Check First

- **The sandbox is off by default.** Turn it on with `grok --sandbox workspace`, or `strict` for code you do not trust. On macOS, `strict` and `read-only` do not block network access for the commands it runs.
- **Auto is the default permission mode.** A classifier approves calls it considers safe. If Auto is not available, Grok asks you. `deny` rules apply in every mode.
- **Cloud send uploads your changes.** It pushes them to a new branch on `origin`, including uncommitted files, and the branch stays there until you delete it. It skips files that git ignores and common credential files such as `.env`; any other file with a secret in it is sent. The conversation goes along too.

## Lineage Note

The public source states in its third-party notices that it contains tool code ported from [Codex](codex.md) and [OpenCode](opencode.md). Whether that is still so in version 2 cannot be checked from outside.

## Operating Cost

Complexity is Low to Medium. Installing is one command (`curl -fsSL https://x.ai/cli/unified/install.sh | bash`, or the PowerShell version), and the first start opens a browser to sign in. The address `x.ai/cli/install.sh` installs the older version. The larger cost is dependence on one vendor for the account, the plan and the update channel.

## Bottom Line

Version 2 is a much wider tool than the Grok CLI this page used to describe: more models, several agents and a path to the cloud. It is also less open, because the public source stopped before it. For the vendor's own equivalents elsewhere, see [Codex](codex.md), [Claude Code](claude-code.md) and [Kimi Code](kimi-code.md). For all of them side by side, see [coding CLI agents](../comparisons/coding-cli-agents.md).

## Sources

Checked on 2026-12-28 against the vendor's pages and the repository. This page is based on documentation; version 2 was not test-run. [What is new](https://docs.grok.com/build/whats-new) · [Overview](https://docs.grok.com/build/overview) · [Permissions](https://docs.grok.com/build/features/permissions) · [Sandbox](https://docs.grok.com/build/features/sandbox) · [Settings](https://docs.grok.com/build/settings/reference) · [Rename announcement](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) · [Changelog](https://grok.com/product/build/changelog) · [Repository](https://github.com/xai-org/grok-build)
