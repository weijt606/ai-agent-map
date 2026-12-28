# GenericAgent

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/generic-agent.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](generic-agent.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: GenericAgent is a self-evolving autonomous agent — start from a seed of about 3,000 lines and let it grow a personal skill tree on every task it solves.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | lsdefine (Fudan-affiliated team) |
| Route | Self-evolving autonomous agent |
| Open source | Yes (MIT, Python) |
| Best for | Researchers and operators who want an agent that crystallizes new skills on its own instead of relying on pre-bundled tools |
| Main cost | The "evolve as you go" model means no single static configuration — the agent's effective behavior shifts with usage |
| Official website | https://gaagent.ai |
| GitHub repo | https://github.com/lsdefine/GenericAgent |

## When To Pick It

- You want an autonomous agent that learns new skills from completed tasks instead of being preloaded with a fixed toolset.
- You like minimal seed code (about 3,000 lines) you can actually read end-to-end.
- You're interested in token efficiency. In the team's own [technical report](https://arxiv.org/abs/2604.17091) (April 2026), it used about 3 to 4 times fewer tokens than OpenClaw on web tasks.

## When Not To Pick It

- You want a stable, fixed tool surface; the skill tree growing under your agent is the point, not a side-effect.
- You need a hosted service that the vendor runs for you. It does have [desktop, terminal and web interfaces](https://github.com/lsdefine/GenericAgent/blob/main/README.md), but you install and run them yourself.
- You need strong audit / review of every action; the design favors autonomy over per-step approval.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| System-level control | Strong | Nine atomic tools cover browser, terminal, filesystem, devices |
| Self-evolution | Strong (defining trait) | Each solved task crystallizes into a reusable skill in the tree |
| Token efficiency | Strong (claimed) | The project's own tests show about 3 to 4 times fewer tokens than OpenClaw on web tasks (April 2026) |
| Out-of-the-box features | Light by design | A starter set of skills and no managed runs; desktop, terminal and web interfaces and [sub-agent modes](https://github.com/lsdefine/GenericAgent/blob/main/README.md) were added in 2026 |
| Stability | Evolving | January 2026 project, week-2 on this map's watchlist before being added |

## Operating Cost

Complexity is Medium. The seed itself is small enough to read and modify, but operating cost is unusual: because the agent grows its own skills, your second month of use will look different from your first. That's the value proposition, not a bug — but it does mean less predictable behavior than fixed-toolset agents.

## Bottom Line

GenericAgent occupies a niche the rest of this map doesn't really cover: autonomous agents that self-evolve from a small seed, rather than autonomous agents that come preloaded. If you're researching that pattern or want a small codebase you can fully own, GenericAgent is a strong candidate. For mainstream production use, AutoGPT or Agent Zero are still safer picks.
