# Continue

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/continue.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](continue.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Continue is an open-source coding assistant for VS Code, JetBrains and the terminal that works with the model you choose. It is no longer maintained: Cursor acquired it and the repo is read-only, so do not start with it.

> **No longer maintained (checked 2026-12-31):** the [README](https://github.com/continuedev/continue) says the repository "is no longer actively maintained and is read-only for all users", under a "Final 2.0.0 Release". The [website](https://continue.dev) says "Continue was acquired by Cursor". Cursor itself has since been renamed the [Grok Build desktop app](cursor.md). The capability table below describes the product before that.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Continue Dev, Inc., acquired by Cursor |
| Status | No longer maintained; 2.0.0 is the final release |
| Route | Open-source editor-centric AI assistant |
| Open source | Yes, Apache 2.0 |
| Best for | People who already use it and accept that it gets no more updates |
| Main cost | No further fixes or security updates from the project, and you set up the model yourself |
| Official website | https://continue.dev |
| GitHub repo | https://github.com/continuedev/continue |

## When To Pick It

- You already use it, it still works for you, and you accept that nobody is maintaining it.
- You want to fork it: the code is open under Apache 2.0.

## When Not To Pick It

- You are choosing a tool now. For an open-source assistant in your editor, compare [Cline](cline.md), and read about its own change of owner first.
- You need security fixes or support for new models.
- You want a team service. Check whether the hosted parts still run before you rely on them.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Autocomplete | Strong | Tab completion with any model |
| Chat | Strong | Inline chat in the editor |
| Code editing | Strong | Inline edit and refactor |
| Agent mode | Medium | Agentic workflows available but less mature than Grok Build (formerly Cursor) or Cline |
| Model flexibility | Very strong | Cloud, local, or self-hosted — any provider |
| Team config | Strong | Hub and Mission Control for distributing assistant settings |
| CI integration | Medium | PR checks via markdown rules |
| Standalone runtime | Limited | A CLI exists; the main surfaces are the VS Code and JetBrains extensions |

## Operating Cost

You choose the provider, manage keys or local GPUs, and configure the assistant. Since the project has stopped, you also carry the risk that editor or model changes break it.

## Bottom Line

Continue gave people an open-source assistant with their own choice of model. The code is still there, but the project has ended, so it is a poor starting point today.
