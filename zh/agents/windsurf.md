# Devin Desktop（原 Windsurf）

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](windsurf.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/windsurf.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Devin Desktop 就是原来的 Windsurf。Cognition 在 2026 年 6 月 2 日给它改了名，并用 Devin Local 取代了原来的 Cascade agent。如果你想在一个桌面应用里自己写代码、并行跑本地 agent，还能把任务交给云端的 Devin，可以选它。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Cognition |
| 原名 | Windsurf，用到 2026 年 6 月 2 日。windsurf.com 现在会跳转到 Devin Desktop 页面 |
| 路线 | 编辑器中心：从 VS Code 派生的编辑器，带本地 agent、统一的 agent 列表，并能连接云端 Devin |
| 是否开源 | 否 |
| 最适合 | 想始终守着编辑器，同时让多个本地和云端 agent 干活的开发者 |
| 主要代价 | 闭源；用量限制因套餐而异；扩展来自 Open VSX，而不是微软的扩展市场 |
| 当前版本（2026-12-27） | v3.18.13（2026-12-25） |
| 支持平台 | macOS、Windows 10 及以上、glibc 2.28 及以上的 Linux |
| 官网 | https://devin.ai/desktop |

## 和 Windsurf 相比变了什么

| Windsurf | Devin Desktop |
| --- | --- |
| 内置 agent 是 Cascade | 已在 v3.9.19（2026 年 9 月 8 日）移除，由和 Devin CLI 共用一套 harness 的 Devin Local 取代。旧的 Cascade 对话已打不开；9 月那一版提供过转到 Devin Local 继续的入口 |
| 记忆和工作流 | 改为规则和 skills。原有的 `.windsurf/rules` 和 `.windsurfrules` 文件仍会读取 |
| 按 prompt 积分 | 2026 年 3 月起按 token 计算用量。Pro 有每日和每周额度，Max 只有每周额度，Teams 共用一个团队额度池，企业版按各自协议 |
| 打开先看到编辑器 | 先看到 Agent Command Center，本地和云端的 agent 会话列在一起。完整的编辑器还在，随时可以切过去 |
| JetBrains 插件 | 进入维护模式，Cognition 建议改用 ACP 方式接入 Devin |

Cognition 表示原有套餐和权限不变，设置、扩展和快捷键可以在首次启动时迁移。应用文件名也变了（`Devin.app`、`Devin.exe`、`devin`），公司统一管理的电脑可能要更新允许名单。

## 什么时候选它

- 你想要编辑器，也想有个地方同时看着多个 agent。Agent Command Center 把本地会话和 Devin 云端会话放在同一个列表里。
- 你想在同一个应用里用别家的 agent。Free、Pro、Max 和 Teams 套餐可以通过 ACP 接入 Codex CLI、Claude Agent、OpenCode、Junie 和 Gemini CLI；企业版默认关闭。这些 agent 要自己安装，费用直接付给各自的厂商。
- 你已经在付费用 Devin，想从编辑器里发起和跟进云端任务。
- 你原来用 Windsurf 且用得顺手。它是同一条产品线，更新会直接推送到应用里。

## 什么时候别选

- 你需要开源方案。看 [Continue](continue.md) 或 [Cline](cline.md)。
- 你的工作依赖 Cascade 的记忆或工作流。这些要迁移成规则和 skills。Cognition 提供过迁移向导，但我们没能确认当前版本是否还有。
- 你依赖只在微软扩展市场才有的扩展。先到 Open VSX 查一下有没有。
- 你主要用 JetBrains 的 IDE。旧插件已经不是官方推荐的方式。
- 你现在就要完全离线运行。它有隔离网络版本，但还是测试版，官方文档写明只针对联邦机构（federal）部署。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 编辑器工作流 | 很强 | 从 VS Code 派生，Tab 补全用自家模型 |
| 本地 agent | 强 | 能改文件、跑命令、用 MCP，也能在 git worktree 里工作。改动会留在那里，由你自己合并 |
| 多 agent | 中 | 可以并排开多个会话，通过 ACP 接入第三方 agent，云端会话也在同一列表。subagent 仍标着预览 |
| 人工审批 | 中 | 五种模式：Code、Smart、Ask、Plan 和 Bypass Permissions。Code 模式下，工作区内的修改自动放行，命令、网页抓取和 MCP 工具会先问你。Smart 模式仍在逐步开放。还可以用允许、询问、拒绝规则细调 |
| 沙箱 | 中 | 开启后在操作系统层面限制文件和网络访问，会话改用 Autonomous 模式，需要更多权限时再问你 |
| 记忆 | 有限 | 靠你自己写的规则和 skills；Devin Local 文档没有提到自动积累记忆 |
| 扩展兼容 | 有限 | 默认使用 Open VSX |

## Devin Desktop 还是 Devin

[Devin](devin.md) 是云端 agent：你把任务交出去，回来看结果。Devin Desktop 是装在你电脑上的应用，可以发起和跟进 Devin 的云端会话，但它自己的 agent 在本地运行。Pro、Max 和 Teams 套餐包含 Devin 云端会话，和本地共用同一份用量，目前仍在逐步开放；企业版需要管理员开启。

## 使用代价

复杂度中等。编辑器本身容易上手，要花时间的是设置权限规则、迁移 Windsurf 时期的记忆和工作流，以及摸清常用模型消耗额度的速度，本地和云端任务共用这份额度。用完后，Free 用户只能等重置，付费套餐可以加购。

## 最后一句

把它当成 Devin 的桌面应用来评估，不要套用以前对 Windsurf 的印象：agent、计费方式和首屏都换了。想找最接近的替代，可以拿它和 [Grok Build 桌面版（原 Cursor）](cursor.md)、[Google Antigravity](antigravity.md) 比。

## 来源

2026-12-27 按 Cognition 官方页面核对，没有实测这个应用。

- [Windsurf 改名公告](https://devin.ai/blog/windsurf-is-now-devin-desktop)和[过渡常见问题](https://docs.devin.ai/desktop/devin-desktop-faq)
- [更新日志](https://docs.devin.ai/desktop/changelog)、[Cascade（旧版）](https://docs.devin.ai/desktop/cascade)和[安装要求](https://docs.devin.ai/desktop/install)
- [Devin Local](https://docs.devin.ai/desktop/devin-local/overview)及其[模式](https://docs.devin.ai/desktop/devin-local/modes)、[worktree](https://docs.devin.ai/desktop/devin-local/worktrees)和[自定义](https://docs.devin.ai/desktop/devin-local/customizations)
- [Agent Command Center](https://docs.devin.ai/desktop/agent-command-center)、[在 Devin Desktop 里用 Devin](https://docs.devin.ai/desktop/devin)、[ACP agent](https://docs.devin.ai/desktop/acp)、[推荐扩展](https://docs.devin.ai/desktop/recommended-extensions)、[套餐](https://docs.devin.ai/admin/billing/self-serve)、[用量额度](https://docs.devin.ai/desktop/accounts/quota)和[隔离网络版本](https://docs.devin.ai/federal/air-gapped/overview)
