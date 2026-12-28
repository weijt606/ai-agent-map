# Semantic Kernel

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/semantic-kernel.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](semantic-kernel.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> **Has a successor.** Microsoft says Semantic Kernel ["is now Microsoft Agent Framework"](https://github.com/microsoft/semantic-kernel). It has promised [critical fixes "for the foreseeable future"](https://devblogs.microsoft.com/agent-framework/semantic-kernel-and-microsoft-agent-framework/), with most new features going to [Microsoft Agent Framework](microsoft-agent-framework.md). The only fixed minimum is one year after Agent Framework 1.0, which was released in April 2026. Checked 2026-12-28.

One-line take: Semantic Kernel is Microsoft's earlier SDK for AI applications. Keep it for existing projects; start new .NET and Python agents on its successor.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Microsoft |
| Route | Enterprise AI orchestration SDK |
| Open source | Yes, MIT |
| Best for | Teams that already run Semantic Kernel |
| Main cost | Most new features go to its successor, so plan a migration |
| Official website | https://learn.microsoft.com/semantic-kernel |
| GitHub repo | https://github.com/microsoft/semantic-kernel |

## When To Pick It

- You already have a Semantic Kernel application in production.
- Your stack is Java and you accept a slow pace. Microsoft Agent Framework has no Java version, but the [Java edition](https://github.com/microsoft/semantic-kernel-java) here was last released in April 2026.
- You are building on Azure OpenAI and want native, well-maintained connectors.
- You need a plugin system — modular function groups (prompt-based or native code) that compose and reuse.
- You need built-in agent framework with multi-agent patterns, tool use, and conversation management.

## When Not To Pick It

- You are starting a new .NET or Python project. Use [Microsoft Agent Framework](microsoft-agent-framework.md); there is a [migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/).
- Your stack is Python-first and you need the broadest community ecosystem. LangChain is larger there.
- You need deep support for niche or non-Microsoft model providers out of the box.
- You want a visual no-code builder.
- You want a finished coding agent, not an orchestration SDK.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| AI orchestration | Very strong | Core strength — chains LLM calls with native code |
| Plugin system | Very strong | Modular, composable, reusable function groups |
| Planning | Medium | Through the model's function calling; the old Stepwise and Handlebars planners were [removed](https://learn.microsoft.com/en-us/semantic-kernel/concepts/planning) |
| Agent framework | Strong | Multi-agent, tool use, conversation management |
| Memory / RAG | Medium | Vector store connectors for Azure AI Search, Qdrant, Chroma |
| Language support | Very strong | C#/.NET (most mature), Python, Java |
| Azure alignment | Very strong | Native Azure OpenAI integration |
| Non-Microsoft providers | Medium | Supported but less deep than LangChain |

## Operating Cost

Complexity is Medium. Well-documented, enterprise-grade, and strongly typed. The SDK is free (MIT). If you are already in the Microsoft ecosystem, integration is smooth. If you are not, you may find LangChain's broader community and third-party integrations more practical.

## Bottom Line

Semantic Kernel still works and still gets releases, but it is no longer where Microsoft builds. Keep it running if you have it. For new Java work, check its release pace first. Start new .NET and Python work on [Microsoft Agent Framework](microsoft-agent-framework.md).
