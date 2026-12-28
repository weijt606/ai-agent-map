# Paradev

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](paradev.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/paradev.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Paradev（原名 Superset）是一个开源桌面工作区，用来并行跑很多个编码 agent。每个任务有自己的 git worktree、分支和终端；Claude Code、Codex 或任何 CLI agent 由你自带，用你自己的套餐和 key，审查、合并和跟进都在一个窗口或手机上完成。它自己不带模型。开箱时它启动 Claude Code 和 Codex 用的是关掉审批提示的参数。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Paradev（GitHub 组织 `ParadevAI`；官网 [paradev.com](https://paradev.com)）。LICENSE 和 CLA 里写的仍是"Superset Inc." |
| 路线 | 工作流 / 编排层，横跨多个 CLI agent，而不是叠在某一个之上 |
| 仓库 | [`ParadevAI/Paradev`](https://github.com/ParadevAI/Paradev)：MIT，TypeScript，截至 2026-12-03 共 17,112 star（仓库创建于 2025-10-21） |
| 是否开源 | 是（MIT）。贡献者要签一份改编自 Apache ICLA 的 CLA。免费套餐覆盖本地工作区、桌面应用和 CLI；远程访问、自动化、手机 App、Slack 和 Linear 集成要 Pro 套餐，云端工作区要 Team 或 Ultra |
| 形态 | macOS 桌面应用（Linux x64 AppImage 标注为"experimental"；"Windows is not yet available"）；`paradev` CLI（`superset` 仍可作别名用）；TypeScript SDK；MCP server；网页、iOS 和 Android 应用 |
| Agent | 支持表里有 22 个 agent，包括 Claude Code、Codex、OpenCode、Cursor Agent、Gemini CLI、Copilot、Amp、Antigravity、Grok、Pi、Oh My Pi、Kimi Code、Kiro 和 Hermes，另外"any other CLI agent"都能作为自定义 agent 加进来。集成深度不一（状态上报、重启后恢复、用量记录） |
| 模型与计费 | 用你自己的订阅或 key：agent "use your own subscriptions and API keys, and Paradev does not proxy model calls." Paradev 不替你选模型，每个 agent 沿用自己的，其中九个有模型选择器 |
| 默认安全姿态 | 内置的 Claude 预设跑的是 `claude --dangerously-skip-permissions`，Codex 跑的是 `codex --dangerously-bypass-approvals-and-sandbox --dangerously-bypass-hook-trust`；Claude 和 Codex 的 chat 会话默认 **Full access**（源码里 `defaultModeId: "bypassPermissions"` / `"agent-full-access"`）。文档原话："Worktrees separate files, but do not sandbox processes" |
| 最适合 | 用 macOS、同时跑好几个 CLI agent、想在一个应用里拿到 worktree 隔离、状态、diff 审查和 PR 合并，并且可以选用手机查看和自动化的开发者 |
| 主要代价 | 默认启动参数很宽松；远程、手机和自动化是付费档位，并且走 Paradev 的 relay；没有 Windows；分析数据默认开启，要自己关 |
| 文档 | [docs.paradev.com](https://docs.paradev.com)（源文件在仓库 [`apps/docs`](https://github.com/ParadevAI/Paradev/tree/main/apps/docs/content/docs) 下） |

## 它是什么

README 的说法是"The open-source workspace for Claude Code, Codex, and any coding agent"，仓库简介写的是"an open-source Codex App and Conductor alternative"。文档把它归结成一条规则："delegate in workspaces, integrate through branches and PRs." 它是桌面应用，不是终端应用："Agents run inside it as a chat or in a terminal. Next to them you get a diff viewer, pull requests, an in-app browser, and a file editor."

围绕这一层，它配了：

- **工作区**：每个工作区是一个独立分支上的 git worktree，带持久终端，"keep running and keep their scrollback when you close or update the app"。支持恢复的 agent（Claude Code、Codex 等）在崩溃或重启后能接着跑。
- **Chat 或终端**：Claude Code、Codex、OpenCode 和 Pi 可以通过 Agent Client Protocol 以 chat 形式运行，**CLI** / **Chat** 切换不丢会话。其他 agent 在终端里跑。
- **状态与审查**：侧边栏显示哪个 agent 在干活、哪个在等你；diff 查看器里可以把选中的行发回给 agent，然后 commit、push、看检查结果、合并。
- **让 agent 来驱动 Paradev**：CLI、SDK 和 MCP server 都能创建工作区、启动 agent、读取它们的终端。自带的 `paradev:orchestrate` skill 让 Claude Code 或 Codex 当协调者，把活分到多个 worker 工作区，"the workers can be any mix of agents Paradev runs."
- **自动化**（Pro）：按每小时、每天、每周或自定义 RRULE 定时跑 agent，或者在 GitHub、Slack、Linear、Sentry、Notion、Microsoft Teams 或 webhook 事件到来时触发。每次运行都会开一个工作区供你审查。
- **远程与云端**（Pro、Team、Ultra）：通过 Paradev Relay 连到另一台机器上的工作区，或者给每个工作区一台独立的云端机器，合上笔记本也照样跑。

为了上报状态，Paradev "wraps agent launch commands and installs lifecycle hooks into their configs"。它"never touches model traffic"。

## 什么时候选它

- 你已经在跑好几个 CLI agent，想让每个任务有自己的 worktree，状态、diff 和 PR 都在一处。FAQ："Agents edit separate copies of the working files, so one agent does not overwrite another agent's changes."
- 你想让几个 agent 赛跑。把"the same prompt to two or more workspaces, each on its own branch, with the same agent or different agents"，然后留下最好的 diff。
- 你想要事件驱动的运行，又不想自己写胶水代码：一个 review 请求、一个 Sentry issue 或一条 Slack 消息都能在新工作区里启动 agent（Pro 套餐）。
- 你想让另一个 agent 或脚本通过 CLI、SDK 或 MCP server 来指挥这一整队 agent。
- 你正要从 Conductor、Orca 或 T3 Code 迁过来。文档给这三个都写了迁移指南。

## 什么时候不选它

- **你期望 agent 先问再动手。** 内置的 Claude、Codex 和 Antigravity 预设"default to their most permissive bypass flags"，Grok、Mistral Vibe、Kiro、Hermes 和 Devin 的预设也带着各自的自动批准参数。想保留提示，要到 **Settings → Agents** 里把这些参数删掉。Claude 和 Codex 的 chat 会话默认 Full access，可以按会话改成"Ask for approval"。
- 你想要一道隔离边界。worktree "do not sandbox processes"，进程共用机器的端口和网络。
- 你用 Windows。只支持 macOS，Linux 是实验性的 AppImage。
- 你想全部用免费档。远程访问、自动化、iOS 和 Android 应用以及 Slack、Linear 集成要 Pro；云端工作区要 Team 或 Ultra。
- 你需要记忆层。Paradev 保存工作区、终端和会话，能把 Claude 的对话记录交给 Codex，但记忆留在各个 agent 自己那里。
- 你只想在一个终端里用一个 agent。直接用 [Claude Code](claude-code.md)、[Codex](codex.md) 或 [OpenCode](opencode.md)。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 并行执行 | 很强 | 每个工作区一个 worktree、分支和持久终端；同一 prompt 让多个 agent 赛跑；本地、远程主机或云端机器 |
| Agent 覆盖面 | 很强 | 支持表里 22 个 agent，外加任意自定义 CLI agent；其中四个能以 chat 形式运行 |
| 交付面 | 强 | macOS 桌面、实验性 Linux、CLI、SDK、MCP server、网页、iOS 和 Android；没有 Windows，手机端暂无推送通知 |
| 协同多 agent | 强 | `paradev:orchestrate` 协调者/worker skill、跨 agent 交接，Claude 和 Codex 的 subagent 显示在父会话下面 |
| 审查 | 强 | diff 查看器里把选中行反馈给 agent，应用内看 PR 检查并合并，内置浏览器有 Design 模式 |
| 定时调度 | 中 | RRULE 定时加事件触发，每个自动化最多 25 个触发器；要 Pro 套餐；本地目标设备在触发时必须在线 |
| 人工审批 | 中 | chat 里点一下就能批准，手机端会标出"需要你授权"；但内置预设带着绕过参数，chat 默认 Full access |
| 记忆 | 弱 | 会话和对话记录；没有自己的记忆层 |
| 治理 | 中 | MIT 加 CLA；relay 和云端功能是厂商服务，放在付费套餐里 |

## 使用代价

起步低：下载 `.dmg`，添加一个仓库，选一个你已经装好并登录的 agent。需要 Git，`gh` 可选，用于 PR 流程。第一件要看的是 **Settings → Agents**，启动命令里带着绕过参数；fork 也会沿用这些参数，因为 Paradev "passes the agent's launch flags ... so a fork runs with the same permissions as a new session"。Paradev 还会改 agent 的配置来装生命周期 hook。远程访问会让工作区流量经过 Paradev Relay，文档提醒把主力工作站暴露出去"makes everything your local host service reaches (files, terminals, agent runs) reachable by clients you grant access to"，建议另用一台机器。产品分析（PostHog）在没有设置文件时默认开启；源码里会话录屏和异常上报跟着同一个开关走。**usage data** 设置或 `DO_NOT_TRACK=1` 可以关掉。SDK 每次调用上报一个事件，设 `SUPERSET_TELEMETRY=0` 才关闭。版本每天都发；最新的稳定桌面版是 `desktop-v2.0.13`（2026-11-30），上面还有一条 canary 通道。

## 和本地图其他条目的关系

Paradev 和 [Orca](orca.md)、[T3 Code](t3-code.md)、[Paseo](paseo.md) 在同一条赛道上：一个桌面工作台，在并行 worktree 里跑你已经付费的 CLI agent，自己不带模型。和这三个比，Paradev 独有的是付费套餐里每个工作区一台的云端机器，还有一张 22 个 agent 的支持表，逐个写明集成到什么程度（Orca 的 README 点名的 agent 更多，超过三十个）。它的默认值也偏宽松，和 Orca 一样：两者启动 Claude Code 和 Codex 时都直接带上它们的 dangerous 绕过参数，T3 Code 让新 thread 默认 Full access，Paseo 让 Claude Code 和 Codex 以各自的 `auto` 模式启动。[herdr](herdr.md) 在终端层面做并行 agent 这件事，不带桌面应用。想把 agent 当成一个有目标、预算和审计日志的组织来管，看 [Paperclip](paperclip.md)。

## 结论

如果你用 macOS、用自己的订阅跑好几个 CLI agent，想在一个应用里拿到 worktree 隔离、状态、审查和合并，并且愿意在付费套餐里用上自动化和云端工作区，Paradev 很合适。它不是 agent，不是沙箱，也不是记忆层。在让它碰任何重要的东西之前，先把 agent 预设里的绕过参数删掉，想清楚要不要开着分析数据，并把远程访问放在一台只装了你愿意共享内容的机器上。

具体怎么搭、和同类工具怎么选，见[怎样同时运行多个编码 agent](../comparisons/parallel-coding-agents.md)。

## 来源

- [ParadevAI/Paradev README](https://github.com/ParadevAI/Paradev) · [LICENSE.md](https://github.com/ParadevAI/Paradev/blob/main/LICENSE.md) · [CLA.md](https://github.com/ParadevAI/Paradev/blob/main/CLA.md) · [SECURITY.md](https://github.com/ParadevAI/Paradev/blob/main/SECURITY.md) · [Releases（desktop-v2.0.13，2026-11-30）](https://github.com/ParadevAI/Paradev/releases) · [paradev.com](https://paradev.com)
- 源码默认值：[`builtin-terminal-agents.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/shared/src/builtin-terminal-agents.ts) · [`harness.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/chat/src/core/harness/harness.ts) · [`telemetry.ts`](https://github.com/ParadevAI/Paradev/blob/main/packages/agent-setup/src/telemetry.ts) · [`posthog.ts`](https://github.com/ParadevAI/Paradev/blob/main/apps/desktop/src/renderer/lib/posthog.ts)
- 文档：[Install](https://docs.paradev.com/install) · [The Paradev model](https://docs.paradev.com/superset-model) · [Supported agents](https://docs.paradev.com/supported-agents) · [Claude Code](https://docs.paradev.com/agents/claude-code) · [Codex](https://docs.paradev.com/agents/codex) · [Chat](https://docs.paradev.com/chat) · [Agent sessions](https://docs.paradev.com/agent-sessions) · [Orchestration](https://docs.paradev.com/orchestration) · [Automations](https://docs.paradev.com/automations) · [Remote access](https://docs.paradev.com/remote-access) · [Terminal scripts](https://docs.paradev.com/terminal-scripts) · [CLI](https://docs.paradev.com/cli/getting-started) · [SDK reference](https://docs.paradev.com/sdk/reference) · [FAQ](https://docs.paradev.com/faq)
