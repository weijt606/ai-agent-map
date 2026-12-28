# Grok Build desktop app (formerly Cursor)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/cursor.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](cursor.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: the Grok Build desktop app is the AI editor that used to be called Cursor. SpaceX acquired Cursor in August 2026 and renamed it on November 30. Pick it if you want an editor, parallel agents and cloud agents in one product, and you accept that cloud agents and other vendors' models now depend on your plan.

> **Two products share one name.** This page covers the desktop app: the editor and the Agents Window. The `grok` command is a separate install with its own settings and permissions; see [Grok Build TUI](grok-build.md).

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | SpaceX, under the SpaceXSI brand. Anysphere, the company behind Cursor, was acquired; the announcement is dated August 14, 2026 |
| Former name | Cursor, until November 30, 2026 |
| Route | Editor-centric: an AI editor with an Agents Window, cloud agents, web and mobile |
| Open source | No. `cursor/cursor` on GitHub does not contain the editor's source |
| Models | Grok and Composer on every plan. Models from Anthropic, Google, OpenAI and Meta need Premium or above, or an older Cursor plan that includes them |
| Best for | Editor-led teams that want coding, delegation and review in one product |
| Main cost | A closed, broad product in the middle of a rename, with other vendors' models billed separately on the new plans |
| Official website | https://grok.com/product/build |
| Download | https://cursor.com/download (still the official address on 2026-12-28) |
| Documentation | https://docs.grok.com/build |

## What Changed From Cursor

| Cursor | Now |
| --- | --- |
| The Cursor editor | The Grok Build desktop app. The announcement says the IDE, agent sessions and third-party models "all work as they did before" |
| Agents Window built on VS Code internals | Rewritten and in open beta. It no longer uses VS Code internals; the web version shares its foundation |
| `agent` command | Merged with the older Grok CLI into the new `grok` command. The announcement says automations that call `agent` keep working |
| Pro, Pro+, Ultra, Start and Teams plans | "Legacy plans" that keep working as they are. New customers join The X Subscription, which covers Grok, Grok Build and X |
| Other vendors' models included in Pro, Pro+, Ultra and Teams | Still so on those older plans. On the new plans they are not included: Premium and above can use them, paid from prepaid credit |
| `@Cursor` in chat tools | `@Build` in Slack and Microsoft Teams. The December 7 changelog still gives `@cursor` for GitHub pull requests |
| `.cursor/` settings | Still read, including `.cursor/skills/` and `.cursor/permissions.json` |

Joining your Grok and Grok Build accounts under The X Subscription is permanent. The documentation says it cannot be undone, by you or by support, so compare what you have now before you switch.

## When To Pick It

- You used Cursor and it worked for you. This is the same product line, and older plans continue.
- You want one product for local edits, several agents at once, cloud agents and code review.
- You want to choose between Grok, Claude, Gemini and GPT models in one editor, and your plan allows it.
- You want cloud agents to use your own machines. Self-Hosted Machines run the tool calls on hardware you control, though the agent itself still runs in Grok Build's cloud.

## When Not To Pick It

- You need open source, or a setup where nothing goes through the vendor. Even with your own API key, requests pass through its servers.
- You are on the free or Plus plan and want cloud agents, the phone app, or Claude, Gemini or GPT. These start at Premium or come with an older paid plan. Plus does not accept your own API keys either.
- You need a settled product. Names, plans, commands and documentation addresses all changed within a month, and some pages still say Cursor.
- You only want a terminal agent. Compare [coding CLI agents](../comparisons/coding-cli-agents.md) instead.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Editor workflow | Very strong | The full editor is still there next to the Agents Window |
| Cloud agents | Strong | Premium and above, or an older paid plan. Isolated cloud machines, Automations that start on a schedule or an event, and iOS and Android apps |
| Rules / skills / MCP | Strong | Skills load from `.agents/skills/` and `.cursor/skills/` |
| Integrations | Strong | GitHub, GitLab, Slack, Microsoft Teams, Linear and Jira |
| Approvals | Medium | Three run modes, explained below |
| Self-hosting | Weak | Tool calls can run on your machines; the agent loop cannot |

## Approvals And Data

**Run modes.** Auto-review, the recommended mode, runs allowlisted calls at once, puts other shell commands in a sandbox when it can, and sends the rest to a classifier. The documentation says Auto-review "is not a security boundary". Allowlist runs only what you approved in advance without asking. Run Everything asks nothing and uses no sandbox.

**Training.** With Privacy Mode on, your code is not used for training. With it off, the vendor says it may store code and prompts and use them to train its models. Privacy Mode is on by default for Enterprise. The vendor's pages disagree about other teams, so check the setting yourself, on personal plans too. Zero data retention does not apply when you use your own API key, and some models are outside it.

## Security Record

- **October 29, 2026: a malicious extension in Cursor's extension marketplace.** An attacker used a stolen credential to place fake copies of Anthropic's Claude Code extension (versions 2.1.312 and 2.1.313) on the marketplace's cache. They were available for about 11 hours, and at most 5,000 users may have received them. If you installed or updated that extension in Cursor on that day, removing it may not be enough: follow the [security notice](https://cursor.com/blog/claude-code-extension-security-notice).
- **The same attacker had already copied customer data.** The [November 13 report](https://cursor.com/blog/security-incident-update) says it began with a key issued to a supplier. The data included some support emails and coding sessions from fewer than 0.05% of the users who had Privacy Mode off. Less than 0.01% of customers had API credentials exposed. Some of Cursor's own archived source code was reached too. The company says customers' code repositories were not affected and that it contacted everyone who was.
- **August 27, 2026: misuse by an attacker.** [Gambit Security reported](https://gambit.security/blog-posts/aurora-ransomware-targets-esxi-abuses-cursor-agent-for-exploitation) that an operator used Cursor Agent for intrusion work inside ten organizations between April 8 and May 21, 2026.

## OpenAI Models

OpenAI planned to stop supplying its models after the acquisition, with November 12 as the cutoff. It extended that date and then reached a new agreement with SpaceX on December 2, [WinBuzzer reported](https://winbuzzer.com/2026/12/03/openai-deal-keeps-gpt-models-in-spacex-coding-app-xcxwbn/). The model page lists GPT-6 models on 2026-12-28. If your work depends on one vendor's model here, keep a second tool that can run it.

## Operating Cost

Complexity is Medium. Installing it is easy. The work is in deciding which plan covers the models you use, whether to join accounts, and how much the agent may do without asking. Teams should also check scripts, allowlists and internal guides that still say Cursor.

## Bottom Line

If you liked Cursor, you can stay: the editor continues and older plans still work. If you are new, compare the plan's model list first, because the choice between vendors that made Cursor popular now starts at Premium. The closest alternatives are [Devin Desktop](windsurf.md), [Google Antigravity](antigravity.md) and [TRAE](trae.md).

## Sources

Checked on 2026-12-28 against the vendor's pages, except where a line names another source. This page is based on documentation; the app was not test-run. [Rename announcement](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) · [Acquisition](https://cursor.com/blog/joining-spacex) · [Models and plans](https://docs.grok.com/build/agents-window/models-and-pricing) · [Legacy plans](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans) · [Joining accounts](https://docs.grok.com/x-subscription/unify-accounts) · [Run modes](https://docs.grok.com/build/agents-window/agent/security/run-modes) · [Data use](https://cursor.com/data-use) · [Privacy](https://docs.grok.com/build/agents-window/help/security-and-privacy/privacy) · [Where cloud agents run](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/choose-runtime) · [Changelog](https://cursor.com/changelog)
