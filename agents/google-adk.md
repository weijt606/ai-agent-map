# Google ADK

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/google-adk.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](google-adk.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Google ADK (Agent Development Kit) is Google's open-source framework for building agents and multi-step workflows in five languages, tuned for Gemini and Google Cloud.

> **Check approvals before you rely on them.** Google's documentation says [tool confirmation](https://adk.dev/tools-custom/confirmation/#known-limitations) does not support its database session store or its Google Cloud session store. Those are the options that keep a session after a restart. Checked 2026-12-28.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Google |
| Route | Build-your-own system: agent framework |
| Open source | Yes, Apache-2.0 |
| Languages | Python, TypeScript, Java, Go and Kotlin; features differ by language |
| Best for | Teams on Google Cloud, or teams that write their backend in Java, Go or Kotlin |
| Main cost | The ready-made long-term memory services run on Google Cloud; some features are missing or experimental outside Python |
| Official website | https://adk.dev/ |
| GitHub repo | https://github.com/google/adk-python |

## When To Pick It

- Your backend is in Java, Go or Kotlin. Most frameworks on this map support only Python, TypeScript or .NET.
- You want fixed steps and AI decisions in one process. [Graph workflows](https://adk.dev/graphs/) handle branches, loops, retries and human input.
- You need several agents under one coordinator, with [clear rules](https://adk.dev/workflows/collaboration/) for when each one returns.
- You plan to run on Google Cloud. Agent Runtime, Cloud Run and GKE each have a [deployment guide](https://adk.dev/deploy/).
- You want to test agents before release. [Evaluation](https://adk.dev/evaluate/) checks the final answer and the steps taken; it is documented for Python.

## When Not To Pick It

- You want long-term memory without Google Cloud. In Python, the [built-in local option](https://adk.dev/sessions/memory/) loses everything on restart, and the other two are Google Cloud services.
- You need crash recovery in TypeScript or Go. [Resume](https://adk.dev/runtime/resume/) is documented for Python, Java (experimental) and Kotlin.
- You want a visual builder. ADK's own [Visual Builder is deprecated](https://adk.dev/visual-builder/).
- You want a framework with no tie to a model maker. It accepts [other models](https://adk.dev/agents/models/), but Gemini comes first. See [LangGraph](langgraph.md) or [Pydantic AI](pydantic-ai.md).

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Very strong | Your own functions, MCP, OpenAPI and Google services |
| Orchestration | Very strong | Graphs, code-driven workflows, and ready sequence, loop and parallel agents |
| Multi-agent | Very strong | Coordinator with subagents; talks to outside agents over A2A |
| Memory | Medium | Sessions can go in your own database; lasting memory across sessions relies on Google Cloud |
| Code execution | Medium | [Google-hosted or container options](https://adk.dev/safety/#sandboxed-code-execution); the local executor in Python is named "unsafe" for a reason |
| Human approval | Medium | Per tool, off until you set it; see the storage limit above |
| Scheduling | Limited | [Ambient agents](https://adk.dev/runtime/ambient-agents/) react to events; you supply the timer |
| Delivery surfaces | Medium | Built-in API server and a [Slack runner](https://adk.dev/integrations/slack/) for Python |
| Deployment control | Strong | Google Cloud, or your own container anywhere |

## Operating Cost

Medium. The basics are quick, but the language you choose decides which features you get. Look at the "Supported in ADK" line at the top of each documentation page before you design around a feature.

- **Repeated actions:** after a resume, a tool can [run more than once](https://adk.dev/runtime/resume/#how-it-works). Protect purchases and messages against repeats.
- **Development screen:** ADK Web is [for development only](https://adk.dev/runtime/web-interface/).
- **Updates:** a critical flaw let anyone run code on a server without logging in. It was [fixed in Python 1.28.1](https://github.com/advisories/GHSA-rg7c-g689-fr3x). The TypeScript and Go editions have had their own security fixes, so keep each one current.
- **Version 2:** [released for Python in May 2026](https://adk.dev/2.0/adk-python/) with breaking changes. Version 1 still received updates in December 2026.

The command-line tool asks before it sends usage data; collection is [off by default](https://adk.dev/runtime/command-line/#usage-telemetry).

## Bottom Line

The strongest reasons to choose ADK are Google Cloud and language choice. If neither applies to you, compare it with LangGraph first. For the full comparison, see [AI agent frameworks compared](../comparisons/agent-frameworks.md).
