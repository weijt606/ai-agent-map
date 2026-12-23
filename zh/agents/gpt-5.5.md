# GPT-5.5

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](gpt-5.5.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/gpt-5.5.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：GPT-5.5 是 OpenAI 2026 年春季的前沿 agentic 模型——为多步任务执行、工具调用和自我检查而设计——此后已被接棒两次：2026-07-09 的 GPT-5.6，以及 2026-09-03 的 [GPT-6 Astra](gpt-6-astra.md)。本页作为血统参照保留（见下方"发布后格局"）。

> **从 Codex 与 ChatGPT 下线（2026-10-14）：** 自 2026 年 10 月 14 日 19:00 UTC 起，用 ChatGPT 账号登录的用户在 Codex 和 ChatGPT 里不能再用 GPT-5.5；OpenAI 让他们改用 GPT-6.1 Sol（`gpt-6.1-sol`），并提醒更新仍在选 `gpt-5.5` 的工作区默认、已存设置、自定义 agent 与脚本。OpenAI API 和用 API key 登录的 Codex 会话不受影响，API 仍列着它。来源：[Codex changelog](https://learn.chatgpt.com/docs/changelog)。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenAI |
| 路线 | 曾驱动 Codex、ChatGPT 和 API 的前沿 agentic 模型（已退居参照——7 月由 GPT-5.6、9 月由 [GPT-6 Astra](gpt-6-astra.md) 接棒；2026-10-14 起用 ChatGPT 登录的 Codex 与 ChatGPT 已下线它，现在只剩 API 和 API key 登录的 Codex） |
| 是否开源 | 否 |
| 最适合 | 高自主度编码、科研、多步 agent 工作流、长上下文任务 |
| 主要代价 | 模型边界与 Codex 产品边界容易混淆 |
| 官网 | https://openai.com/index/introducing-gpt-5-5/ |
| API 文档 | https://developers.openai.com |

## 为什么要收录一个模型

本目录里大多数条目是产品或工具。GPT-5.5 是模型。收录原因：OpenAI 明确将它定位为"a new class of intelligence for real work and powering agents"，而且它的发布直接抬高了多个已有 agent 表面的能力上限——Codex、ChatGPT、GitHub Copilot，以及所有基于 API 搭 agent 的团队。

当一个模型的发布改变了基于它构建的所有 agent 的能力，它本身就进入了选型地图。

## 什么时候选它

- 你想用 4 月发布时 OpenAI 最强的那个 agentic 编码模型，并且通过 API 或 API key 登录的 Codex 会话来用（ChatGPT 登录在 2026-10-14 已失去它）。
- 你需要百万 token 上下文窗口来处理大型代码库或长流程研究任务。
- 你在意单任务消耗的 token 数——GPT-5.5 完成相同 Codex 任务所用 token 明显少于 GPT-5.4。
- 你在用 OpenAI API 搭自己的 agent，想要原生工具调用、自我检查和多步规划能力。
- 你的工作流当时跑在 ChatGPT、Codex 或 GitHub Copilot 上，想直接升级到当时的最新模型。对用 ChatGPT 登录的 Codex 和 ChatGPT 来说，这条路在 2026-10-14 已经关闭。

## 什么时候别选

- 你需要开源或自托管模型。GPT-5.5 完全闭源。
- 你需要当前的前沿——2026 年春季之后双方都已迭代了两轮（[GPT-6 Astra](gpt-6-astra.md)、[Claude Fable 5.2](claude-fable-5.md)、[Opus 5](claude-opus-5.md)），见下方"发布后格局"。
- 你要的是一个成品 agent 产品，不是一个模型。那请看 [Codex](codex.md)。
- 你需要完全本地执行，不想依赖云端。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| Agentic coding | 很强 | Terminal-Bench 2.0 得分 82.7%，发布时公开 benchmark 最高 |
| Long context | 很强 | API 支持 1M token 上下文窗口 |
| Tool calling | 强 | 原生工具调用，覆盖代码执行、浏览、文件操作 |
| Self-checking | 强 | 交付结果前会验证自身输出 |
| Multi-step planning | 强 | 能够处理需要规划、工具使用和验证的多部分任务 |
| Token efficiency | 强 | 同等任务所用 token 比 GPT-5.4 更少 |
| SWE-Bench Pro | 中 | 58.6%——落后于 Claude Opus 4.7 的 64.3% |
| 开源 / 自托管 | 无 | 完全闭源，只能通过 API 和产品访问 |

## 在哪里运行

GPT-5.5 不是独立的 runtime，它曾通过以下表面提供；2026-10-14 起，ChatGPT 和用 ChatGPT 账号登录的 Codex 已不再提供它，API 和 API key 登录的 Codex 会话仍可用：

- **ChatGPT** — Plus、Pro、Business、Enterprise 订阅（2026-10-14 下线）
- **Codex** — OpenAI 的 agentic coding 产品，沙盒化云端执行（ChatGPT 登录在 2026-10-14 下线；API key 会话不受影响）
- **API** — Responses 和 Chat Completions API（正在逐步开放）
- **GitHub Copilot** — 在模型选择器中可选，支持 ask、edit、agent 模式

## 使用代价

复杂度 Medium 到 High。通过 ChatGPT 或 Codex 使用时体验直观。OpenAI 的说法是 GPT-5.5 每个任务用的 token 更少——但团队应该拿自己的工作负载做 benchmark，而不是直接信这个结论。

## 和 Codex 的关系

本页讲的是 GPT-5.5 这个模型。[Codex](codex.md) 页面讲的是产品——云端执行环境、隔离模型和 review 工作流。GPT-5.5 曾驱动 Codex（内置默认在 9 月 4 日换成 GPT-6 Astra，9 月 29 日又换成 GPT-6.1 Sol；用 ChatGPT 登录的 Codex 在 2026-10-14 去掉了 GPT-5.5），但它从来不等于 Codex。如果你在选 agent 产品，先看 Codex；如果你在选要接入自己 agent 系统的模型，看这一页。

## 发布后格局（截至 2026 年 10 月）

GPT-5.5 4 月发布后前沿迭代得很快，如今两侧各自又走了两代：

| 发布 | 日期 | 改变了什么 |
| --- | --- | --- |
| **Claude Opus 4.8**（Anthropic） | 2026-05-28 | 修复 Opus 4.7 的啰嗦与 tool-calling 问题；新增 Dynamic workflows（Claude Code 内数百个并行 subagent） |
| **[Claude Fable 5](claude-fable-5.md)**（Anthropic） | 2026-06-09 | 首个 Mythos 级模型——位于 Opus 之上的新等级；7 月 7 日起在 Claude 订阅内按额度计费 |
| **Claude Sonnet 5**（Anthropic） | 2026-06-30 | 中间档，定位接近 Opus 4.8 |
| **GPT-5.6**（OpenAI） | 2026-07-09 | 在 ChatGPT / Codex / API 全面接棒 GPT-5.5，分三档 Sol / Terra / Luna，另有 Ultra 多 agent 模式；发布时领先 Artificial Analysis 编码 agent 指数（Sol 80 vs Fable 5 77.2、GPT-5.5 76.4、Opus 4.8 72.5） |
| **[Claude Opus 5](claude-opus-5.md)**（Anthropic） | 2026-07-24 | 补上了通往 Fable 5 的大部分差距；1M 上下文既是默认也是上限；成为 Claude Max 的默认模型 |
| **[Claude Fable 5.1](claude-fable-5.md)**（Anthropic） | 2026-09-01 | SWE-bench Pro 81.2；Claude Code 网安误报少约 60% |
| **[GPT-6 Astra](gpt-6-astra.md)**（OpenAI） | 2026-09-03 | 发布时是 OpenAI 的天花板；公开版本在网安类 prompt 上受限 |
| **Claude Opus 5.5**（Anthropic） | 2026-09-22 | Anthropic 称其在多数工作上达到 Fable 5.1 的水平；Claude Code `v2.1.280` 起的默认 Opus，到 12 月 21 日为止 |
| **GPT-6 Sol 与 GPT-6 Luna**（OpenAI） | 2026-09-22 | 和 GPT-5.6 Sol、Luna 不是同一个模型 |
| **Claude Sonnet 5.5**（Anthropic） | 2026-09-28 | Terminal-Bench 4.0 70.6%；Claude Code `2.1.284` 起的默认 Sonnet，到 12 月 21 日为止 |
| **GPT-6.1 Sol**（OpenAI） | 2026-09-29 | `rust-v0.159.1` 起成为 Codex 内置默认，接替 Astra，后来自己也被换下；也是 OpenAI 让 GPT-5.5 用户改用的模型 |
| **Claude Haiku 5.5**（Anthropic） | 2026-10-07 | Anthropic 的底档 |
| **GPT-6.1 Terra**（OpenAI） | 2026-10-26 | 在 Codex 里可选，但不是默认 |
| **GPT-6.3 Astra**（OpenAI） | 2026-12-11 | OpenAI 公开可用的天花板（GPT-Ada 仅限受邀），也是 Codex 内置默认；见[基准与计费](../comparisons/benchmarks-and-billing.md) |
| **Claude Opus 5.6** 与 **Sonnet 5.6**（Anthropic） | 2026-12-21 | Terminal-Bench 4.1 73.0% 与 67.9%，厂商自报；Claude Code `v2.1.354` 多数方案的默认 Opus 与 Sonnet |

务实的读法：新项目里 GPT-5.5 已是遗留选择，而且 2026-10-14 起对用 ChatGPT 登录的人来说只剩 API 能用。天花板那一层的决策仍是 **GPT-6.3 Astra（[GPT-6 Astra](gpt-6-astra.md) 的后继）对 [Fable 5.2](claude-fable-5.md)**。再往下，一侧是 GPT-6.2 Sol、GPT-6.1 Terra 和 GPT-6 Luna，另一侧是 Opus 5.6、Sonnet 5.6 和 Haiku 5.5。Claude Code 默认落在这一中间层；Codex CLI 现在默认就是天花板模型 GPT-6.3 Astra。

## 最后一句

GPT-5.5 是 OpenAI agent 生态的一次真实能力跃升——4 月发布时 agentic coding benchmark 最强、百万 token 上下文、更高 token 效率。两代之后它已是遗留选择；本页保留在地图里，作为"2026 春季模型竞赛如何重塑 agent 选型"的参照点，也是 OpenAI 模型血统被写下来的地方。
