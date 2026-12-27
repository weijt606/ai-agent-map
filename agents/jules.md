# Jules

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/jules.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](jules.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Discontinued. Google is shutting Jules down on December 31, 2026, and set it to go read-only after November 11. Do not start with it; if you used it, export your data first.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Google |
| Route | Managed cloud coding agent (being shut down) |
| Status | [Announced October 29, 2026](https://jules.google/docs/changelog/): sessions could be finished until November 11, then read-only, then closed on December 31 |
| Open source | No |
| Best for | Nobody new. Existing users only need it to export their history |
| Main cost | Anything stored only in Jules should be exported before the closing date |
| Official website | https://jules.google/ |

## When To Pick It

- Only if you already used it and still need to export your data before it closes.

## When Not To Pick It

- You are choosing a tool now. It closes on December 31, 2026.

## If You Used It

- **Your code is safe.** Google says code, branches and pull requests "already live in GitHub, so they stay where they are".
- **Export the rest before December 31.** The export covers account settings, environment variables, scheduled tasks, connected repositories, memories, setup scripts and every session with its prompt, plan, activity log and patches.
- **How.** Run `npm install -g @google/jules`, then `jules login`, open a CLI coding agent in your home directory and paste the export prompt from [Google's announcement](https://jules.google/docs/changelog/). The exported folder can hold secrets from your environment variables, so keep it out of any repository.

## What To Use Instead

Google names no direct replacement. It says what it learned goes into other products, including [Google Antigravity](antigravity.md), whose agents run on your own machine, so it is not a like-for-like swap. For handing over a task and getting a pull request back:

- [Codex](codex.md): cloud tasks as part of OpenAI's coding agent.
- [Devin](devin.md): a managed cloud agent built around delegation.
- [GitHub Copilot](github-copilot.md): assign it a GitHub issue and it opens a pull request.

## What It Was

Jules cloned a GitHub repository into a Google-run cloud VM, planned the work, and returned a diff or pull request. It had a web app, a CLI and a REST API that never left alpha.

## Bottom Line

Jules is part of the history of cloud coding agents, not a choice for 2027. Export what you need and move on.

## Sources

- [Jules changelog, "Jules Turndown" (2026-10-29)](https://jules.google/docs/changelog/) · [Jules docs](https://jules.google/docs/) · [Jules API reference](https://jules.google/docs/api/reference/)
