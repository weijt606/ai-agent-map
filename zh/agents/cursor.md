# Grok Build 桌面版（原 Cursor）

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](cursor.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/cursor.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话判断：Grok Build 桌面版就是原来的 AI 编辑器 Cursor。SpaceX 在 2026 年 8 月收购了 Cursor，11 月 30 日改名。想在一个产品里同时用编辑器、并行 agent 和云端 agent，可以选它；但要接受一点：能不能用云端 agent 和其他厂商的模型，现在取决于你的套餐。

> **两个产品共用一个名字。** 本页说的是桌面应用，也就是编辑器和 Agents Window。`grok` 命令要另外安装，设置和权限也是独立的，见 [Grok Build 终端版](grok-build.md)。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | SpaceX，品牌名 SpaceXSI。开发 Cursor 的公司 Anysphere 已被收购，公告日期为 2026 年 8 月 14 日 |
| 原名 | Cursor，用到 2026 年 11 月 30 日 |
| 路线 | 编辑器中心：AI 编辑器，加上 Agents Window、云端 agent、网页和手机 |
| 是否开源 | 否。GitHub 上的 `cursor/cursor` 仓库里没有编辑器源码 |
| 模型 | 所有套餐都有 Grok 和 Composer。Anthropic、Google、OpenAI、Meta 的模型需要 Premium 及以上，或仍包含这些模型的旧 Cursor 套餐 |
| 最适合 | 以编辑器为中心，想把写代码、委派和评审放在一个产品里的团队 |
| 主要代价 | 闭源、功能面很宽，改名还没完全收尾；新套餐里其他厂商的模型单独计费 |
| 官网 | https://grok.com/product/build |
| 下载 | https://cursor.com/download （2026-12-28 仍是官方地址） |
| 文档 | https://docs.grok.com/build |

## 和 Cursor 相比变了什么

| 原来的 Cursor | 现在 |
| --- | --- |
| Cursor 编辑器 | Grok Build 桌面版。公告说 IDE、agent 会话和第三方模型"都和以前一样" |
| 基于 VS Code 内部组件的 Agents Window | 重写，目前是公开测试版，不再使用 VS Code 内部组件，网页版用同一套基础 |
| `agent` 命令 | 与旧 Grok CLI 合并成新的 `grok` 命令。公告说调用 `agent` 的自动化可以继续用 |
| Pro、Pro+、Ultra、Start 和 Teams 套餐 | 成为"旧套餐"，原样继续。新用户购买 The X Subscription，它同时包含 Grok、Grok Build 和 X |
| Pro、Pro+、Ultra 和 Teams 包含其他厂商的模型 | 旧套餐仍然包含。新套餐不包含：Premium 及以上可以用，从预付余额里扣 |
| 聊天工具里的 `@Cursor` | Slack 和 Microsoft Teams 里改用 `@Build`。12 月 7 日的更新日志里，GitHub PR 仍写 `@cursor` |
| `.cursor/` 配置 | 仍然读取，包括 `.cursor/skills/` 和 `.cursor/permissions.json` |

把 Grok 和 Grok Build 账号合并到 The X Subscription 是永久的。文档写明，你自己和客服都无法撤销，所以切换前先对照一下现有套餐。

## 什么时候选它

- 你用过 Cursor，而且用得顺手。产品线没有断，旧套餐也继续有效。
- 你想在一个产品里完成本地修改、多 agent 并行、云端 agent 和代码评审。
- 你想在同一个编辑器里挑 Grok、Claude、Gemini 和 GPT，而且你的套餐允许。
- 你想让云端 agent 用自己的机器。Self-Hosted Machines 会在你控制的硬件上执行工具调用，但 agent 本身仍在 Grok Build 的云上运行。

## 什么时候别选

- 你需要开源，或者要求数据完全不经过厂商。即使用自己的 API key，请求也会经过它的服务器。
- 你用的是免费版或 Plus，却想要云端 agent、手机应用，或 Claude、Gemini、GPT。这些要 Premium 及以上，或旧的付费套餐。Plus 也不能填自己的 API key。
- 你需要一个稳定下来的产品。名字、套餐、命令和文档地址都在一个月内变过，有些页面还写着 Cursor。
- 你只想要终端 agent。直接看[终端编码 CLI 对比](../comparisons/coding-cli-agents.md)。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 编辑器工作流 | 很强 | 完整编辑器还在，与 Agents Window 并存 |
| 云端 agent | 强 | 需要 Premium 及以上，或旧的付费套餐。隔离的云端机器，可按计划或事件触发的 Automations，以及 iOS 和 Android 应用 |
| Rules / skills / MCP | 强 | 从 `.agents/skills/` 和 `.cursor/skills/` 加载 skills |
| 集成 | 强 | GitHub、GitLab、Slack、Microsoft Teams、Linear 和 Jira |
| 审批 | 中 | 有三种运行模式，见下文 |
| 自托管 | 弱 | 工具调用可以在你的机器上跑，agent 循环不行 |

## 审批和数据

**运行模式。** 官方推荐 Auto-review：白名单里的调用直接执行，其他 shell 命令尽量放进沙箱，剩下的交给分类器判断。文档明说 Auto-review"不是安全边界"。Allowlist 只有你事先批准的操作才免确认。Run Everything 什么都不问，也不用沙箱。

**训练。** 打开 Privacy Mode 后，你的代码不会用于训练。关闭时，厂商说可能保存代码和提示词，并用来训练自己的模型。Enterprise 默认开启；其他团队是否默认开启，厂商几处页面说法不一。团队和个人都请自己检查这个设置。用自己的 API key 时，零数据保留不适用；另有一些模型也不在零保留范围内。

## 安全记录

- **2026 年 10 月 29 日：Cursor 扩展市场出现恶意扩展。** 攻击者用偷来的凭据，把假冒的 Anthropic Claude Code 扩展（2.1.312 和 2.1.313 版）放进了市场的缓存。它们在线约 11 小时，最多 5,000 名用户可能下载到。如果你当天在 Cursor 里安装或更新过这个扩展，只卸载可能不够，请按[安全公告](https://cursor.com/blog/claude-code-extension-security-notice)处理。
- **同一攻击者此前已复制了客户数据。** [11 月 13 日的报告](https://cursor.com/blog/security-incident-update)说，起因是发给一家供应商的密钥泄露。涉及的数据包括部分客服邮件，以及一些编码会话，后者来自未开启 Privacy Mode 的用户，占比不到 0.05%。不到 0.01% 的客户有 API 凭据外泄。Cursor 自己的部分已归档源码也被访问。公司说客户的代码仓库未受影响，并已联系所有受影响的客户。
- **2026 年 8 月 27 日：被攻击者滥用。** [Gambit Security 报告](https://gambit.security/blog-posts/aurora-ransomware-targets-esxi-abuses-cursor-agent-for-exploitation)，有人在 2026 年 4 月 8 日到 5 月 21 日之间，用 Cursor Agent 在十家机构内部做入侵操作。

## OpenAI 的模型

收购之后，OpenAI 原计划停止供应模型，截止日是 11 月 12 日。据 [WinBuzzer 报道](https://winbuzzer.com/2026/12/03/openai-deal-keeps-gpt-models-in-spacex-coding-app-xcxwbn/)，OpenAI 先延长了期限，又在 12 月 2 日与 SpaceX 达成新协议。2026-12-28 的模型页列有 GPT-6 系列。如果你的工作离不开某一家的模型，最好另备一个能用它的工具。

## 使用代价

复杂度是 Medium。安装很简单，要花心思的是：哪个套餐包含你用的模型，要不要合并账号，以及允许 agent 不问就做多少事。团队还要检查仍写着 Cursor 的脚本、白名单和内部文档。

## 最后一句

喜欢 Cursor 的人可以留下：编辑器还在，旧套餐也有效。新用户先看套餐的模型清单，因为当初让 Cursor 受欢迎的"各家模型任选"，现在要从 Premium 起。最接近的替代是 [Devin Desktop](windsurf.md)、[Google Antigravity](antigravity.md) 和 [TRAE](trae.md)。

## 来源

2026-12-28 按厂商页面核对，另有来源的地方已在文中注明。本页依据文档写成，没有实际运行应用。[改名公告](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) · [收购公告](https://cursor.com/blog/joining-spacex) · [模型和套餐](https://docs.grok.com/build/agents-window/models-and-pricing) · [旧套餐](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans) · [合并账号](https://docs.grok.com/x-subscription/unify-accounts) · [运行模式](https://docs.grok.com/build/agents-window/agent/security/run-modes) · [数据使用](https://cursor.com/data-use) · [隐私](https://docs.grok.com/build/agents-window/help/security-and-privacy/privacy) · [云端 agent 在哪里运行](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/choose-runtime) · [更新日志](https://cursor.com/changelog)
