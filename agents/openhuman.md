# OpenHuman

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/openhuman.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](openhuman.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: OpenHuman is an early-beta open-source assistant that connects to 100+ of your apps. It runs on your computer, but by default its memory is stored in the vendor's hosted service and actions run without asking.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | tinyhumansai (created by @senamakel) |
| Route | Personal assistant and agent harness, self-run with hosted services by default |
| Open source | Yes (GPL-3.0) |
| Status | Early beta |
| Surfaces | Desktop app (macOS, Windows, Linux), terminal, headless server, messaging channels |
| Models | Vendor-managed route, your own provider keys, or local models through Ollama, LM Studio or MLX |
| Best for | People who want many app connections in one assistant and accept a hosted backend |
| Main cost | Hosted by default, beta gaps, and safety settings you have to turn on |
| GitHub repo | https://github.com/tinyhumansai/openhuman |

## Before You Connect Your Accounts

- **Your memory leaves your machine.** The [privacy page](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-and-security.md) says workspace files and settings stay local, but "Your memory does not". It is stored in CortexDB, hosted by the vendor or at an address you choose, and "the hosted service can read what it stores". Without either, memory is off. Voice input is also sent to an online service to be turned into text.
- **Approvals are off by default.** [Actions run without a prompt](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/approval-gate.md), apart from a few forced cases, until you set `[autonomy] enabled = true`.
- **Local-only mode exists.** It blocks cloud models, web tools and app connections, and [needs your own model server](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-mode.md), plus your own CortexDB on the same computer if you want memory. Voice input is the exception: it still goes to an online speech-to-text service, so turn voice off if that matters to you.
- **Keep it updated.** The project published 12 [security advisories](https://github.com/tinyhumansai/openhuman/security/advisories) in October 2026, two of them critical. All are fixed in the current release.

## When To Pick It

- You want one assistant connected to mail, calendar, notes and chat, and the hosted parts are acceptable to you.
- You build in Rust and want an agent library as well as an app.

## When Not To Pick It

- You need memory to stay on your machine without running a database.
- You want approvals on from the start, or a stable product.
- You need a permissive licence. GPL-3.0 can limit use inside a closed product.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| App connections | Very strong | 100+ apps through Composio, plus MCP and skills |
| Memory | Medium | Covers chats, documents and learnings, but is off until you sign in or connect your own CortexDB. On the main branch, [the first turn can start without it](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/memory.md) |
| Human approval | Medium | Available, but off by default |
| Local operation | Medium | Possible with extra setup and fewer features |

## Operating Cost

Complexity is Medium with the hosted services and High if you run everything yourself.

## Bottom Line

Earlier versions kept a local "Memory Tree", and many articles still describe it. That design has been [removed](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/overview/roadmap.md). Judge today's OpenHuman as a hosted-by-default assistant with open code.

The documentation describes the main branch, which is newer than the last release checked here (v0.64.15, October 9, 2026), so details can differ.
