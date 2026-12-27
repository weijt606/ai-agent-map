# SWE-agent

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/swe-agent.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](swe-agent.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: SWE-agent is the 2024 research agent from the SWE-bench team. It is now superseded by [mini-swe-agent](mini-swe-agent.md), which the team recommends instead.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Princeton + Stanford NLP (John Yang, Carlos Jimenez, Kilian Lieret et al.) |
| Route | Agent harness framework — research reference |
| Open source | Yes (MIT, Python) |
| Best for | Researchers and engineers who want a hackable, single-YAML-config harness whose output ships to SWE-bench |
| Main cost | Superseded: the last release is v1.1.0 (May 2025), with only small fixes since |
| GitHub repo | https://github.com/SWE-agent/SWE-agent |

## When To Pick It

- You need to reproduce or extend published SWE-agent results.
- You want a hackable single-YAML configuration where the entire prompting strategy, tool set, and command surface are in one file.
- You need EnIGMA, its mode for security (CTF) tasks. It works only on the old v0.7, not on 1.x.

## When Not To Pick It

- You want the leanest possible harness — [mini-swe-agent](mini-swe-agent.md) is now the successor line from the same team, and the upstream README explicitly says most current development effort is on mini-swe-agent.
- You want a finished product with a polished UI. SWE-agent is a research tool, not a developer product.
- You need broad provider coverage and rich tool ecosystem out of the box — [OpenHarness](openharness.md) and [Pi](pi.md) provide more for everyday use.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Research reproducibility | Strong | The reference for published SWE-agent results |
| Configuration surface | Very strong | Single YAML controls prompting strategy, tools, and agent behavior |
| Multi-purpose use | Medium | GitHub issues and coding competitions; CTF only on v0.7 |
| Provider flexibility | Strong | Works with any LM provider |
| Upstream maintenance | Weak | Superseded; the team recommends mini-swe-agent |

## Operating Cost

Complexity is Medium. The single-YAML design makes experiments cheap to vary, but the codebase is heavier than mini-swe-agent and the documentation is research-grade. You are not paying for polish — you are paying for the reference implementation.

## Bottom Line

Pick it only to reproduce older results, or to experiment with custom tools and history processors. For anything new, follow the team's own advice and use [mini-swe-agent](mini-swe-agent.md).
