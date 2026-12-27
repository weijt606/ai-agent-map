# mini-swe-agent

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/mini-swe-agent.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](mini-swe-agent.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: mini-swe-agent is a deliberately small Python coding agent. It has superseded [SWE-agent](swe-agent.md), and the same team recommends it by default.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Princeton + Stanford NLP (same team as [SWE-agent](swe-agent.md)) |
| Route | Agent harness framework — minimal reference |
| Open source | Yes (MIT, Python) |
| Best for | Anyone who wants the smallest credible harness — readable in one sitting, hackable in an afternoon |
| Main cost | "No huge configs, no giant monorepo" is the design — if you need polish or breadth, this is not the right project |
| GitHub repo | https://github.com/SWE-agent/mini-swe-agent |

## When To Pick It

- You want to read the core agent loop in one sitting. The project describes the agent class as about 100 lines, plus small model and environment modules.
- You want a simple SWE-bench baseline: >74% on SWE-bench Verified is the project's own figure and depends on the model used.
- You want the upstream-recommended successor to SWE-agent — the SWE-agent README itself points here for "current development effort."
- You want to fork-and-modify rather than configure — the value is that you can rewrite the whole thing in an afternoon.

## When Not To Pick It

- You want a CLI with rich tools, plugins, and skills — [OpenHarness](openharness.md), [Pi](pi.md), or [OpenHands](openhands.md) are heavier but more complete.
- You want to compose with anthropics/skills or MCP out of the box — mini-swe-agent is intentionally minimal.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Readability | Very strong | The entire agent loop is one short file |
| SWE-bench Verified score | Strong | >74%, reported by the project; depends on the model |
| Fork-ability | Very strong | "Radically simple" is the design philosophy |
| Tool / skill ecosystem | Light by design | This is the point — you bring the rest |
| Maintenance | Strong | Versions 3.0 and 3.1 shipped in December 2026 |

## Operating Cost

Complexity is Low. The whole codebase is small enough to audit. The cost is what is *not* there — no plugin system, no MCP or skills, and no graphical app. If you want production extras, you will write them yourself or pick a different harness.

## Bottom Line

The SWE-agent team says mini-swe-agent has superseded [SWE-agent](swe-agent.md) and recommends it by default. The `mini` CLI asks before each command unless you turn that off, and it runs on your machine unless you choose a container environment. If you want MCP, skills and a tool ecosystem, look at [OpenHarness](openharness.md) or [Pi](pi.md) instead.
