# Codex

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](codex.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/codex.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Codex 是"丢出去、回来 review"这条路线的代表，2026 年 7 月 9 日起它整体并入 ChatGPT 应用——云端委派、桌面 Computer Use、开源 CLI 都在同一个屋檐下。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenAI |
| 路线 | ChatGPT 应用内的 coding agent 表面（云端 + 桌面），外加开源的 Codex CLI |
| 是否开源 | 否，但 Codex CLI 开源（[Apache-2.0](https://github.com/openai/codex/blob/HEAD/LICENSE)） |
| 最适合 | 异步任务、隔离环境、日志证据、并行委派 |
| 主要代价 | 委派-review 的节奏不如本地 agent 即时，且产品表面仍在快速变化 |
| 官网 | https://developers.openai.com/codex |
| GitHub 仓库 | https://github.com/openai/codex |

## 什么时候选它

- 你有很多边界清晰的 coding task，想丢给 agent 并行跑。
- 你很看重测试输出、终端日志和可追踪执行证据。
- 你的团队本来就习惯 issue、PR、review 这种异步工作方式。
- 你接受主产品运行在 ChatGPT / 云端隔离环境里，而不是完全本地执行。

## 什么时候别选

- 你要的是持续、本地、对话式的结对编程体验。
- 你要求严格自托管或离线运行。
- 你真正需要的是带消息渠道和设备能力的 runtime 系统。
- 你想把开源的 Codex CLI 直接当成这个主产品本身来理解。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| Isolated execution | 很强 | 每个任务独立运行是核心卖点 |
| Code execution | 强 | 能跑命令、测试、类型检查 |
| Review evidence | 强 | 很适合 review-first 团队 |
| Background delegation | 很强 | 4 月 16 日更新后多 agent 可并行在同一台机器跑 |
| GitHub / PR handoff | 强 | 适合把结果带回 review 流程 |
| Computer use | 强 | 在任意 macOS app 内后台鼠键操作；7 月 9 日换用 GPT-5.6 后明显更快，而计算机操作正是 9 月 [GPT-6 Astra](gpt-6-astra.md) 升级的主打轴之一 |
| PR review in-app | 强（2026-07-09 新增） | ChatGPT 桌面应用内的侧栏 PR review 和 diff 内联编辑 |
| Local companion surfaces | 强（原"中"） | Codex CLI 已成为一线表面，v0.128（2026 年 4 月）起有持久化 /goal workflow 和 MultiAgentV2；本地图记录到的最新版本是 `rust-v0.164.0`（2026-10-23） |

## DevDay（2026 年 9 月 29 日）

2026 年 9 月 29 日的 OpenAI DevDay 上发布了 GPT-6.1 Sol，Codex CLI `rust-v0.159.1` 当天就把它设为内置默认（见下文"模型层"）。DevDay 还带来了可复用的 Codex 云端环境、刷新后的 Codex CLI、新的代码审查体验，以及 Agents API 里的计算机操作。这些产品变化本地图取自 [TechCrunch 的报道](https://techcrunch.com/2026/09/29/openai-gives-codex-reusable-cloud-environments-that-work-across-devices/)，不是 OpenAI 的页面，也还没有逐项评估。见[市场事件](../market-events.md)。

## 并入 ChatGPT（2026 年 7 月 9 日）

2026 年 7 月 9 日，OpenAI 把独立的 Codex 应用并入 macOS / Windows 的 ChatGPT 桌面应用。对选型来说重要的变化：

- **Codex 成为 ChatGPT 内的一个入口**，与 Chat 和新发布的 agentic 模式 **ChatGPT Work** 并列——所有计划可用，包括免费版。
- **diff 内联编辑 + 侧栏 PR review**，把更多 review 环节搬进应用内部。
- **更快的 Computer Use（由 GPT-5.6 驱动）**，以及跨代码库任务用的**多仓库项目**。
- **规模**：Codex 周活超 500 万，其中 100 万以上的用户完全用它做软件开发以外的工作。
- **Codex CLI 不受影响**——仍是 github.com/openai/codex 的开源终端表面。

## 更早的 2026 扩展（4 月 16 日）

2026 年 4 月 16 日，OpenAI 推出 "Codex for (almost) everything"，是并入 ChatGPT 之前 Codex 产品表面的最大单次更新。对选型来说重要的变化：

- **后台 Computer Use：** Codex 用自己的鼠标和键盘操作任意 macOS app——与通用 computer-use agent 的差距被拉平。
- **并行多 agent 执行：** 多个 Codex agent 可以在同一台 Mac 并行运行，不干扰前台工作。
- **内置浏览器 + 主动建议：** 前端迭代不用切上下文，并基于项目记忆主动提议工作。
- **90+ plugin：** Atlassian Rovo、CircleCI、CodeRabbit、GitLab Issues、Microsoft Suite 等。
- **周活 300 万开发者**（2026 年 4 月数据），约为 3 月初的 2 倍。

Codex CLI（开源终端伴侣，github.com/openai/codex）也走得很快：2026-04-30 的 v0.128.0 引入持久化 /goal workflow、MultiAgentV2 控制、plugin marketplace 安装和更细的权限 profile。现在 CLI 与 Claude Code、Aider 在同一个选型对话里讨论，云端 Codex 产品则作为互补的后台路径。

## 使用代价

复杂度是 Medium。它帮你减轻本地运维负担，但也会把团队带进"远程委派 + 回来看结果"的异步节奏。当前更准确的理解方式是：主产品是闭源云端 agent，Codex CLI 是相关但独立的本地 companion surface。

**审批默认值（2026 年 12 月 23 日更新）。** 12 月里变了三次。`rust-v0.175.0`（12 月 9 日，PR 65236）把一部分会话的审批提示交给自动审查；`rust-v0.176.0`（12 月 10 日）改回由你审批；`rust-v0.180.0`（12 月 23 日，PR 68884）又默认开启自动审查。没有设置 `approvals_reviewer` 时，它现在适用于这样的会话：使用 OpenAI 提供方的默认端点或可识别的 OpenAI API 地址、有工作区写权限、审批策略支持、并且 Guardian 审批已启用。其他会话仍然问你。想让每次审批都由人来看，就显式设置 `approvals_reviewer = "user"`。

**Intel 芯片 Mac。** OpenAI 将在 2027 年 1 月 15 日结束对 Intel Mac 上 Codex CLI、IDE 扩展和 ChatGPT 桌面应用的支持，已安装的不会被停用。

## 模型层

2026-07-09 起 Codex 底层是 **GPT-5.6**（Sol / Terra / Luna 三档）——与产品并入 ChatGPT 同日接棒 [GPT-5.5](gpt-5.5.md)。随后默认值在 2026 年 9 月换了两次。Codex CLI `rust-v0.153.4`（9 月 4 日）按其 release note 的原话，把 [GPT-6 Astra](gpt-6-astra.md) 变成"未显式配置模型时打包的默认"；**自 `rust-v0.159.1`（9 月 29 日）起，打包默认是 GPT-6.1 Sol**。Astra 那段时期留下的一个后果，在你显式钉死 Astra 时仍然适用：正式开放的 Astra **会拒绝一部分网安能力**，安全相邻的工作会继承这条边界。10 月又有两处模型变化。**2026 年 10 月 14 日**，OpenAI 让用 ChatGPT 账号登录的 Codex 和 ChatGPT 下线了 GPT-5.5（用 API key 登录的 Codex 会话不受影响），所以在 ChatGPT 登录的工作区里钉死的 `gpt-5.5` 现在什么也指不到。**10 月 26 日**，GPT-6.1 Terra 在 Codex 里可选，但**不是默认**：`rust-v0.164.0`（10 月 23 日）打包的仍是 GPT-6.1 Sol。**2026 年 11 月 20 日默认又换了一次：**`rust-v0.171.0` 加入 GPT-6.2 Sol 与 Astra，"with Sol as the default catalog selection"（PR 62106），打包默认因此成了 GPT-6.2 Sol。**2026 年 12 月 11 日第四次换默认：**`rust-v0.177.3` 把 GPT-6.3 Astra 设为 "the default model in the bundled catalog"（PR 67276），`rust-v0.178.0`（12 月 15 日）又让没有配置模型的合格个人与企业账号新建对话时 "default to GPT-6.3 Astra"（PR 67370、67380），所以现在的打包默认是 **GPT-6.3 Astra**。三个多月换了四次默认之后的实际规矩：钉死模型 id，不要依赖打包默认，并把模型下线也排进同一张复查日历。完整模型谱系见 [GPT-5.5 profile](gpt-5.5.md)。

## 最后一句

经过 2026 年 7 月 9 日的合并，Codex 更适合理解成 ChatGPT 应用的 coding 表面，而不是一个独立产品：云端委派、桌面 Computer Use、应用内 PR review 全计划可用——外加已经能与 Claude Code、Aider 正面比较的开源终端 CLI。