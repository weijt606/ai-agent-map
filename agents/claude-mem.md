# claude-mem

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/claude-mem.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](claude-mem.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: claude-mem is a memory layer you add to an existing agent. Lifecycle hooks record what the agent does, a model compresses that into observations and summaries, and an index of the most recent ones is shown at the start of the next session, with MCP search tools for digging further.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Alex Newman ([@thedotmack](https://github.com/thedotmack)) and contributors |
| Route | Runtime and tools — cross-session memory layer for other agents |
| Repository | [`thedotmack/claude-mem`](https://github.com/thedotmack/claude-mem) — Apache-2.0, TypeScript; 112.0k stars as of 2026-11-04 |
| Open source | Open core. The engine, Claude-Mem Server, CLI, SDKs, adapters, and MCP tools are Apache-2.0; hosted cloud, team/org sync, SSO, and other enterprise features are reserved as commercial |
| Paid tier | Two separate subscriptions. **Cloud Sync** (sync across devices, remote Work View, private MCP link) has a 30-day trial on the monthly plan that needs no card. The **hosted observer** (Pro, Heavy and Max) is paid from the first day |
| Works with | [Claude Code](claude-code.md) (plugin marketplace), [Codex](codex.md), [OpenCode](opencode.md) (1.3.4+, including 2.x), [OpenClaw](openclaw.md) gateways, [Pi](pi.md), [DeepSeek Harness](deepseek-harness.md), [Grok Bot](grok-bot.md), T3 Code, Antigravity CLI, Oh My Pi; the repo description also lists Gemini, [Hermes](hermes-agent.md), and Copilot |
| Best for | Developers who want project continuity across sessions without writing memory files by hand |
| Main cost | A local worker (Bun) with its database and search index on your machine; memory generation itself costs model calls, paid either on your plan, your own key, or the hosted observer |
| Current release | v18.0.1 (2026-12-28); install with `npx claude-mem install` |
| Website | https://cmem.ai · docs https://docs.claude-mem.ai |

## How It Works

In Claude Code, the plugin registers nine hook events (`Setup`, `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `Stop`, `SubagentStop`, `SessionEnd`). They send what the agent does to a local **worker service**, an HTTP API with a web viewer, managed by Bun. An **observer** model turns the raw tool use into typed observations and session summaries, stored in **SQLite**. The same database holds the keyword index (FTS5) and the index for search by meaning, whose vectors are computed on your machine. Earlier versions used a separate Chroma database. At the next `SessionStart`, an index of the most recent observations for that project is added automatically.

For deeper recall, the agent uses MCP tools in three steps the project calls progressive disclosure: `search` returns a compact index (about 50–100 tokens per result), `timeline` shows what happened around a hit, and `get_observations` fetches full details only for the chosen IDs. The README says an index row is about a tenth the size of a full record, and that this is not a measured end-to-end saving. Text inside `<private>` tags is left out of automatic capture; a note you save on purpose keeps the text as sent.

**Who runs the observer.** The installer opens a setup page in the browser, where you choose local memory or Cloud Sync. Local memory needs no claude-mem account and uses your Anthropic plan. Cloud Sync needs a sign-in and keeps your current provider. You can also use your own OpenRouter or Gemini key, or pay for the hosted observer. Passing `--provider`, setting `CLAUDE_MEM_ONLINE_OPTIN=false`, or running in CI skips the sign-in. The Grok Bot integration defaults to the hosted service. The Cloud Sync trial needs no card (checked on cmem.ai, 2026-12-28).

## When To Pick It

- You want an agent to start each session knowing what happened in the last one, without maintaining `CLAUDE.md` or memory files by hand.
- You switch between harnesses and want one memory store for all of them. The project ships adapters for Claude Code, Codex, OpenCode, Pi, DeepSeek Harness, OpenClaw, and others.
- You want recall that is cheap in tokens: an index first, full details only on request.
- You are fine running a local worker, and you have an Anthropic plan or a model key for the observer, or are willing to pay for the hosted one.

## When Not To Pick It

- You want memory you can read and edit as plain files. claude-mem stores it in SQLite behind a web viewer; for a file-based approach see [MiMoCode](mimocode.md) or the `CLAUDE.md` convention.
- You do not want session activity leaving your machine. The database stays local by default, but the observer sends what it summarises to the model provider you use, and Cloud Sync stores your data with CMEM. Usage analytics are on by default and can be turned off.
- You need team-shared memory today on an open licence. Team/org sync is reserved as commercial.
- You want code-structure context rather than history. That is what [CodeGraph](codegraph.md) and [Graft](graft.md) are for.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Cross-session memory | Very strong | Automatic capture through hooks, compressed observations, injection at session start |
| Retrieval | Strong | Keyword search and search by meaning, both in SQLite; three-step MCP recall |
| Cross-agent integration | Strong | Adapters and installers for a dozen harnesses, at different depths (Grok Bot, for instance, works by watching chat log files) |
| Privacy controls | Medium | `<private>` tags, credential redaction, local memory without an account; usage analytics are opt-out |
| Local-only operation | Medium | Storage and search are local and need no account; the observer still calls a model, and Grok Bot defaults to the hosted service |
| Standalone runtime | Not the goal | It remembers for an agent; it does not act |

## Operating Cost

Complexity is Medium. The installer sets up Bun, the hooks, and the worker, and a `doctor` command handles repair. The recurring cost is the observer: every session is summarised by a model, billed to your Anthropic plan, your OpenRouter or Gemini key, or CMEM Pro. Releases are frequent. The project went from v15.0.2 to v15.3.0 between 2026-10-23 and 2026-10-26, and v18.0.1 was out by 2026-12-28. It updates itself by default, checking once a day; `CLAUDE_MEM_AUTO_UPDATE=false` in its settings file turns that off.

One more thing to know before adopting it: the README ends with a section, "What About CMEM?", stating that CMEM is a crypto token "created by a 3rd party but officially embraced by the creator of Claude-Mem", with a contract address on Base. The cmem.ai product pages do not mention it. It does not change how the software works, but it is part of the project's public identity.

## Bottom Line

claude-mem is a bolt-on version of the passive-recall pattern: you keep your agent and add hooks that remember for it. If your pain is "every session starts cold", it addresses that directly and works across many harnesses. Before you sign in, decide where you want the observer to run, because the open-source engine and the hosted services are deliberately separate.

## Sources

- [claude-mem README](https://github.com/thedotmack/claude-mem#readme) · [Releases](https://github.com/thedotmack/claude-mem/releases) · [LICENSE (Apache-2.0)](https://github.com/thedotmack/claude-mem/blob/main/LICENSE) · [docs/license.md](https://github.com/thedotmack/claude-mem/blob/main/docs/license.md) · [docs/ip-boundary.md](https://github.com/thedotmack/claude-mem/blob/main/docs/ip-boundary.md) · [cmem.ai](https://cmem.ai/) · [Cloud Sync](https://cmem.ai/cloud-sync) · [Documentation](https://docs.claude-mem.ai/) · [Installation](https://docs.claude-mem.ai/installation)
