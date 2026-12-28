# claude-mem

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](claude-mem.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/claude-mem.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：claude-mem 是一个加装到现有 agent 上的记忆层。生命周期 hooks 记录 agent 做了什么，由模型压缩成观察记录和摘要，下次会话开始时显示最近记录的索引；想往深里查，还有 MCP 搜索工具。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Alex Newman（[@thedotmack](https://github.com/thedotmack)）和贡献者 |
| 路线 | Runtime & tools——给其他 agent 用的跨会话记忆层 |
| 仓库 | [`thedotmack/claude-mem`](https://github.com/thedotmack/claude-mem)——Apache-2.0，TypeScript；截至 2026-11-04 有 11.20 万 star |
| 开源 | open core。引擎、Claude-Mem Server、CLI、SDK、适配器和 MCP 工具是 Apache-2.0；托管云、团队/组织同步、SSO 等企业功能保留为商业部分 |
| 付费档 | 两项订阅分开买。**Cloud Sync**（多设备同步、远程 Work View、私有 MCP 链接）按月订有 30 天试用，不用绑卡。**托管 observer**（Pro、Heavy、Max 三档）没有试用，从第一天起付费 |
| 适配哪些 agent | [Claude Code](claude-code.md)（插件 marketplace）、[Codex](codex.md)、[OpenCode](opencode.md)（1.3.4+，含 2.x）、[OpenClaw](openclaw.md) gateway、[Pi](pi.md)、[DeepSeek Harness](deepseek-harness.md)、[Grok Bot](grok-bot.md)、T3 Code、Antigravity CLI、Oh My Pi；仓库简介里还列了 Gemini、[Hermes](hermes-agent.md) 和 Copilot |
| 适合谁 | 想让项目上下文跨会话延续、又不想手写记忆文件的开发者 |
| 主要代价 | 本地要常驻一个 worker（Bun），数据库和搜索索引也放在本机；生成记忆本身要调模型，费用记在你的套餐、你自己的 key 或托管 observer 上 |
| 当前版本 | v18.0.1（2026-12-28）；安装命令 `npx claude-mem install` |
| 官网 | https://cmem.ai · 文档 https://docs.claude-mem.ai |

## 它怎么运作

在 Claude Code 里，插件注册了九个 hook 事件（`Setup`、`SessionStart`、`UserPromptSubmit`、`PreToolUse`、`PostToolUse`、`PostToolUseFailure`、`Stop`、`SubagentStop`、`SessionEnd`），把 agent 的动作发给本地的 **worker 服务**——一个带网页查看器的 HTTP API，由 Bun 管理。**observer** 模型把原始工具调用整理成带类型的观察记录和会话摘要，存进 **SQLite**。关键词索引（FTS5）和按意思搜索用的索引都在这一个数据库里，向量在本机计算。早先的版本另外用一个 Chroma 数据库。到下一次 `SessionStart`，会自动加入该项目最近观察记录的索引。

需要深挖时，agent 走项目称为"渐进披露"的三步 MCP 工具：`search` 返回紧凑索引（每条约 50–100 token），`timeline` 看某条结果前后发生了什么，`get_observations` 只拉选中 ID 的完整内容。README 说一条索引大约只有完整记录的十分之一，同时说明这不是实测的整体节省。自动采集会跳过 `<private>` 标签里的内容；你主动保存的笔记则按原文存下。

**observer 跑在哪。** 安装器会在浏览器里打开设置页，让你选本地记忆还是 Cloud Sync。本地记忆不用注册 claude-mem 账号，用的是你的 Anthropic 套餐。Cloud Sync 要登录，沿用你现有的模型来源。你也可以用自己的 OpenRouter 或 Gemini key，或者付费用托管 observer。传 `--provider`、设 `CLAUDE_MEM_ONLINE_OPTIN=false` 或在 CI 里运行，都会跳过登录。Grok Bot 集成默认用托管服务。Cloud Sync 试用不用绑卡（2026-12-28 在 cmem.ai 核对）。

## 什么时候选它

- 你希望 agent 每次开会话就知道上一次发生了什么，又不想手工维护 `CLAUDE.md` 或记忆文件。
- 你在多个 harness 之间切换，想让它们共用一个记忆库。项目给 Claude Code、Codex、OpenCode、Pi、DeepSeek Harness、OpenClaw 等都提供了适配。
- 你想要省 token 的调回方式：先看索引，需要时才取完整内容。
- 你能接受本地常驻一个 worker，并且有 Anthropic 套餐或给 observer 用的模型 key，或者愿意为托管版付费。

## 什么时候不选

- 你想要能当普通文件读写的记忆。claude-mem 把记忆存在 SQLite 里，通过网页查看器访问；要文件式方案，看 [MiMoCode](mimocode.md) 或 `CLAUDE.md` 约定。
- 你不希望会话活动离开本机。数据库默认留在本机，但 observer 要把待整理的内容发给你选的模型服务商，开了 Cloud Sync 数据也会存在 CMEM 那边。使用统计默认开启，可以关掉。
- 你现在就需要开放许可下的团队共享记忆。团队/组织同步保留为商业部分。
- 你要的是代码结构上下文而不是历史记录。那是 [CodeGraph](codegraph.md) 和 [Graft](graft.md) 的活。

## 能力轮廓

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 跨会话记忆 | 非常强 | hooks 自动采集、压缩成观察记录、会话开始时注入 |
| 检索 | 强 | 关键词搜索和按意思搜索都在 SQLite 里；三步 MCP 调回 |
| 跨 agent 集成 | 强 | 为十来个 harness 提供适配和安装器，深浅不一（比如 Grok Bot 是靠监听聊天日志文件） |
| 隐私控制 | 中等 | `<private>` 标签、凭证脱敏、本地记忆不用账号；使用统计默认开启，可关 |
| 纯本地运行 | 中等 | 存储和搜索都在本机，不用账号；但 observer 仍要调模型，Grok Bot 默认用托管服务 |
| 独立运行时 | 不是目标 | 它替 agent 记事，自己不行动 |

## 使用成本

复杂度：中。安装器会装好 Bun、hooks 和 worker，出问题有 `doctor` 命令修复。持续成本在 observer：每次会话都要模型做摘要，费用记在你的 Anthropic 套餐、你的 OpenRouter 或 Gemini key 上，或者 CMEM Pro。发版很频繁：2026-10-23 到 10-26 之间从 v15.0.2 走到了 v15.3.0，到 2026-12-28 已是 v18.0.1。它默认会自动更新，每天检查一次；在它的设置文件里把 `CLAUDE_MEM_AUTO_UPDATE` 设为 `false` 可以关掉。

采用之前还有一点要知道：README 结尾有一节"What About CMEM?"，说 CMEM 是一个加密货币代币，"由第三方创建，但得到 Claude-Mem 作者的正式认可"，并附上了 Base 链上的合约地址。cmem.ai 的产品页面没有提到它。这不改变软件怎么工作，但它是这个项目公开形象的一部分。

## 底线

claude-mem 是被动调回这种模式的外挂版：agent 不用换，加上 hooks 替它记事。如果你的痛点是"每次会话都从零开始"，它正对着这个问题，而且能跨很多 harness 用。登录之前先想好 observer 要跑在哪，因为开源引擎和托管服务是有意分开的两样东西。

## 来源

- [claude-mem README](https://github.com/thedotmack/claude-mem#readme) · [Releases](https://github.com/thedotmack/claude-mem/releases) · [LICENSE（Apache-2.0）](https://github.com/thedotmack/claude-mem/blob/main/LICENSE) · [docs/license.md](https://github.com/thedotmack/claude-mem/blob/main/docs/license.md) · [docs/ip-boundary.md](https://github.com/thedotmack/claude-mem/blob/main/docs/ip-boundary.md) · [cmem.ai](https://cmem.ai/) · [Cloud Sync](https://cmem.ai/cloud-sync) · [文档](https://docs.claude-mem.ai/) · [安装说明](https://docs.claude-mem.ai/installation)
