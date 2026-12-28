# Mastra

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](mastra.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/mastra.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Mastra 是 TypeScript 框架，用来把 agent 放进网页产品，工作流、记忆、聊天渠道和本地测试界面都在一套里。

> **2026 年 6 月 16 日或 17 日装过 Mastra 吗？请检查那台电脑。** 攻击者利用一名维护者的账号，发布了 [116 个恶意包](https://github.com/mastra-ai/mastra/issues/18061)来窃取凭证。这些包已被下架或标为不安全。对[受影响的核心包 1.42.1](https://github.com/advisories/GHSA-pp62-grrw-hvfp)，GitHub 的建议是：把这台电脑当作已被入侵，并在另一台电脑上更换它存过的所有密钥。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Mastra（Kepler Software, Inc.） |
| 路线 | 自建系统：agent 开发框架 |
| 是否开源 | 大部分是：核心为 Apache-2.0；`ee/` 目录里的代码用于生产环境需要[商业许可](https://mastra.ai/docs/license) |
| 语言 | TypeScript；运行环境为 Node.js 22.13 以上、Bun、Deno 或 Cloudflare |
| 最适合 | 要给网页产品加上带记忆、多步骤 agent 的 TypeScript 团队 |
| 主要代价 | 功能多、变化快，需要持续跟进；默认上报使用数据 |
| 官网 | https://mastra.ai/ |
| GitHub 仓库 | https://github.com/mastra-ai/mastra |

## 什么时候选它

- 你的产品用 TypeScript，想把 agent 写在同一个代码库里，比如配合 Next.js。
- 你既要固定步骤，也要自由发挥的 agent。[工作流](https://mastra.ai/docs/workflows/overview)支持分支和并行，还能[暂停再恢复](https://mastra.ai/docs/workflows/suspend-and-resume)。
- 你看重记忆。它有消息历史、工作记忆和[观察式记忆](https://mastra.ai/docs/memory/observational-memory)，都存在你自己的数据库里。
- 用户要在 Slack、Teams、Discord、Telegram、WhatsApp、GitHub 或 Linear 里找到 agent。这些[渠道](https://mastra.ai/docs/channels)都支持。
- 你想在开发时看清 agent 做了什么。[Studio](https://mastra.ai/docs/studio/overview) 就在你自己电脑上运行。

## 什么时候别选

- 你的团队用 Python。可以看 [LangGraph](langgraph.md)、[Pydantic AI](pydantic-ai.md) 或 [CrewAI](crewai.md)。
- 你需要按角色管理权限，或者给 Studio 配单点登录，又不想签商业协议。这些功能用于生产环境[需要企业许可](https://mastra.ai/docs/license#what-requires-an-ee-license)。
- 你要把 Mastra 打包进交付给客户的软件。它发布的包里含有企业版代码，[先问清楚](https://mastra.ai/docs/license#distributing-mastra-in-your-product)。
- 漏掉一次定时任务会有损失。[定时功能](https://mastra.ai/docs/harness/schedules)可能跳过某一次，而且不会补跑。
- 你想要不用配置就能从崩溃中恢复的 agent。[持久 agent](https://mastra.ai/docs/harness/durable-agents) 仍在测试阶段，崩溃恢复默认关闭。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 工具调用 | 强 | 带类型的工具；MCP 既能调用，也能对外提供 |
| 编排 | 很强 | 工作流引擎，支持分支、并行、暂停和恢复 |
| 记忆 | 很强 | 有好几种，存进你选的数据库 |
| 多 agent | 中 | 主 agent [把任务分给子 agent](https://mastra.ai/docs/subagents)；旧的 agent network 已弃用 |
| 人工审批 | 强 | [按工具或按单次运行设置](https://mastra.ai/docs/agents/human-in-the-loop)，默认关闭；需要配置存储 |
| 代码执行 | 中 | [本地或远程沙箱](https://mastra.ai/docs/sandbox/overview)；本地沙箱默认不隔离 |
| 定时运行 | 中 | agent 和工作流都能定时；不保证每次都执行 |
| 触达渠道 | 很强 | 聊天和办公应用，外加 API 服务器 |
| 部署控制 | 强 | 自己的服务器、多家云平台，或 Mastra 的托管平台 |

## 使用代价

中等。一条命令就能建好第一个项目。上线前先处理好这几件事：

- **使用数据上报：** 默认打开，[服务器上也一样](https://mastra.ai/reference/cli/mastra#telemetry)。内容可能包括用了哪些模型、多少 token。Mastra 自己说明这些数据不是匿名的，因为能对应到具体项目。官方也说明，token 用量上报不含提示词和回复。设置 `MASTRA_TELEMETRY_DISABLED=1` 可以关闭。
- **存储：** 默认只放在内存里，[进程一结束就没了](https://mastra.ai/docs/storage)。审批和记忆都需要真正的数据库。
- **执行命令：** 本地沙箱直接在你的机器上运行，权限和你的应用一样。跑不信任的内容，请打开隔离或改用远程沙箱。
- **更新：** 锁定具体版本，升级前看清改了什么。这个项目发版很频繁，6 月的事件也说明了自动更新的风险。`@mastra/server` 和 `@mastra/deployer` 都请用 1.76.0 或更新版本：旧版有一个[不用登录就能利用的高危漏洞](https://github.com/mastra-ai/mastra/security/advisories/GHSA-8982-g8xm-3x5h)，可能让一个用户的数据暴露给另一个用户，或让服务器出错，直到重启才恢复。

## 最后一句

TypeScript 产品如果想在一套框架里同时有工作流和记忆，它是很有力的选择。按需关掉数据上报，接好数据库；要用权限管理或转售，先查许可证。如果你更想用一个文件夹来描述 agent，可以对比 [eve](eve.md)。完整对比见 [AI Agent 框架对比](../comparisons/agent-frameworks.md)。
