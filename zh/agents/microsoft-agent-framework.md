# Microsoft Agent Framework

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](microsoft-agent-framework.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/microsoft-agent-framework.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> *2026-11-18：* 本图 11 月 18 日抓取时，`github.com/microsoft/agent-framework` 的 API 和网页都返回 404，不是重定向，本图也没找到任何公告。PyPI 上的 `agent-framework` 包（`1.26.0`，11 月 12 日）仍链接到它，[learn.microsoft.com/agent-framework](https://learn.microsoft.com/zh-cn/agent-framework/) 的文档仍能打开，[`agent-framework-go`](https://github.com/microsoft/agent-framework-go) 仍是公开的。下面的仓库链接保持原样；在仓库恢复或确认新地址之前，本图暂停跟踪它的 star。*2026-11-25：* 本图 11 月 25 日抓取时仍返回 404。*2026-12-03：* 本图 12 月 3 日抓取时仓库重新能打开，创建日期不变（2025-04-28），也有新的提交，但 star 从 137 重新算起（11 月 11 日抓取时是 14,627）；本图没找到公告。从本次抓取起恢复 star 跟踪。

一句话：Microsoft Agent Framework 是 AutoGen 和 [Semantic Kernel](semantic-kernel.md) 的共同继任者。微软已把 **AutoGen 归档**，并把用户指到这里，所以本地图不单独收录它。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | 微软 |
| 路线 | 自建系统 |
| 仓库 | [`microsoft/agent-framework`](https://github.com/microsoft/agent-framework)——MIT，Python 与 .NET（Go SDK 在 [`agent-framework-go`](https://github.com/microsoft/agent-framework-go)） |
| 是否开源 | 是（MIT） |
| 最适合 | 要把多 agent 系统从原型带进生产的团队，尤其是 .NET 技术栈 |
| 主要代价 | 企业形态的框架；比"一口气读完的循环"重得多 |
| 前身 | **AutoGen**——[已归档](https://github.com/microsoft/autogen)，不再有安全修复；**[Semantic Kernel](semantic-kernel.md)**——仍在发版 |
| 博客 | https://devblogs.microsoft.com/agent-framework/ |

## 为什么要收录

两个理由。

第一，本地图的[自建路线](../comparisons/agent-harness-frameworks.md)收了 LangChain、LangGraph、CrewAI、Semantic Kernel、DSPy、Pydantic AI 和 eve，却没有一条来自"上一代框架（AutoGen）在这个品类里被引用最多之一"的那家厂商。

第二，也更有用：**AutoGen 恰恰是读者会去找的那个条目，而今天推荐它是错的。** 它的 README 写明项目已归档、微软不再积极维护，并链接到这里。本地图的贡献规则要求把"当前产品"与"已被取代的产品"分开写而不是混为一谈，所以 profile 给继任者，血统记在里面。

## 什么时候选它

- 你在**把 agent 带进生产**而不是做原型：项目自己的说法就是持久性、可重启、可观测、治理与 human-in-the-loop。
- 你需要**超出聊天循环的编排**——顺序、并发、交接（handoff）、群体协作这些基于图的模式。
- 你是 **.NET 团队**。这是本地图自建路线里最强的一等 .NET 选项，Python 与 Go 并列支持。
- 你要厂商灵活性，让架构熬得过一次换模型——Microsoft Foundry、Azure OpenAI、OpenAI、GitHub Copilot SDK 都是受支持路径。
- 你正在从 AutoGen 迁出，需要一个有稳定 API 与长期支持承诺的落点。

## 什么时候不选它

- 你想要小东西。这是企业级框架；想要一条能从头读到尾的循环，去看 [mini-swe-agent](mini-swe-agent.md) 或 [Pi](pi.md)。
- 你要的是成品 agent 而不是框架——看直接执行路线。
- 你的栈只有 Python 且已经压在 LangGraph 或 CrewAI 上；迁移成本是真的，而 MAF 的差异点（多语言、.NET 一等公民）可能对你不成立。
- 你要生态层面的厂商中立：许可是 MIT、支持多厂商，但周边平台故事是微软的。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 多语言覆盖 | **很强** | Python、.NET 与 Go——这条路线上无人能及 |
| 编排模式 | 很强 | 顺序、并发、交接、群体协作，皆为图模式 |
| 生产关切 | 很强 | 持久性、可重启、可观测、治理、human-in-the-loop |
| 厂商灵活性 | 强 | Microsoft Foundry、Azure OpenAI、OpenAI、GitHub Copilot SDK |
| 互操作 | 强 | 用 A2A 与 MCP 做跨运行时 |
| 体量 | 中 | 企业形态；不是一个轻依赖 |

## 关于 AutoGen 的说明

AutoGen（`microsoft/autogen`）仍被广泛引用，也有大量既有代码在用。微软后来把仓库归档了：README 写明不再有错误修复、安全修复、新功能和支持*（2026-12-28 核实；此前是维护模式）*。如果你还在用 AutoGen，请规划迁移。本地图把它记在这里而不是单开一条，因为一个 profile 意味着一次当前推荐，而这个推荐并不成立。如果你在评估 agent 框架、而调研里冒出了 AutoGen，那份调研已经过期了——从这里开始。

## 结论

来读这一页的理由，往往是它上面那段关于 AutoGen 的说明。作为框架，MAF 是自建路线里"生产 + .NET"的那个答案；作为地图条目，它是对一条生态仍在靠惯性给出的推荐的纠正。
