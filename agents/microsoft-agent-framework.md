# Microsoft Agent Framework

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/microsoft-agent-framework.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](microsoft-agent-framework.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> *2026-11-18:* `github.com/microsoft/agent-framework` returned 404 at this map's Nov 18 fetch, on both the API and the web page; it is not a redirect, and this map found no announcement. The `agent-framework` package on PyPI (`1.26.0`, Nov 12) still links to it, the docs at [learn.microsoft.com/agent-framework](https://learn.microsoft.com/en-us/agent-framework/) still load, and [`agent-framework-go`](https://github.com/microsoft/agent-framework-go) is still public. The repository links below are left as they were; this map has paused star tracking for it until the repo returns or a new home is confirmed. *2026-11-25:* still 404 at this map's Nov 25 fetch. *2026-12-03:* the repository loads again at this map's Dec 3 fetch, with the same creation date (2025-04-28) and new commits, but its star count restarted at 137 (14,627 at the Nov 11 fetch); this map found no announcement. Star tracking resumes from this fetch.

One-line take: Microsoft Agent Framework is the successor to both AutoGen and [Semantic Kernel](semantic-kernel.md). Microsoft has **archived AutoGen** and points its users here, which is why this map does not profile it.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Microsoft |
| Route | Build-your-own system |
| Repository | [`microsoft/agent-framework`](https://github.com/microsoft/agent-framework) — MIT, Python and .NET (Go SDK in [`agent-framework-go`](https://github.com/microsoft/agent-framework-go)) |
| Open source | Yes (MIT) |
| Best for | Teams taking multi-agent systems from prototype into production, especially on .NET |
| Main cost | Enterprise-shaped framework; heavier than a loop you can read in one sitting |
| Predecessor | **AutoGen** — [archived](https://github.com/microsoft/autogen), no security fixes; **[Semantic Kernel](semantic-kernel.md)** — still released |
| Blog | https://devblogs.microsoft.com/agent-framework/ |

## Why This Entry Exists

Two reasons.

First, the map's [build-your-own route](../comparisons/agent-harness-frameworks.md) covered LangChain, LangGraph, CrewAI, Semantic Kernel, DSPy, Pydantic AI, and eve — and had nothing from the vendor whose previous framework (AutoGen) was one of the most cited in the category.

Second, and more useful: **AutoGen is the entry a reader would go looking for, and recommending it today would be wrong.** Its README says the project is archived and "no longer actively maintained by Microsoft", and links here. This map's contribution rules require separating a current product from a superseded one rather than collapsing them, so the profile goes to the successor and records the lineage.

## When To Pick It

- You are **taking agents to production**, not prototyping: the project's own framing is durability, restartability, observability, governance, and human-in-the-loop control.
- You need **orchestration beyond a chat loop** — graph-based patterns for sequential, concurrent, handoff, and group-collaboration workflows.
- You are a **.NET shop**. This is the strongest first-class .NET option in this map's build-your-own route; Python and Go are supported alongside it.
- You want provider flexibility so the architecture survives a model change — Microsoft Foundry, Azure OpenAI, OpenAI, and the GitHub Copilot SDK are supported paths.
- You are migrating off AutoGen and want a supported destination with stable APIs and a long-term support commitment.

## When Not To Pick It

- You want something small. This is an enterprise-grade framework; if you want a loop you can read end to end, look at [mini-swe-agent](mini-swe-agent.md) or [Pi](pi.md).
- You want a finished agent product rather than a framework — see the direct-execution route.
- Your stack is Python-only and already committed to LangGraph or CrewAI; the migration cost is real and MAF's differentiator (multi-language, .NET-first-class) may not apply to you.
- You want vendor neutrality in the ecosystem: MIT and multi-provider, but the surrounding platform story is Microsoft's.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Multi-language reach | **Very strong** | Python, .NET, and Go — unmatched in this route |
| Orchestration patterns | Very strong | Sequential, concurrent, handoff, group collaboration as graph patterns |
| Production concerns | Very strong | Durability, restartability, observability, governance, human-in-the-loop |
| Provider flexibility | Strong | Microsoft Foundry, Azure OpenAI, OpenAI, GitHub Copilot SDK |
| Interoperability | Strong | A2A and MCP for cross-runtime work |
| Weight | Medium | Enterprise-shaped; not a small dependency |

## Note On AutoGen

AutoGen (`microsoft/autogen`) remains widely cited, and a lot of existing code uses it. Microsoft has since archived the repository: its README says there are no bug fixes, security fixes, new features or support *(checked 2026-12-28; earlier it was in maintenance mode)*. If you still run AutoGen, plan a move. This map records it here rather than as its own entry, because a profile implies a current recommendation and this one would not be true. If you are evaluating agent frameworks and AutoGen came up in your research, that research is out of date — start here instead.

## Bottom Line

The reason to read this page is often the AutoGen note above it. As a framework, MAF is the production-and-.NET answer in the build-your-own route; as a map entry, it is a correction to a recommendation the ecosystem is still making by inertia.
