# cc-haha

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/cc-haha.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](cc-haha.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: cc-haha (formerly "Claude Code Haha") is a desktop and mobile coding-agent app whose engine is a modified copy of Claude Code's own source. The repository's first README called it a runnable version "repaired from Claude Code's leaked source", and its first LICENSE said all original copyrights belong to Anthropic. It does not drive an installed Claude Code; it ships its own build of that engine and lets you point it at Claude, ChatGPT, Grok, Chinese model APIs or a local model. The code is now under a custom noncommercial source-available license. Read the provenance section before anything else.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | An individual maintainer (GitHub `NanmiCoder`; site [cchaha.ai](https://cchaha.ai)). The LICENSE names "cc-haha" as copyright holder |
| Route | Direct execution (desktop GUI around its own Claude Code–derived engine, not a layer on top of your installed Claude Code) |
| Repository | [`NanmiCoder/cc-haha`](https://github.com/NanmiCoder/cc-haha): custom license (GitHub reports `NOASSERTION`), TypeScript, 15,712 stars as of 2026-12-03 (repo created 2026-03-31) |
| Provenance | First commit (2026-03-31): "init: add source code from src.zip". The README that day: "基于 Claude Code 泄露源码修复的**本地可运行版本**" ("a locally runnable version repaired from Claude Code's leaked source"). The LICENSE until July 2026: "based on the Claude Code source code leaked from the Anthropic npm registry on 2026-03-31. All original source code copyrights belong to Anthropic." Current docs: "The engine inside cc-haha is a CLI built from repaired Claude Code sources". Anthropic's own [`claude-code` LICENSE](https://github.com/anthropics/claude-code/blob/main/LICENSE.md) reads "© Anthropic PBC. All rights reserved." |
| Open source | No. The LICENSE says it is "a custom source-available license, not ... an OSI-approved open-source license". It was relicensed to MIT on 2026-07-29 under "Copyright (c) 2026 cc-haha", then to the **cc-haha Community Source License 1.0** on 2026-10-15: noncommercial and internal use allowed; paid client work, commercial deliverables, paid customization and commercial redistribution need written permission. The current LICENSE does not mention Anthropic |
| Form factor | Electron desktop app for macOS, Windows and Linux with a bundled CLI (`claude-haha`, alias `cc-haha`); Android APK and iOS TestFlight apps; a phone-browser (H5) client; chat control through Telegram, Feishu, WeChat, DingTalk, WhatsApp, WeCom, QQ and Slack |
| Engines | The bundled Claude Code–derived engine, plus the Antigravity CLI over ACP as a second engine |
| Models and billing | Your own accounts or keys. It "ships without a model": sign in to Claude (Pro / Max or an API account), ChatGPT, Grok or DeepSeek; paste a key for DeepSeek, Kimi, Zhipu GLM or another Anthropic- or OpenAI-compatible service; or use LM Studio or Ollama locally. The README carries sponsor banners for third-party API relay services |
| Default model | None. You pick a provider and default model in **Settings → Providers** on first launch |
| Default safety posture | New chats start in **Ask permissions** (`permissionMode: 'default'` in the desktop settings store): "it stops and asks before writing a file or running a risky command." Auto and Bypass modes need a one-time confirmation. Exception: in the source, a scheduled task saved from the task editor as "open a new chat each time" is sent with `permissionMode: 'bypassPermissions'`. H5 remote access is off by default |
| Best for | Someone who wants the Claude Code workflow in a GUI with any model, phone and IM approvals, and accepts the provenance and license terms below for personal or internal use |
| Main cost | Built on Anthropic's proprietary source; noncommercial license; data lives in the same `~/.claude` directory as Claude Code; the upstream runtime's telemetry stays on unless you set environment variables |
| Docs | [cchaha.ai](https://cchaha.ai) · [English docs in the repo](https://github.com/NanmiCoder/cc-haha/tree/main/docs/en) |

## What It Is

The current README calls it "a **desktop Claude Code workspace** for macOS, Windows, and Linux". The getting-started page is more precise about the engine: "Claude Code is Anthropic's command-line coding agent. The engine inside cc-haha is a CLI built from repaired Claude Code sources (it's called `claude-haha` in this repo), and the desktop app is the graphical shell wrapped around it." So "You don't install Claude Code first", and "Permission prompts, subagents, Skills, MCP, memory — it's the same machinery". The `src/` tree still has Claude Code's layout (`QueryEngine.ts`, `Tool.ts`, `coordinator/`, `memdir/`, an `ink/` terminal UI).

Around that engine it adds:

- **Workbench**: tabbed sessions, Cmd+K search across sessions, branch or isolated worktree launch, a per-turn file list with syntax-highlighted diffs and whole-turn undo, and a built-in browser preview.
- **Any model**: Claude, ChatGPT, Grok and DeepSeek sign-in, presets for Chinese model APIs, local LM Studio and Ollama, plus image generation.
- **Multi-agent views**: a visual SubAgent manager, an **Agent Teams** workbench (members, tasks, a message feed, a dependency-lane canvas), and "Dynamic Workflow orchestration", where "the model writes and runs orchestration scripts on the fly".
- **Away from the desk**: a paired phone app or phone browser to "approve tool calls, answer questions, start new tasks, review changes, and stop work", over the same Wi-Fi or a Cloudflare tunnel; the same approvals in eight IM apps.
- **Extras**: Computer Use on all three OSes (Vercel Labs' Apache-2.0 `agent-desktop` on Windows and Linux), a ClawHub / SkillHub skill marketplace, scheduled tasks, local model-request tracing, voice input, themes and desktop pets.

## When To Pick It

- You want Claude Code's agent loop, tools and memory in a GUI and do not want a terminal at all.
- You want that loop on a model other than Claude, including local models, without wiring a proxy yourself.
- You want to approve tool calls from your phone or from WeChat, Feishu or DingTalk, and the interface languages you need are covered (the mobile app is Chinese only).
- Your use is personal, educational, research or internal to your organization, and you have weighed the provenance yourself.

## When Not To Pick It

- **You need clean provenance.** By its own repository history, the engine comes from Claude Code source that the project's first LICENSE described as leaked and owned by Anthropic, and Anthropic's published license for Claude Code is "All rights reserved". The later MIT and Community Source licenses are granted by "cc-haha", and the current LICENSE says it "grants only rights the Licensor is entitled to grant." This map cannot tell you what rights anyone has in that code; if it matters to you or your employer, do not adopt it without legal advice.
- **You want to use it for paid work.** The license requires written permission for "paid client work ... even when the delivered output contains no cc-haha code", for commercial deliverables, and for paid customization or hosting.
- You want the official Claude Code. Use [Claude Code](claude-code.md) itself; cc-haha is a separate project, not an Anthropic product.
- You keep official Claude Code on the same machine and want the two kept apart. cc-haha's data storage "defaults to `~/.claude`", the directory Claude Code also uses; a portable mode can move it.
- You want scheduled jobs to keep asking permission. Standalone new-chat tasks from the task editor run with bypass permissions in the current source, and "the working directory is ... not a file-access sandbox".
- You want a small, stable surface. Releases are frequent (v0.9.1 to v0.9.3 in four days) and the feature list is very wide.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Very strong | The Claude Code toolset, MCP with a GUI manager, skills and a skill marketplace, Computer Use, web search, image generation |
| Code execution | Very strong | Shell and file tools inside chosen folders or isolated worktrees, with per-turn diffs and undo |
| Delivery surfaces | Very strong | Desktop on three OSes, bundled CLI, Android, iOS TestFlight, phone browser, eight IM apps |
| Human approval | Strong | Ask-first default, five modes, GUI, phone and IM approvals; but standalone scheduled tasks run in bypass mode |
| Coordinated multi-agent | Medium | SubAgents, Agent Teams and model-written workflows, inherited from the engine and given a GUI |
| Memory | Medium | Claude Code's file-based memory; "Auto-dream" consolidation is off by default |
| Scheduling | Medium | Cron or one-off tasks that need the app open and the computer awake |
| Model breadth | Strong | Claude, ChatGPT, Grok, DeepSeek, Chinese APIs, any compatible endpoint, local models |
| Governance | Weak | Proprietary upstream source, a custom noncommercial license, one maintainer, relicensed twice since April 2026 |

## Operating Cost

Low to install: download the installer from Releases, add a provider and default model in Settings, and pick a folder. The README says "Public macOS releases require signing and notarization", and unsigned Windows installers may trigger SmartScreen. Data stays local under `~/.claude` and the app-data directory, and "the project itself does not operate a cloud backend that receives session content". Two things go further than that: the privacy page says the "bundled upstream agent runtime may contact diagnostic, analytics, or feature-flag services", reduced by `DISABLE_TELEMETRY=1` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`; and remote access puts session content through the IM platform or Cloudflare. The H5 link "carries the server address and token", which the docs say to treat as the credential. While remote access is on, cc-haha keeps the computer awake by default. The latest release is v0.9.3 (2026-12-01), with mobile app 0.1.9.

## Relationship To The Rest Of This Map

cc-haha looks like the desktop workbenches in the orchestration layer ([Orca](orca.md), [T3 Code](t3-code.md), [Paseo](paseo.md), [Paradev](paradev.md)), but it is built differently. Those four run the official Claude Code or Codex you installed and signed in to; cc-haha ships its own engine made from Claude Code's source and swaps the model underneath. Functionally it is closest to [Claude Code](claude-code.md) itself with a GUI, phone and IM front end, and to [ZCode](zcode.md), another desktop agent you check on from WeChat or Feishu. If you only want Claude Code on a non-Anthropic model, the vendor-neutral, MIT-licensed [OpenCode](opencode.md) is the clean-provenance route.

## Bottom Line

cc-haha is a feature-rich GUI around a Claude Code–derived engine, with any-model support and phone and IM approvals, and its defaults for interactive chats are cautious. The deciding fact is not a feature: by its own history it is built from Claude Code source that the project once called leaked and Anthropic's, now relicensed by the project for noncommercial use. Treat it as personal or internal tooling at most, and only after you have decided you are comfortable with that.

## Sources

- [NanmiCoder/cc-haha README](https://github.com/NanmiCoder/cc-haha/blob/main/README.en.md) · [LICENSE](https://github.com/NanmiCoder/cc-haha/blob/main/LICENSE) · [LICENSING.md](https://github.com/NanmiCoder/cc-haha/blob/main/LICENSING.md) · [NOTICE](https://github.com/NanmiCoder/cc-haha/blob/main/NOTICE) · [THIRD_PARTY_LICENSES.md](https://github.com/NanmiCoder/cc-haha/blob/main/THIRD_PARTY_LICENSES.md) · [Releases (v0.9.3, 2026-12-01)](https://github.com/NanmiCoder/cc-haha/releases) · [cchaha.ai](https://cchaha.ai)
- Provenance: [first commit `f5a40b8`](https://github.com/NanmiCoder/cc-haha/commit/f5a40b86dede580f6543bf8926c9af017eea9409) · [README at `76d21dd` (2026-03-31)](https://github.com/NanmiCoder/cc-haha/blob/76d21ddf33/README.md) · [LICENSE at `8bb3c0e` (2026-04-04)](https://github.com/NanmiCoder/cc-haha/blob/8bb3c0e116/LICENSE) · [MIT relicense `9e9b5ee` (2026-07-29)](https://github.com/NanmiCoder/cc-haha/commit/9e9b5eeeae) · [Community Source License `2447370` (2026-10-15)](https://github.com/NanmiCoder/cc-haha/commit/2447370b57) · [anthropics/claude-code LICENSE.md](https://github.com/anthropics/claude-code/blob/main/LICENSE.md)
- Source defaults: [`settingsStore.ts`](https://github.com/NanmiCoder/cc-haha/blob/main/desktop/src/stores/settingsStore.ts) · [`NewTaskModal.tsx`](https://github.com/NanmiCoder/cc-haha/blob/main/desktop/src/components/tasks/NewTaskModal.tsx)
- Docs: [What cc-haha is](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/start/index.md) · [Connect a model](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/start/models.md) · [Privacy](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/start/privacy.md) · [Sessions and permission modes](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/sessions.md) · [Settings](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/settings.md) · [Scheduled tasks](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/schedule.md) · [Mobile, H5 and remote](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/remote.md) · [IM integrations](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/im/index.md) · [Multi-agent](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/internals/agent.md) · [Memory](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/internals/memory.md)
