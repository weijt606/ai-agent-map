# Claude Code

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/claude-code.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](claude-code.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Claude Code is Anthropic's coding agent. It works mainly in your terminal and IDE, with desktop and web versions too, reading and editing your code and running commands. It suits people who want to work on code back and forth with an agent. It is not open source, and you manage permissions and the environment yourself.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Anthropic |
| Route | Local and IDE-first direct coding agent |
| Open source | No |
| Best for | High-frequency local coding collaboration |
| Main cost | You still own permissions, environment, and pacing |
| Official website | https://code.claude.com/docs/en/overview |

## When To Pick It

- You want the agent inside your local repo, not behind a distant task queue.
- You want instructions, MCP, and subagents to work in one flow.
- You want stronger agent capability without moving your work into a totally different platform.

## When Not To Pick It

- You only want detached background execution and later review.
- You need a fully open-source self-hosted stack.
- You do not want to manage permissions, tools, or local environment behavior.
- You expect to be asked before each action without changing a setting. From v2.1.283, terminal and VS Code sessions [start in auto mode](https://code.claude.com/docs/en/permission-modes), where a classifier model reviews actions instead of you; Manual mode asks first.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Strong | Reading code, editing files, and running commands are central |
| Code execution | Strong | The terminal loop is core to the product |
| MCP | Strong | A major reason it fits deeper local workflows |
| Subagents | Strong | Useful for specialization and context isolation |
| Scheduling | Medium | Available, but not the primary mental model |

## 2026 Model And Product Updates

The model layer under Claude Code moved a lot in mid-2026; the product's selection logic now includes a credit-budget question:

- **May 28 2026 — Opus 4.8**: fixed the comment-verbosity and tool-calling issues seen with Opus 4.7, and shipped **Dynamic workflows** (research preview) — Claude plans the work, then runs hundreds of parallel subagents in a single Claude Code session.
- **June 9 2026 — [Claude Fable 5](claude-fable-5.md)**: Anthropic's first Mythos-class model (a tier above Opus) became the default model in Claude Code for Pro and Max subscribers.
- **June 12 → July 1 2026**: Fable 5 was pulled globally under short-lived US export controls, then returned behind stricter safety classifiers — a blocked request falls back to Opus 4.8 automatically.
- **From July 7 2026**: Fable 5 is no longer bundled in subscriptions; it runs on metered usage credits, so the effective model ceiling in Claude Code now depends on your credit budget.
- **July 24 2026 — [Claude Opus 5](claude-opus-5.md)**: replaced Opus 4.8 as the dependable default under the metered ceiling — 1M context as both default and maximum, and the default model on Claude Max. A request blocked by the safety classifier still falls back to Opus 4.8.
- **August 6 2026 — self-hosted environments (public beta)**: sessions can run on your own infrastructure, inside your network and next to internal services and toolchains, instead of Anthropic-hosted compute. Team and Enterprise plans only, **off by default**, and unavailable to organizations on zero-data-retention. This narrows — but does not close — the gap flagged under "When Not To Pick It": execution can now be yours, the model and the client still are not.
- **September 1 2026 — [Fable 5.1](claude-fable-5.md)**: roughly 60% fewer cybersecurity false positives.
- **September 22 2026 — Opus 5.5**: Claude Code `v2.1.280` made Opus 5.5 the default Opus model, with a 1M context. Anthropic says it works at Fable 5.1's level on most tasks. See [benchmarks & billing](../comparisons/benchmarks-and-billing.md).
- **September 28 2026 — Sonnet 5.5**: `2.1.284` made Sonnet 5.5 the default Sonnet model (1M context); its Terminal-Bench 4.0 score (70.6%) is above Opus 5.5's 66.4%.
- **October 7 2026 — Haiku 5.5**: `v2.1.293` added Haiku 5.5 without changing the Opus or Sonnet defaults.
- **November 9 2026 — [Fable 5.2](claude-fable-5.md)**: `2.1.321` made Fable 5.2 the default Fable model (1M context) and moved saved Fable 5.1 picks to the `fable` alias, at once on Pro and Max and on Team and Enterprise once the organization allows it; `/model claude-fable-5-1` switches back. The Opus and Sonnet defaults did not change.
- **December 21 2026 — Opus 5.6 and Sonnet 5.6**: `v2.1.354` made them the default Opus and Sonnet "on most plans and providers" (1M context) and moved 5.5 picks saved to your account; model ids in settings stay. Both start at medium effort. On Enterprise plans the default stays Opus 5.5 for now, and an admin has to turn 5.6 on before anyone can select it. Opus 5.6 requires data retention unless your organization is confirmed for zero data retention; `ANTHROPIC_DEFAULT_OPUS_MODEL` or `/model claude-opus-5-5` keeps you on Opus 5.5.

## Operating Cost

Complexity is Medium. Starting is straightforward, but good long-term use depends on clean project instructions, permission design, and disciplined tool setup. Since July 2026, budgeting [Fable](claude-fable-5.md) credits (5.2 since Nov 9) versus staying on the default Opus (5.6 on most plans since Dec 21) is part of the operating decision.

## Bottom Line

Claude Code behaves more like a durable development augmentation layer than a one-shot task inbox — and since mid-2026, one whose capability ceiling is a per-task model choice ([Fable 5.2](claude-fable-5.md) on credits, Opus 5.6 as the default Opus and Sonnet 5.6 as the default Sonnet on most plans) rather than a fixed property.