# MiMoCode

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/mimocode.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](mimocode.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: MiMoCode is Xiaomi's official terminal coding agent. It works much like Claude Code and can keep project memory in local files across sessions, but that memory is becoming an option you turn on yourself.

> **Distinct from [CodeWhale](codewhale.md):** CodeWhale is a third-party Rust TUI that *wraps* the DeepSeek + MiMo models. MiMoCode (`XiaomiMiMo/MiMo-Code`, launched 2026-06-10) is Xiaomi's own first-party CLI for the MiMo line. Same model family in the picture, different vendor and codebase.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Xiaomi (MiMo team) |
| Route | Direct execution — terminal coding agent |
| Open source | Yes |
| Implementation | TypeScript |
| License | MIT |
| Models | MiMo Auto (free zero-config channel, limited time; still listed in the npm README updated 2026-10-12, no longer in the main README); Xiaomi MiMo Platform; any mainstream LLM API |
| Best for | Developers who want a terminal coding agent for long work on one project, with file-based memory they can read and edit |
| Main cost | Young (launched June 2026) — feature surface and stability are still moving fast |
| GitHub repo | https://github.com/XiaomiMiMo/MiMo-Code |

## When To Pick It

- You want project memory built in, not added on: MiMoCode can keep a project `MEMORY.md`, automatic session checkpoints, scratch notes and per-task progress, all searchable by keyword (SQLite FTS5). A change to the main branch on 2026-12-26 made this [off by default](https://github.com/XiaomiMiMo/MiMo-Code#persistent-memory): start with `MIMOCODE_ENABLE_MEMORY=1`. Releases before that change have it on.
- You want zero-config startup — the built-in **MiMo Auto** channel is free for a limited time (per the npm README, as of 2026-10-12) and needs no API key, with one-step import from Claude Code if you already use it.
- You work in long sessions where rebuilding the context matters more than raw speed. With memory on, MiMoCode rebuilds it from the latest checkpoint and memory when the window fills. With memory off, it uses ordinary compaction.

## When Not To Pick It

- You expect a new session to know the project without any setup. Even with memory on, a new session is told where the memory files are and how to search them; the stored facts are not loaded until the agent looks them up.
- You need a battle-tested tool — this launched on 2026-06-10 and is still very early; expect rapid change.
- You want vendor-neutral portability as the headline — MiMoCode supports custom providers, but it is built around the MiMo stack first; [Pi](pi.md) or [OpenCode](opencode.md) is a more neutral base.
- You want to hand tasks to an agent that runs in the cloud. That is [Codex](codex.md) or [Devin](devin.md) territory.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Terminal workflow | Strong | TUI-native; `build` / `plan` agents switchable with Tab, plus a `/compose-next` skill for a full feature from spec to review |
| Cross-session memory | Medium | Project memory, checkpoints, notes and task progress in local files; opt-in on the main branch since 2026-12-26 |
| Context management | Strong | Automatic checkpoints and context rebuilds within token limits when memory is on; ordinary compaction when it is off |
| Multi-provider support | Medium | MiMo Auto + Xiaomi platform default; custom OpenAI-compatible providers supported |
| Background execution | Medium | [Subagents](https://github.com/XiaomiMiMo/MiMo-Code#subagent-system) can work in parallel and in the background; `mimo run` works without the TUI |

## Operating Cost

Complexity is Low. Install is a one-line script or `npm install -g @mimo-ai/cli`, and first launch walks you through configuration; MiMo Auto removes the API-key step entirely for now. The real cost is maturity: this project launched in June 2026, so the memory system, agent modes, and provider story are all still moving. The memory default is one example: check it after you update.

## Bottom Line

MiMoCode is Xiaomi's official CLI for the MiMo models, with project memory kept in plain files you can read. If you do long work on a single codebase and are comfortable on a young tool (launched June 2026), it is worth a look, but check that memory is turned on. If you need stability or vendor neutrality, [OpenCode](opencode.md) or [Pi](pi.md) is safer. Do not confuse it with [CodeWhale](codewhale.md), the third-party DeepSeek + MiMo TUI; for Moonshot's official Kimi CLI, see [Kimi Code](kimi-code.md).
