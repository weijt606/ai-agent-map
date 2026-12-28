# Google ADK

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](google-adk.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/google-adk.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Google ADK（Agent Development Kit）是谷歌的开源框架，用五种语言搭 agent 和多步骤流程，对 Gemini 和 Google Cloud 支持最好。

> **要靠审批把关，先查清楚限制。** 谷歌文档写明，[工具确认功能](https://adk.dev/tools-custom/confirmation/#known-limitations)不支持两种主要的会话保存方式：数据库存储和 Google Cloud 存储。上线前，请用你打算采用的存储实际测一遍审批，包括重启之后。核实日期：2026-12-28。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | 谷歌 |
| 路线 | 自建系统：agent 开发框架 |
| 是否开源 | 是，Apache-2.0 |
| 语言 | Python、TypeScript、Java、Go、Kotlin；各语言的功能不一样 |
| 最适合 | 用 Google Cloud 的团队，或者后端用 Java、Go、Kotlin 的团队 |
| 主要代价 | 托管的长期记忆服务都在 Google Cloud 上；Python 以外的语言缺一些功能，或仍是实验性质 |
| 官网 | https://adk.dev/ |
| GitHub 仓库 | https://github.com/google/adk-python |

## 什么时候选它

- 你的后端是 Java、Go 或 Kotlin。本地图收录的框架大多只支持 Python、TypeScript 或 .NET。
- 你想把固定步骤和 AI 判断放进同一个流程。[图形工作流](https://adk.dev/graphs/)支持分支、循环、重试和人工输入。
- 你需要一个协调者带几个 agent，并且[明确规定](https://adk.dev/workflows/collaboration/)每个 agent 什么时候交回控制权。
- 你打算部署在 Google Cloud。Agent Runtime、Cloud Run 和 GKE 都有[部署指南](https://adk.dev/deploy/)。
- 你想在上线前测试 agent。[评估功能](https://adk.dev/evaluate/)既看最终答案，也看中间步骤；文档标明支持 Python。

## 什么时候别选

- 你想要托管的长期记忆，又不想用 Google Cloud。[两种托管服务](https://adk.dev/sessions/memory/)都在 Google Cloud 上。Python 和 Go 较新的第 2 版另有一个简单的本地 SQLite 存储；Python 版还有[接自己数据库的扩展](https://adk.dev/integrations/database-memory/)。
- 你用 TypeScript 或 Go，并且需要有文档支持的崩溃恢复。[恢复功能](https://adk.dev/runtime/resume/)的文档只列了 Python、Java（实验性质）和 Kotlin。
- 你想要可视化搭建工具。ADK 自己的 [Visual Builder 已弃用](https://adk.dev/visual-builder/)。
- 你不想和某家模型厂商绑在一起。它能接[其他模型](https://adk.dev/agents/models/)，但优先照顾 Gemini。可以看 [LangGraph](langgraph.md) 或 [Pydantic AI](pydantic-ai.md)。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 工具调用 | 很强 | 自己写的函数、MCP、OpenAPI 和谷歌服务 |
| 编排 | 很强 | 图形流程、代码控制的流程，以及现成的顺序、循环、并行 agent |
| 多 agent | 很强 | 协调者带子 agent；可通过 A2A 协议和外部 agent 通信 |
| 记忆 | 中 | 会话可以存进自己的数据库；跨会话记忆可用简单的本地存储、扩展或 Google Cloud 服务 |
| 代码执行 | 中 | 有[谷歌托管方案](https://adk.dev/safety/#sandboxed-code-execution)、[GKE 沙箱](https://adk.dev/integrations/gke-code-executor/)和容器；Python 的本地执行器名字里就带 unsafe（不安全） |
| 人工审批 | 中 | 按工具设置，默认关闭；存储限制见上文 |
| 定时运行 | 有限 | [后台 agent](https://adk.dev/runtime/ambient-agents/) 能响应事件；定时器要自己准备 |
| 触达渠道 | 中 | 自带 API 服务器，Python 版有 [Slack 接入](https://adk.dev/integrations/slack/)和实验性质的 Teams 接入 |
| 部署控制 | 强 | Google Cloud，或者放进自己的容器、部署到任何地方 |

## 使用代价

中等。基础功能上手快，但选哪种语言决定了你能用哪些功能。设计前先看文档每页顶部的“Supported in ADK”那一行。

- **重复执行：** 恢复运行后，同一个工具[可能执行不止一次](https://adk.dev/runtime/resume/#how-it-works)。付款、发消息这类操作要自己防重复。
- **开发界面：** ADK Web [只能用于开发](https://adk.dev/runtime/web-interface/)。
- **及时更新：** Python 1.7.0 到 1.28.0 有一个严重漏洞，任何人不用登录就能在服务器上运行代码，[1.28.1 已修复](https://github.com/advisories/GHSA-rg7c-g689-fr3x)。TypeScript 版有过一个[严重漏洞](https://github.com/google/adk-js/security/advisories/GHSA-8hc4-6xx6-3rh3)：如果应用把文件存在磁盘上，又对外开放了 API 服务器，任何人不用登录就能读写文件；0.6.0 已修复。Go 版如果把文件存在 Google Cloud Storage，[不同用户的文件可能混淆](https://github.com/google/adk-go/security/advisories/GHSA-v8g9-9ph5-xcxr)。2026 年 12 月的 1.12.0 和 2.11.0 对新文件已修复；部分旧文件还要按公告说明迁移。
- **第 2 版：** [Python 版于 2026 年 5 月正式发布](https://adk.dev/2.0/adk-python/)，有不兼容的改动。第 1 版在 2026 年 12 月仍有更新。其他四种语言现在也都有了第 2 版。

命令行工具在你同意之前[不会上报使用数据](https://adk.dev/runtime/command-line/#usage-telemetry)。Python 版第一次运行时会询问，直接按回车就等于同意；不想上报请输入 `n`。

## 最后一句

选 ADK 最有力的理由是 Google Cloud 和语言选择。如果这两条都和你无关，先拿它和 LangGraph 比一比。完整对比见 [AI Agent 框架对比](../comparisons/agent-frameworks.md)。
