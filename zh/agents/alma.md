# Alma

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](alma.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/alma.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话判断：Alma 是一款开源的电脑和手机应用。它把你已经在用的编码 agent（Claude Code、Codex、Pi 等）显示成普通聊天，并告诉你哪一个在等你回复。这些 agent 在底层由 [herdr](herdr.md) 团队的软件运行。Alma 也有自己的 agent，接上你选的模型服务就能用。

> **2026-12-30 核实：** 本档案依据 Alma 的文档和源代码写成，我们没有安装运行。这个项目一天发布很多次，细节可能很快变化。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | 个人开发者 [`yetone`](https://github.com/yetone)，几乎所有提交都出自这个账号 |
| 路线 | 工作流 / 编排层，同时自带一个 agent |
| 仓库 | [`yetone/alma`](https://github.com/yetone/alma)：MIT，截至 2026-12-30 共 8,080 star。公开仓库创建于 2026-12-24，第一次提交在 2025 年 8 月，2025 年 11 月起持续开发 |
| 是否开源 | 是（MIT）：桌面应用、服务器、iOS 和 Android 应用。[中继](https://github.com/yetone/alma-relay)也是 MIT，可以自己部署 |
| 形态 | macOS、Windows、Linux 桌面应用；Android 应用（APK）；iPhone 应用通过 TestFlight 测试；[Alma Server](https://github.com/yetone/alma/blob/main/website/docs-src/guide/server.md) 可装在 Linux 机器或 Docker 里，带网页界面 |
| Agent | Claude Code、Codex、Pi、oh-my-pi、Antigravity、OpenCode、Grok Build 和 CodeBuddy Code 的会话显示成聊天；其他 agent 显示为实时终端 |
| 模型与计费 | 编码 agent 沿用各自的登录和套餐。Alma 自己的 agent 使用你添加的服务商：OpenAI、Anthropic、Google、DeepSeek、OpenRouter、任何兼容 OpenAI 的 API 等 |
| 默认安全姿态 | 在桌面端，Alma 自己的 agent 执行有风险的 shell 命令前会问，改文件和使用浏览器不问。**在 Alma Server 上，它默认直接使用所有工具，不问。** 编码 agent 按各自的权限设置启动。文档没有提到 shell 命令有沙箱 |
| 最适合 | 同时用好几个编码 agent，想在电脑和手机上都能查看、回复的人 |
| 主要代价 | 公开项目还很新，主要由一个人维护，未关闭的 issue 超过 570 个 |

## 它是什么

Alma 在一个窗口里做两件事。

**它是 herdr 的图形客户端。** 新启动的 agent 运行在 [Herdr Core](https://github.com/herdrdev/herdr-core) 里，这是 herdr 团队另一个独立的开源程序，负责让 agent 的终端一直开着。Alma 也能显示在更早的 [Herdr TUI](herdr.md) 里运行的 agent，并可以帮你把它们搬过来。Alma 读取 agent 输出的内容，按顺序显示成对话，包括工具调用、子 agent 和文件改动。侧栏把它们分成**需要输入**、**工作中**和**已完成**。你输入的内容会直接发给 agent，和在终端里输入一样；也可以随时切回真实的终端。

**它自己也是一个 agent 应用。** 接上模型服务就能聊天。这个 agent 可以改文件、执行 shell 命令、搜索网页、使用内置浏览器、加载 skills 和 MCP server，还能跨对话记住事情。

围绕这两件事，还有：

- **手机应用。** 查看和回复每个 agent；有 agent 需要你时收到通知，并能直接允许或拒绝一条命令。**远程屏幕**可以在手机上查看并操作整个电脑屏幕。
- **看板。** 把任务写成卡片，每张卡片交给一个 agent，做完等你检查。每张卡片用单独的 Git worktree 是一个选项，需要手动打开。
- **Legion（小队）。** 用一个小队完成一个大任务：指挥负责计划，工程师写代码，审查员检查。你确认计划之前，除了侦察员，其他成员都不会开始。
- **定时任务。** 可以只运行一次、按固定间隔运行，或按日历时间运行。Alma 必须开着。
- **其他电脑。** 可以配对另一台电脑上的 Alma，也可以通过 SSH 添加 macOS 或 Linux 机器。
- **团队频道。** 和其他人的 Alma 共用频道，数据放在组织者的电脑上。

## 什么时候选它

- 你同时跑好几个编码 agent，经常漏掉正在等你回复的那个。
- 你想在手机上回复 agent，又不想在手机上开终端。
- 你已经在用 Herdr TUI，想用图形界面看同一批 agent。
- 你想在一个应用里既管编码 agent，又和不同厂商的模型聊天。
- 你想自己部署。代码是 MIT 许可，服务器和中继都可以跑在自己的机器上。

## 什么时候不选它

- **你需要稳定的工具。** 应用本身已有一年左右，但公开仓库才几天，最近 100 个版本是在三天内发布的。[SECURITY.md](https://github.com/yetone/alma/blob/main/SECURITY.md) 写明，安全修复只随最新版本发布。
- **你需要隔离。** 我们没有找到 shell 命令的沙箱。请在没有敏感内容的机器上运行；需要策略层可以看 [Omnigent](omnigent.md)。
- 你主要想看 diff、合并 PR。[Orca](orca.md) 和 [Paradev](paradev.md) 就是围绕这件事做的。
- 你习惯待在终端里。只用 [herdr](herdr.md) 也能看出谁在等你，要装的东西更少。
- 你只在一个窗口里用一个 agent。直接用 [Claude Code](claude-code.md) 或 [Codex](codex.md)。

## 权限与数据

连接手机或服务器之前，请先看这一节。

**哪些操作不会问你。** 在桌面端，普通的只读命令直接执行；命中危险规则的命令会问；其余的由一个小模型评估风险，再决定要不要问。如果评估失败，Alma 会问。文档写明只有 shell 命令会先询问，所以改文件、操作浏览器和使用 MCP 工具都不问。装了浏览器扩展后，还包括你自己已登录的浏览器。这是默认设置，每个对话都可以改成**自动模式**（只有危险命令才问）或**完全授权**（什么都不问）。

从源代码看，还有四种情况也直接放行：

- Alma 自己的 agent 启动的子 agent；
- 定时任务；
- 从 Telegram、Discord 等消息渠道进来的对话；
- 你标记为信任的项目。

**Alma Server 不一样。** `ALMA_TOOL_APPROVAL` 的默认值是 `auto`，工具直接执行，不会问你。改成 `ask`，就可以在网页或手机上批准；两者都没连上时，需要批准的命令会被拒绝。即使这样设置，上面四种情况仍然直接放行。文档提醒：能访问这个端口的人就能控制服务器，包括以它的用户身份执行 shell 命令。

**在 herdr 里运行的编码 agent** 保留各自的权限确认。设置里有一项“启动编码 agent 时跳过权限确认”，默认关闭。Pi 和 oh-my-pi 默认就不会在使用工具前询问，在 Alma 里也一样。另有两种情况不同：作为 ACP 模型服务商添加的 agent 按 Alma 的审批规则走，服务器的默认设置也适用；如果选 Claude Code 来做 Alma 子 agent 的编码工作，它启动时会关掉权限确认。

**远程访问**默认关闭，由你手动打开；除非自己部署中继，否则需要 Alma 账号或中继 token。端到端加密默认开启。文档写明，配对链接可以完全访问那台电脑上的 Alma，请把它当密码保管。

**哪些数据会离开你的电脑。** 消息会发给你选的模型服务商。记忆要经过 embedding 模型转成可搜索的向量，默认用 OpenAI 的模型。应用还可以向 PostHog 发送匿名使用统计。从源代码看，统计默认开启，可以在**设置 → 隐私**里关掉；内容包括模型名称、消息长度、token 用量、对话编号，以及你打开了应用里的哪些界面。项目方称其中不含聊天内容和网页内容。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| Agent 状态感知 | 很强 | 分为需要输入、工作中、已完成，电脑和手机都有通知 |
| 交付面 | 很强 | 三个桌面系统、iOS、Android，服务器还提供网页和终端 |
| 多 agent | 强 | 多个 agent 并排运行，有看板，还有带计划和审查角色的小队 |
| 工具使用 | 强 | 文件、shell、网页、内置浏览器、通过扩展使用你自己的浏览器、skills 和 MCP |
| 部署控制 | 强 | MIT 代码，服务器和中继都能自己部署 |
| 记忆 | 中 | 自动从对话里保存信息，之后搜索使用；可以编辑、删除或关闭。只属于 Alma 自己的 agent，Claude Code 和 Codex 用不到 |
| 定时调度 | 中 | 一次性、固定间隔或按日历；Alma 必须开着 |
| 人工审批 | 中 | 电脑和手机上都能清楚地批准，但改文件、浏览器和 MCP 工具、子 agent、定时任务和服务器默认设置都会跳过 |

## 使用代价

安装包在 [alma.now](https://alma.now/#download)。如果电脑上没有 Herdr Core，Alma 会提供安装，并一起装一个编码 agent。要用 Alma 自己的 agent，需要添加模型服务商，再选一个又小又快的**工具模型**，用来挑选工具和评估命令风险。之后的代价主要是跟上更新：一天会有好几个版本，服务器默认自动安装，可以用 `ALMA_AUTO_UPDATE` 调整。小队会同时消耗好几个 agent 的 token，先设好预算。

## 和本地图其他条目的关系

底下那一层由 herdr 团队提供。[Herdr TUI](herdr.md) 不需要 Alma 就能用，团队在 Herdr Core 上还有自己的[桌面应用](https://github.com/herdrdev/herdr-app)。我们没有看到任何说明表示 Alma 是 herdr 官方产品。[Orca](orca.md)、[T3 Code](t3-code.md)、[Paseo](paseo.md) 和 [Paradev](paradev.md) 用桌面应用解决同一个问题，各有自己运行 agent 的方式。Alma 有两点不同：它建立在 herdr 的软件之上，而且自带一个 agent。在启动编码 agent 这件事上，它的默认设置也比 Orca、T3 Code 和 Paradev 谨慎，那三个启动编码 agent 时会关掉权限确认，除非你自己改。

## 结论

如果你已经在用 herdr，或者想在手机上盯着好几个编码 agent，Alma 值得一试。对一个主要由一个人维护的项目来说，它的范围非常大，公开也才几天。先在没有敏感数据的机器上试；用 Alma Server 时，先设置 `ALMA_TOOL_APPROVAL=ask`，再连接其他东西。这项设置管不到定时任务和消息渠道里的对话。

具体做法和这条赛道上的其他工具，见[同时运行多个编码 agent](../comparisons/parallel-coding-agents.md)。

## 来源

均于 2026-12-30 阅读，源代码对应提交 [`9589490`](https://github.com/yetone/alma/tree/95894901c6fb24366683bb98f5c90a8e99a6aba4)。

- [README](https://github.com/yetone/alma/blob/main/README.md) · [LICENSE](https://github.com/yetone/alma/blob/main/LICENSE) · [SECURITY.md](https://github.com/yetone/alma/blob/main/SECURITY.md) · [发布](https://github.com/yetone/alma-releases/releases) · [alma-relay](https://github.com/yetone/alma-relay)
- 文档：[herdr 客户端](https://github.com/yetone/alma/blob/main/website/docs-src/features/herdr.md) · [工具与权限](https://github.com/yetone/alma/blob/main/website/docs-src/features/tools.md) · [手机](https://github.com/yetone/alma/blob/main/website/docs-src/guide/mobile.md) · [Alma Server](https://github.com/yetone/alma/blob/main/website/docs-src/guide/server.md) · [看板与 Legion](https://github.com/yetone/alma/blob/main/website/docs-src/features/legion.md) · [定时任务](https://github.com/yetone/alma/blob/main/website/docs-src/features/scheduled-tasks.md) · [记忆](https://github.com/yetone/alma/blob/main/website/docs-src/features/memory.md) · [团队](https://github.com/yetone/alma/blob/main/website/docs-src/features/team.md) · [隐私](https://github.com/yetone/alma/blob/main/website/docs-src/privacy.md)
- 源代码：[哪些操作会问、哪些不问](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/server-go/internal/toolapproval/toolapproval.go) · [怎样启动编码 agent](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/electron/herdr/task.ts) · [使用统计](https://github.com/yetone/alma/blob/95894901c6fb24366683bb98f5c90a8e99a6aba4/desktop-native/internal/app/gb1_analytics.go)
