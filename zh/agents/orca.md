# Orca

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](orca.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/orca.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Orca 是一个开源桌面应用，用来同时跑好几个 coding agent。CLI agent 和订阅都用你已经在付费的那些（Claude Code、Codex、OpenCode、Pi，以及任何其它 CLI agent），Orca 给每个 agent 分配独立的 git worktree、终端和浏览器，再把它们放在同一个窗口和一个手机配套应用里统一追踪。2026 年 11 月起它还有 **Orca Bots**：有记忆、能定时的常驻助手，从聊天、Slack、GitHub 或 Linear 接任务，用的还是那些 agent。Orca 自己仍然不带 agent，是 agent 干活的工作台。

## 速读

| 项目 | 结论 |
| --- | --- |
| 厂商 | Stably AI（`stablyai/orca`，orca.dev，原 onorca.dev；官网写"Backed by Y Combinator"）。LICENSE 文件里的版权方是 Lovecast Inc. |
| 路线 | 工作流 / orchestration layer，横跨多个 CLI agent，而不是架在某一个之上 |
| 仓库 | [`stablyai/orca`](https://github.com/stablyai/orca)：MIT，TypeScript，截至 2026-12-30 共 223.3k star |
| 开源 | 是（MIT）。桌面应用、手机应用，以及把两者配对起来的中继服务都在仓库里 |
| 形态 | macOS、Windows、Linux 桌面应用；iOS 和 Android 配套应用（beta）；可从聊天软件里找到的 Orca Bots；无界面的 `orca serve` 运行时；`orca` CLI |
| 支持的 agent | "Works with any CLI agent"：README 列了三十多个，包括 Claude Code、Codex、Grok、Cursor、GitHub Copilot、Antigravity、OpenCode、Pi、Hermes Agent、Goose、Kimi、Qwen Code 和 DeepSeek Harness |
| 模型与计费 | 用你自己的 agent 订阅或 key："Plug in the subscriptions you already have and run them side by side." 内置账号切换和 Claude / Codex 用量追踪 |
| 使用条件 | 官网写"Free and open source"。Enterprise 页面提供落地指导，只有"Get in touch"联系入口；从 Slack、Discord、GitHub、Linear 或 webhook 找 bot 需要登录 Orca，并经过 Orca Cloud；文档明确说 Orca "does **not** sell managed VPS hosting" |
| 适合谁 | 已经在跑两个以上 coding agent、想把它们放进并行 worktree，并在一个地方完成评审、浏览器调试和手机提醒的开发者 |
| 主要代价 | 你和 agent 之间又多一个应用，而且几乎每天发版；编排、Cloud VM 和远程服务器都标着 experimental 或 beta；agent 和 bot 默认都跳过权限确认，要自己改 |

## 它是什么

官网把 Orca 叫作"The agent development environment"，README 现在的主标题是"Bots inside your agent IDE."。实际上它是一个长得像编辑器的桌面应用，基本单位是 git worktree：可以把同一个 prompt 交给几个 agent，每个都在自己的 worktree 里干活，比较结果，合并最好的那个。围绕这一点，它把平时散在别的窗口里的东西收了进来：

- **终端**：WebGL 渲染、可任意分屏、重启后滚动记录还在。
- **评审**：diff 视图里可以在改动行上留言并发回给 agent，应用内还能看 GitHub PR 和 issue，以及 Linear、Jira 的条目。
- **每个 worktree 一个 Chromium 浏览器**，带 Design Mode：点中页面元素，就把它的 HTML、CSS 和一张裁剪截图送进 agent 的 prompt。
- **Monaco 编辑器**，自动保存；文件和图片可以直接拖进 prompt。
- **通知**：能区分 agent 是做完了，还是在等你。

## Orca Bots（2026-12-23 补充）

Orca Bots 随 `v1.4.265` 在 2026 年 11 月 19 日推出，当时标着 beta；现在的文档里已经没有 beta 标签。每个 bot 有名字、用途、记忆和自动化，住在某一台电脑的一个文件夹里。它通过你自己的 Claude Code、Codex 或其他受支持的 agent 干活，用量算在你的方案里。

- **任务从哪来**：Orca 自己的聊天、Slack、Discord、Telegram、飞书/Lark、iMessage、GitHub 和 Linear；定时（预设、cron 或 RRULE）；或者事件，比如新 PR、新邮件、webhook 调用。
- **代码怎么改**：bot 把活交给一个 worker 会话，在新的 git worktree 里做。改动以分支和 PR 的形式进仓库，不会动你的工作目录。
- **记忆**：普通的 Markdown 文件，可以读也可以改。用 Claude Code 或 Codex 的 bot 默认每晚整理一次；改动可以查看，`MEMORY.md` 的改动一般可以撤销。
- **跑在哪**：你选定的电脑，或者一台和 Orca 配对的服务器，而且机器要醒着并联网。来自 Slack、Discord、GitHub 和 Linear 的请求最多等一天。
- **没人叫也会跑的**：用 Claude Code 或 Codex 的 bot 会做只读巡视（默认工作日早 8 点到晚 8 点每四小时一次）和夜间记忆整理。两者都消耗你的方案用量，都可以关掉。

接任何东西之前，先读它的[安全页](https://orca.dev/docs/bots/security)。Orca 默认的聊天权限是 Full access，新 bot 也从这一档开始。默认只有你能给 bot 派活，但你加进来的人用的是你的权限，而且提要求的人一般也能批准 bot 的审批请求（Telegram 和 Discord 上只有主人能批）。事件规则和 webhook 不受这个名单限制：别人的消息，或者拿到未签名 webhook 地址的人，都能触发。有些规则只是写给模型的指示，不是 Orca 强制执行的限制，比如"没让它合并就别合并 PR"。如果别人也能给 bot 派活，或者它会读外部邮件和 issue，文档建议改成 Ask for approval，前提是所用的 agent 支持；有些 agent 只能以 Full access 运行。

## 它怎么跑 agent

每个 worktree 都要在某台机器上跑，[Ways to run Orca](https://orca.dev/docs/ways-to-run) 页面列了四种：

| 模式 | agent 跑在哪 |
| --- | --- |
| 本地 | 你的桌面电脑 |
| SSH 目标 | 一台通过 SSH 连的主机；编辑器和界面留在笔记本上 |
| Remote Orca Server（beta） | 一台你自己控制、运行 Orca 桌面版或 `orca serve` 的机器；笔记本、网页和手机客户端都配对到它，笔记本睡眠后 agent 照样在跑 |
| Cloud VM（experimental） | 每个 worktree 一个一次性沙箱、虚拟机或 Docker 容器，由仓库里的 `orca.yaml` recipe 在你自己的云账号上启动（文档点名了 Vercel Sandbox、Fly、Modal、SSH 主机和本地 Docker） |

有两项功能让它从窗口管理器变成了编排层：

- **Orchestration**（experimental；截至 2026-12-23，文档说它的面板和开关"temporarily unavailable"）：一个协调者 agent 开一个持久的"Run"，定义带依赖关系的任务，把任务派给各自 worktree 里的 worker agent，再通过收件箱接收 `worker_done`、心跳和提问消息。"Decision gate"会把任务卡住，直到有人做出决定。
- **定时自动化**：用 `orca` CLI 创建自动化，触发方式可以是预设（`hourly`、`daily`、`weekdays`、`weekly`）、cron 表达式或 RRULE 字符串，在指定的仓库或 worktree 里运行，可以跑在本机，也可以跑在已连接的 Orca 主机上。

**手机配套应用**是遥控器，不是编辑器：能看所有已连接主机上的每个 worktree 和 agent 状态，回复正在等你的 agent、附上文件、在源码管理里提交、切换 agent 账号，并在 agent 做完时收到推送。手机可以走局域网直连，也可以通过中继连到桌面；中继的源码在仓库的 `cloud/` 目录里，而生产部署配置和流程"live in the private `stablyai/orca-cloud` repository"。

## 什么时候选它

- 你已经在用不止一个 CLI agent，或者同一个 agent 开好几个会话，正在手工倒腾终端和分支。并行 worktree 加统一状态视图就是这个产品的核心。
- 你想让几个 agent 在同一个任务上赛跑，留下最好的结果。文档把这做成了现成的 recipe（"Race three agents on the same task"）。
- 你想把 agent 放在家里的服务器或 VPS 上一直跑，用手机看进度。Remote Orca Server 加手机配套应用就能做到，不用自己搭，而且跑在你自己的硬件上。
- 你想要一个能从 Slack、GitHub 或 Linear 接活、交回 PR 的 bot，跑在自己的机器和订阅上。先把它的权限模式设好。
- 你付的是 Claude 或 Codex 订阅而不是 API key，想原样用起来。Orca 启动的是厂商自己的 CLI，并追踪它们的用量和限额重置时间。

## 什么时候不选它

- 你只在一个终端里用一个 agent，而且很满意。直接用 [Claude Code](claude-code.md)、[Codex](codex.md) 或 [OpenCode](opencode.md)。
- 你需要一层策略，在所有 agent 前面统一执行审批和花费上限。Orca 的默认做法正相反：除非在 Settings → Agents → Agent Permissions 里选 Manual，它会[带着跳过权限的参数启动受支持的 agent](https://orca.dev/docs/agents/supported)。[Omnigent](omnigent.md) 才是在每个 harness 前面加审批和花费策略的那种。
- 你想按团队来管 agent，有目标、预算和组织架构，而不是按 worktree 管。那是 [Paperclip](paperclip.md)。
- 你需要稳定的接口。它几乎每天发版（`v1.4.239` 到 `v1.4.242` 在 2026 年 10 月 24 日到 27 日之间发布），多 agent 编排、Cloud VM 和 Remote Orca Server 都标着 experimental 或 beta。
- 你想留在现有的编辑器里。Orca 是独立的桌面应用；想在编辑器里直接用 agent，看 [Cline](cline.md)（装在 VS Code 里）或 [Grok Build 桌面版（原 Cursor）](cursor.md)（AI 优先的编辑器）。

## 能力形态

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 并行执行 | 非常强 | 每个 agent 一个 worktree、终端和浏览器；可跑在本地、SSH、远程服务器或每个 worktree 一台 Cloud VM |
| agent 覆盖面 | 非常强 | 任何 CLI agent；README 点名了三十多个 |
| 交付界面 | 非常强 | 三大系统的桌面版、iOS / Android 配套应用、连远程服务器的网页客户端，以及 CLI |
| 评审 | 强 | diff 批注发回给 agent，应用内看 GitHub / Linear / Jira |
| 多 agent 协同 | 中 | bot 会把活交给 worker，也能在群聊里互相交接；另一套协调者 / worker 协议仍是 experimental |
| 调度 | 强 | 预设、cron 和 RRULE 自动化，bot 还支持事件触发；前提是电脑醒着 |
| 记忆 | 中 | 每个 bot 有自己的 Markdown 记忆；普通 worktree 会话仍把 `CLAUDE.md` 和 `AGENTS.md` 交给 agent 自己管 |
| 治理 | 弱 | 有评审节点（把 diff 批注发回给 agent、"等你处理"的通知），但没有跨 agent 的预算策略；`v1.4.322`（2026-12-24）起团队可以用规则关掉成员的 Full access（只管由 Orca 启动的 agent，管不到在 shell 里手动启动的，也管不到自身设置里关掉审批的），没设规则时，新启动的 agent 默认跳过权限确认，bot 默认从 Full access 开始，都要自己改 |

## 使用成本

起步成本低：下载桌面安装包，或者 `brew install --cask stablyai/orca/orca`（README 提醒裸写 `orca` 会装到另一个不相干的 cask），然后指向你已经装好的 agent。远程模式的成本会往上走：Remote Orca Server 要求每个 agent CLI 都在服务器上装好并登录，文档建议机器之间用 Tailscale，而配对链接"grants access to this Orca runtime"，要"like a password"一样对待。Orca 会收集匿名使用遥测，退出方法写在它的[隐私与遥测页面](https://orca.dev/docs/telemetry)。

## 结论

Orca 是给你已有 agent 用的驾驶舱，不是又一个 agent。同时跑好几个 agent 之后会冒出来的那堆活，它都接住了：隔离的 worktree、状态面板、评审、浏览器，还有一部会告诉你哪个跑完了的手机。应用是 MIT，agent 跑在你控制的机器上，不过从 Slack、Discord、GitHub、Linear 或 webhook 找 bot 要依赖 Orca Cloud。有了 Bots，它不再只是驾驶舱：你不在时它也能接活。把 bot 当成拿着你钥匙的新员工来管。选 Orca 是为了把 agent 并排跑起来，或者养一个自己的 bot；需要强制审批的团队不适合。同样是"多个 harness、一层统一"但带策略引擎的，看 [Omnigent](omnigent.md)；想按组织来管 agent、有目标和预算的，看 [Paperclip](paperclip.md)。

具体怎么搭、和同类工具怎么选，见[怎样同时运行多个编码 agent](../comparisons/parallel-coding-agents.md)。

## 来源

- [stablyai/orca README](https://github.com/stablyai/orca) · [LICENSE](https://github.com/stablyai/orca/blob/main/LICENSE) · [Releases](https://github.com/stablyai/orca/releases) · [v1.4.265，首次推出 Orca Bots](https://github.com/stablyai/orca/releases/tag/v1.4.265) · [中继 README（`cloud/`）](https://github.com/stablyai/orca/blob/main/cloud/README.md)
- [orca.dev](https://orca.dev) · [Enterprise](https://orca.dev/enterprise) · [Orca Bots](https://orca.dev/bots) · 文档：[Bots quickstart](https://orca.dev/docs/bots) · [Bot connectors](https://orca.dev/docs/bots/connectors) · [Bot security](https://orca.dev/docs/bots/security) · [Ways to run Orca](https://orca.dev/docs/ways-to-run) · [Remote Orca Servers](https://orca.dev/docs/remote-servers) · [Orchestration](https://orca.dev/docs/cli/orchestration) · [Scheduled automations](https://orca.dev/docs/cli/automations) · [Mobile companion](https://orca.dev/docs/mobile) · [Agent hooks & memory](https://orca.dev/docs/agents/hooks-memory)
