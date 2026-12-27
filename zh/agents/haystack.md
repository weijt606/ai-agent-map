# Haystack

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](haystack.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/haystack.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Haystack 是 deepset 的生产导向 Python 框架，用来搭 RAG pipeline、AI agent 和语义搜索——可显式控制检索、路由、记忆和生成。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | deepset |
| 路线 | 生产级 RAG 和 agent 框架 |
| 是否开源 | 是，Apache 2.0 |
| 最适合 | 搭生产 RAG pipeline、搜索和 agent，想要显式 pipeline 控制的团队 |
| 主要代价 | 生态比 LangChain 小；可视化构建器只在付费平台提供 |
| 官网 | https://haystack.deepset.ai |
| GitHub 仓库 | https://github.com/deepset-ai/haystack |

## 什么时候选它

- 你想要模块化、生产导向的 pipeline，支持分支、循环和条件路由。
- 你需要 RAG，支持可插拔 retriever、document store 和内置评估。
- 你想要带工具调用和记忆的 agent 工作流，结构清晰。
- 你需要通过 Hayhooks 把 pipeline 暴露成 HTTP 或 MCP 端点。

## 什么时候别选

- 你需要最广的第三方生态——LangChain 的社区集成更多。
- 你想在免费版里用可视化构建器。
- 你的项目很简单，Haystack 的 pipeline 抽象杀鸡用牛刀。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| RAG pipeline | 很强 | 核心优势，可插拔 retriever 和 store |
| Pipeline 架构 | 很强 | 模块化，支持分支、循环、条件路由 |
| Agent 工作流 | 强 | 工具调用、子 agent、hooks；长期记忆靠集成 |
| 人工审批 | 强 | [可确认、修改或拒绝工具调用](https://docs.haystack.deepset.ai/docs/human-in-the-loop)；网页应用需自建界面 |
| 评估 | 强 | 内置可观测性和评估 |
| 模型无关 | 很强 | OpenAI、Anthropic、Mistral、Cohere、HuggingFace、Azure、Bedrock、本地 |
| MCP / API 暴露 | 中 | 用 Hayhooks 暴露 HTTP 和 MCP 端点 |
| 生态规模 | 中 | 比 LangChain 小 |

## 使用代价

复杂度 Medium。文档完善、生产导向、有主张——这可以是优点。框架免费（Apache 2.0）。deepset 另提供 Enterprise Starter（支持、模板、部署指南）和 [Enterprise Platform](https://www.deepset.ai/products-and-services/haystack-enterprise-platform)（托管云或自托管，带可视化构建器）。

## 最后一句

如果你想为生产级 RAG 和 agent 搭建显式、可检查的 pipeline，选 Haystack。代价是更小的生态和社区。
