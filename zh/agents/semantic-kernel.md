# Semantic Kernel

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](semantic-kernel.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/semantic-kernel.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> **已有继任者。** 微软表示 Semantic Kernel [“现在就是 Microsoft Agent Framework”](https://github.com/microsoft/semantic-kernel)。微软承诺[在可预见的未来继续修复严重问题](https://devblogs.microsoft.com/agent-framework/semantic-kernel-and-microsoft-agent-framework/)，但大部分新功能会放进 [Microsoft Agent Framework](microsoft-agent-framework.md)。唯一明确的期限是 Agent Framework 1.0（2026 年 4 月发布）之后至少一年。核实日期：2026-12-28。

一句话：Semantic Kernel 是微软上一代的 AI 应用 SDK。已有项目可以继续用，新的 .NET 和 Python agent 请直接用它的继任者。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Microsoft |
| 路线 | 企业级 AI 编排 SDK |
| 是否开源 | 是，MIT |
| 最适合 | 已经在用 Semantic Kernel 的团队 |
| 主要代价 | 大部分新功能都给了继任者，要提前规划迁移 |
| 官网 | https://learn.microsoft.com/semantic-kernel |
| GitHub 仓库 | https://github.com/microsoft/semantic-kernel |

## 什么时候选它

- 你已经有一个用 Semantic Kernel 的应用在线上运行。
- 你的技术栈是 Java，并且能接受更新很慢。Microsoft Agent Framework 没有 Java 版，而这里的 [Java 版](https://github.com/microsoft/semantic-kernel-java)最近一次发版是 2026 年 4 月。
- 你在 Azure OpenAI 上构建，想要原生、维护良好的连接器。
- 你需要插件系统——模块化的函数组（prompt 型或 native code），可组合、可复用。
- 你需要内置 agent 框架，支持多 agent 模式、工具调用和对话管理。

## 什么时候别选

- 你要开始一个新的 .NET 或 Python 项目。请用 [Microsoft Agent Framework](microsoft-agent-framework.md)，官方有[迁移指南](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/)。
- 你的技术栈以 Python 为主，需要最广的社区生态。LangChain 在那边更大。
- 你需要非微软模型 provider 的深度原生支持。
- 你想要可视化 no-code 构建器。
- 你要的是成品 coding agent，不是编排 SDK。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| AI 编排 | 很强 | 核心能力——LLM 调用和 native code 无缝串联 |
| 插件系统 | 很强 | 模块化、可组合、可复用的函数组 |
| 规划 | 中 | 依靠模型的函数调用；旧的 Stepwise 和 Handlebars planner [已移除](https://learn.microsoft.com/en-us/semantic-kernel/concepts/planning) |
| Agent 框架 | 强 | 多 agent、工具调用、对话管理 |
| Memory / RAG | 中 | 向量存储连接器支持 Azure AI Search、Qdrant、Chroma |
| 语言支持 | 很强 | C#/.NET（最成熟）、Python、Java |
| Azure 对齐 | 很强 | 原生 Azure OpenAI 集成 |
| 非微软 provider | 中 | 支持但不如 LangChain 深 |

## 使用代价

复杂度 Medium。文档完善、企业级、强类型。SDK 免费（MIT）。如果你已经在微软生态里，集成很顺滑。如果不在，LangChain 更广的社区和第三方集成可能更实用。

## 最后一句

Semantic Kernel 还能用，也还在发版，但微软的重心已经不在这里。已经在用的可以继续。新的 Java 项目先看清它的更新节奏；新的 .NET 和 Python 项目请直接用 [Microsoft Agent Framework](microsoft-agent-framework.md)。
