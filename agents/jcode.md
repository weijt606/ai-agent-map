# jcode

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/jcode.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](jcode.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: jcode is a fast Rust terminal coding agent for running many sessions at once with the model accounts you already have. Its automatic memory recall now depends on a remote service.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Jcode, a [Y Combinator company](https://www.ycombinator.com/companies/jcode) (`1jehuang/jcode`) |
| Route | Agent harness framework, terminal-first coding harness |
| Open source | Yes (MIT, Rust) |
| Surfaces | Terminal on macOS, Linux and Windows; desktop and iPhone apps in beta |
| Models | Sign in with Claude, OpenAI, Gemini or Copilot accounts, or use any OpenAI-compatible endpoint, including local models |
| Billing | Free client with your own model accounts; an optional Jcode subscription exists |
| Best for | Developers who run many parallel sessions on one machine |
| Main cost | It changes fast, and you have to supply isolation yourself |
| GitHub repo | https://github.com/1jehuang/jcode |

## When To Pick It

- You run many sessions side by side and care about memory use and start-up time. The project publishes its own benchmarks; this site has not repeated them.
- You want one tool for the model accounts you already pay for.
- You want several agents in one repository that are told when another agent edits a file they have read.

## When Not To Pick It

- You want memory recall that stays on your machine.
- You need built-in sandboxing. The docs say its tool limits are not a filesystem sandbox.
- You want a tool that changes slowly, or a product tuned by the model's own vendor, such as [Claude Code](claude-code.md) or [Codex](codex.md).

## How Memory Works Now

Older descriptions, including earlier versions of this page, describe a local graph searched by embeddings. That was [replaced in 2026](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md). Memories are still stored in local files, but choosing the relevant ones is done by a remote model called Jev, reached through a Jcode subscription, OpenRouter, TypeSafe or AI/ML API. Stored memories are sent there in batches. Without one of these connections, only listing and keyword search work.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Many sessions | Very strong | Sessions share one background process |
| Model choice | Very strong | Account sign-in for major vendors, plus compatible endpoints |
| Multi-agent work | Strong | Swarm mode in one repository |
| Memory | Medium | Automatic recall needs a remote service |
| Safety controls | Medium | Hooks can block tools; there is no approval prompt for hooks yet |

## Operating Cost

Complexity is Low to Medium. Installation is one command. Run it in a container or a separate user account if the code or task is not trusted.

## Bottom Line

Choose jcode for speed and many sessions. If you want a smaller loop to own and modify, look at [Pi](pi.md). For the wider field, see [agent harness frameworks](../comparisons/agent-harness-frameworks.md).

## Sources

- [README](https://github.com/1jehuang/jcode) · [Memory architecture](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md) · [Hooks](https://github.com/1jehuang/jcode/blob/master/docs/HOOKS.md) · [Docs](https://jcode.sh/docs)
