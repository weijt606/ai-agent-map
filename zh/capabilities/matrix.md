# 能力矩阵

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](matrix.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../capabilities/matrix.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

热度榜回答"谁最火"。本页回答地图真正存在的那个更难的问题：**就某一项能力而言，谁把它当成核心强项。**

每一列都是[重点维度](README.md)之一。每个格子按"这项能力是招牌强项、只是顺带支持、还是根本不是重点"来打分——因为"都支持"这句话，把大部分真实差异都藏起来了。

## 怎么读一个格子

| 标记 | 含义 |
| --- | --- |
| ● | **核心强项**——选它的招牌理由 |
| ◐ | **扎实支持**——真有，但不是主戏 |
| ○ | **有限 / 顺带**——能做，但你会感到接缝 |
| — | **非目标**——不在这个工具的范围内 |

列名，取自[维度词表](README.md)的缩写：**Tool** = 工具调用 · **Exec** = 代码执行 · **Mem** = 记忆 · **Orch** = 编排 · **Multi** = 多 agent · **Appr** = 人工审批 · **Sched** = 调度 · **Surf** = 交互面 · **Deploy** = 部署控制。

> 打分刻意做得粗——它是选型辅助，不是 benchmark。反映的是每个项目在其 profile 里*自述*的重心，不是实验室实测。要看编码能力的硬数字，见 [基准与计费](../comparisons/benchmarks-and-billing.md)。

<p align="center">
  <img src="../../assets/capability-heatmap-zh.svg" alt="各类 agent 在九个能力维度上的核心强项（热力图）" width="100%" />
</p>

上图按组统计了下面各表里的 ●。

## 分数背后的证据

这里的大多数分数是编辑根据各项目档案作出的判断。**记忆**一栏的每个 ● 另外都链接到一条[证据记录](memory-records.md)：存什么、怎么用回来、能不能删、读了哪些代码或文档、什么时候读的。2026-12-28 从 ● 改为 ◐ 的七个项目也附有记录。以后改分数或有人提出异议时，再补新的记录；格式见[证据记录](evidence-records.md)。这个做法来自 [u/teugent](https://www.reddit.com/r/AI_Agents/comments/1v56023/) 的建议。

## 直接执行型 agent（终端与桌面）

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Claude Code](../agents/claude-code.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ● | ◐ |
| [Codex](../agents/codex.md) | ● | ● | ○ | ◐ | ● | ◐ | ◐ | ● | ○ |
| [Aider](../agents/aider.md) | ◐ | ● | ○ | ○ | — | ● | — | ○ | ◐ |
| [Kimi Code](../agents/kimi-code.md) | ● | ● | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [MiMoCode](../agents/mimocode.md) | ● | ● | [◐](memory-records.md#mimocode) | ○ | — | ◐ | — | ○ | ◐ |
| [CodeWhale](../agents/codewhale.md) | ● | ● | ○ | ○ | — | ◐ | — | ○ | ◐ |
| [Grok Build 终端版](../agents/grok-build.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ○ |
| [CodeBuddy](../agents/codebuddy.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ● |
| [OpenCode](../agents/opencode.md) | ● | ● | ○ | ◐ | ○ | ◐ | — | ◐ | ● |
| [oh-my-pi](../agents/oh-my-pi.md) | ● | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ● |
| [cc-haha](../agents/cc-haha.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [Gemini CLI](../agents/gemini-cli.md) | ● | ● | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [Qwen Code](../agents/qwen-code.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | — | ● | ● |
| [ZCode](../agents/zcode.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ● | ○ |

看点：Claude Code、Codex、[CodeBuddy](../agents/codebuddy.md)、Qwen Code 和 ZCode 在**交互面**上拿 ● *（2026-11-27：此前这里漏了 CodeBuddy）*；Codex（并行云端 agent）和 [oh-my-pi](../agents/oh-my-pi.md)（`task` 工具默认最多同时跑 32 个 subagent）是这组里**多 agent** 的两个 ●；oh-my-pi 的审批是 ◐，因为默认模式是 `yolo`；这组里**记忆**没有 ● *（2026-12-28：MiMoCode 改为 ◐，因为主分支现在默认关闭记忆，要手动开启）*；Aider 在显式 diff 的**人工审批**上领先。Grok Build 终端版在厂商 CLI 里**工具调用** + **代码执行**这对组合最强（MCP、skills、插件、hooks、沙箱、工作区 checkpoint），但**部署控制**现在是 ○，因为公开源码停在 2.x 版之前*（2026-12-28：按 2.x 版重新评分，记忆和多 agent 升为 ◐）*。2026-12-03 加入的 [cc-haha](../agents/cc-haha.md) 在循环上的分数和 Claude Code 一样，因为它的引擎就是用 Claude Code 泄露源码改的；它多了**交互面** ●（桌面、手机和八个 IM）和**调度** ◐，**部署控制**是 ○，因为上游代码属于 Anthropic，当前许可也是非商用——考虑它之前先读它的 profile。

2026-09-06 新增四行，而真正把它们分开的那一列是**部署控制**。[OpenCode](../agents/opencode.md) 拿 ●，因为它是 MIT、且不属于任何模型厂商——这也正是别的 harness 愿意架在它上面的原因。[Qwen Code](../agents/qwen-code.md) 同样是 ●，并且是这一组里**交互面**最宽的一行（终端、IDE 插件、桌面、daemon 模式、SDK，以及四个 IM 平台），因为它的客户端*和*权重都开放，还能在运行时换厂商。[Gemini CLI](../agents/gemini-cli.md) 是 ◐：Apache-2.0 的客户端，但绑死一家的模型；2026-06-18 起它不再服务免费用户和 Google AI Pro/Ultra 订阅用户，谷歌把这批人迁到了 [Antigravity](../agents/antigravity.md) 的 CLI。[ZCode](../agents/zcode.md) 是 ○——一个要对厂商服务做认证的桌面客户端（它的源码自 2026-09-20 起已是 Apache-2.0，本矩阵此前把它写成闭源；分数不变，因为一次源码发布本身并不给你一套可自托管的部署）——它也是这一组里**唯一不是终端 CLI** 的条目：它的主对象是一个长跑的 "Goal"，你从微信、飞书或 Telegram 上去看它，这也是为什么在**调度**上它是 ○，而多数终端循环干脆是 —。

## 自己掌控循环的 harness 框架

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Pi](../agents/pi.md) | ● | ● | ◐ | ◐ | ○ | ◐ | ○ | ○ | ● |
| [jcode](../agents/jcode.md) | ● | ● | [◐](evidence-records.md#完整样例jcode-记忆格子) | ◐ | ◐ | ◐ | ○ | ○ | ● |
| [OpenHands](../agents/openhands.md) | ● | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ● |
| [SWE-agent](../agents/swe-agent.md) | ● | ● | ○ | ○ | — | ○ | — | ○ | ● |
| [mini-swe-agent](../agents/mini-swe-agent.md) | ◐ | ● | — | ○ | — | ○ | — | ○ | ● |
| [OpenHarness](../agents/openharness.md) | ● | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ● |
| [QM](../agents/qm.md) | ◐ | ● | [◐](memory-records.md#qm) | ● | ◐ | ● | ● | ● | ● |
| [Omnigent](../agents/omnigent.md) | ● | ● | ○ | ● | ● | ● | ○ | ● | ● |
| [TrueForge](../agents/trueforge.md) | ● | ● | ○ | ● | ◐ | ● | — | ◐ | ● |
| [DeepSeek Harness](../agents/deepseek-harness.md) | ● | ● | ○ | ● | ◐ | ● | — | ● | ● |

看点：整条路线由**部署控制**定义（你拥有循环）。jcode 的**记忆**从 ● 改为 ◐ *（2026-12-27）* ，因为自动召回现在依赖远程服务（见[记忆方案](../comparisons/memory-approaches.md)）；单循环 harness 里，OpenHands 和 OpenHarness 的**编排**最重。

QM 和 Omnigent 打分面很宽，因为它们补的正是单循环 harness 刻意不做的那一层——而且两者分得很干净。*（2026-12-28：现在只有 Omnigent 算元 harness，QM 只跑 Pi。）*[QM](../agents/qm.md) 是这条路线上唯一把**调度**和**交付表面**同时做成核心的，因为每个作用域自带 cron 以及 Slack/web 的存在感。它的**记忆**是 ◐ *（2026-12-28：原为 ●）*：每个作用域各有一份、默认就能用，但不是项目主打的卖点；它的**工具使用**故意只给 ◐（工具面小而固定，靠 skill 扩展而不是靠铺广度）。[Omnigent](../agents/omnigent.md) 则在**多 agent** 上领先——在一个会话里混用多个 harness，包括让一个去评审另一个——而两者都靠策略引擎（而不是逐次编辑弹窗）把**人工审批**做成核心。读这两行时请带上成熟度：QM 2026 年 7 月才公开，Omnigent 自标 alpha，所以这些分反映的是它们声明的设计重心，不是实战验证过的行为。

[TrueForge](../agents/trueforge.md) 是第三种形态：只有一个循环，但把它当成挂在 HTTP API 后面的服务端来跑。它在**工具使用**和**代码执行**上打分像单循环 harness，在**编排**和**人工审批**上打分像元 harness（这两项在它这里是产品界面，不是调试提示），并且拿到这条路线惯常的**部署控制** ●——它是 MIT、设计上就自托管。两个空格正是它的形状：**完全没有定时原语**，以及**交付面**止步于聊天 UI、API 和一个可嵌入组件，而不是渠道适配器。它的**记忆** ○ 是有意的：持久化会话与压缩属于持久性和上下文工程，不是跨会话学习。成熟度提醒同上——公开六周，版本还是 0.x 的 release candidate。

[DeepSeek Harness](../agents/deepseek-harness.md) 又是第四种形态，它这一行在你知道原因之前会显得奇怪：它在**编排**、**人工审批**、**交互面**上都是 ●，不是因为它比上面那些循环功能更多，而是因为这三样都是*基础层里的插件*而非产品决策——agent 循环本身可以从配置替换，审批与沙箱策略住在共享的 `dsh-base` bundle 里，而同一套代码能产出 Web UI、headless 运行器、JSON-RPC SDK 和 ACP server。它的**记忆** ○ 和 TrueForge 是同一个判断：append-only 的会话日志是持久性，不是学习。**调度**空着是因为它根本没有调度原语。每一个格子都要对着项目自己贴的标签读——developer preview，且明说会有破坏兼容性的变更。

## 编辑器中心 & 评审优先

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Grok Build 桌面版（原 Cursor）](../agents/cursor.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [Devin Desktop](../agents/windsurf.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ○ | ◐ | ○ |
| [Google Antigravity](../agents/antigravity.md) | ● | ● | ○ | ● | ● | ◐ | ● | ● | ○ |
| [TRAE](../agents/trae.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ● | ○ |
| [Continue](../agents/continue.md) | ◐ | ○ | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [Cline](../agents/cline.md) | ● | ● | ○ | ○ | — | ● | — | ◐ | ◐ |
| [GitHub Copilot](../agents/github-copilot.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [CoStrict](../agents/costrict.md) | ● | ● | ○ | ● | ◐ | ● | ○ | ◐ | ● |
| [Open Code Review](../agents/open-code-review.md) | ● | — | — | ● | ◐ | ◐ | ○ | ● | ● |
| [Automagik Genie](../agents/froge-code.md) | ● | ● | ○ | ● | ◐ | ● | — | ○ | ◐ |

看点：**人工审批**拿 ● 的是 Cline 和 CoStrict（Cline 靠的是可以分别设置的批准开关，要自己设置，默认改文件前不询问）；Continue 已停止维护（*两项均为 2026-12-31 核对*）；**部署控制**拿 ● 的是 CoStrict 和 Open Code Review 两个（CoStrict 是私有化、本地部署）；**编排**拿 ● 的是 CoStrict、Open Code Review 和 Automagik Genie（CoStrict 靠的是需求→评审的标准化流程）。

[Open Code Review](../agents/open-code-review.md) 在这一组里形状特别，值得仔细读：它在代码执行和记忆上是 **—**，因为它从不运行你的代码，除了可续跑的会话之外也不保留状态；人工审批只给 **◐**，不是因为把人晾在一边，而是因为它根本没有"审批闸口"可给——它只留评论然后停下。它的**编排** ● 对一个评审工具来说很反常，而这恰恰就是产品本身：确定性的文件选择、打包成并发子 agent、以及包在模型外面的规则匹配。它的**交付表面** ● 覆盖一个 CLI、四套 CI 系统，以及 Claude Code、Codex、Cursor、OpenCode 的插件。

[Automagik Genie](../agents/froge-code.md) 归进这一组，靠的是**人工审批**：由没写代码的 agent 评审，只有人能合并。**代码执行** ● 背后是 worktree 隔离。*（2026-12-27：这一行原叫 “Froge Code”，没有查到叫这个名字的产品。）*

## 托管 & 云端委派

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Devin](../agents/devin.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | — |
| [Jules](../agents/jules.md) | ● | ● | ○ | ◐ | ◐ | ◐ | ◐ | ◐ | — |
| [Claude Managed Agents](../agents/claude-managed-agents.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | — |

*Jules 将于 2026 年 12 月 31 日关闭，这一行仅供参考。*

看点：这条路线的取舍全在最后一列——你放弃**部署控制**，换来前台 CLI 给不了的**调度**和后台执行。

## 叠在基座之上的编排层

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [oh-my-claudecode](../agents/oh-my-claudecode.md) | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ |
| [oh-my-codex](../agents/oh-my-codex.md) | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ |
| [Ruflo](../agents/ruflo.md) | ◐ | ◐ | ◐ | ● | ● | ○ | ◐ | ◐ | ◐ |
| [Orca](../agents/orca.md) | ◐ | ● | ◐ | ● | ● | ◐ | ● | ● | ● |
| [T3 Code](../agents/t3-code.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ● |
| [Paseo](../agents/paseo.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ● |
| [herdr](../agents/herdr.md) | ○ | ◐ | ○ | ● | ● | ○ | ○ | ◐ | ● |
| [Paradev](../agents/paradev.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ◐ |
| [Alma](../agents/alma.md) | ● | ● | ◐ | ● | ● | ◐ | ◐ | ● | ● |
| [Paperclip](../agents/paperclip.md) | ◐ | ◐ | ○ | ● | ● | ◐ | ● | ◐ | ● |

看点：**编排**就是它们存在的理由。oh-my-claudecode、oh-my-codex 和 Ruflo 给基座 agent 加上 teams、skills 和持久工作流，其中 Ruflo 在多机联邦上走得最远。Orca 和 Paperclip 则横跨许多不同的 agent：Orca 是并行 worktree 的工作台，它的 bot 现在是 README 主打的功能，补上了**调度**（●）和自己的记忆（◐）；审批给 ◐，因为它启动 agent 时默认关掉权限确认（2026-12-23 重新打分），Paperclip 是带工单、预算和 routine 的受治理组织（**调度** ●；审批给 ◐，因为它驱动的 harness 默认全自动）。[T3 Code](../agents/t3-code.md)、[Paseo](../agents/paseo.md) 和 [herdr](../agents/herdr.md) 同样驱动你已有的 agent。T3 Code 和 Paseo 从一个 server 或 daemon 出发，配桌面、网页和手机客户端；T3 Code 的审批是 ◐，因为新 thread 默认 Full access，Paseo 的是 ◐，因为策略取决于各 provider 自己的模式。herdr 是终端那一端：类 tmux 的工作区加 CLI 和 socket API，审批是 ○，因为决定留在各 agent 自己的界面里，调度是 ○。 [Paradev](../agents/paradev.md)（原名 Superset）和 Orca 是同一种并行 worktree 桌面形态。审批给 ◐，因为内置的 Claude Code 与 Codex 预设带着跳过权限的参数启动，聊天默认 Full access；部署控制给 ◐，因为远程访问、手机端、自动化和云端工作区都走厂商的付费套餐。[Alma](../agents/alma.md) 把运行在 herdr 软件里的 agent 显示成电脑和手机上的聊天，还自带一个 agent，所以**工具使用**是 ●。审批给 ◐：它自己的 agent 在桌面端执行有风险的命令前会问，但改文件、浏览器和 MCP 工具、子 agent 和定时任务不问，在 Alma Server 上默认什么都不问。记忆给 ◐，因为只有 Alma 自己的 agent 用得到。

## 自建框架

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [LangChain](../agents/langchain.md) | ● | ◐ | ◐ | ● | ◐ | ◐ | ○ | — | ● |
| [LangGraph](../agents/langgraph.md) | ● | ◐ | [◐](memory-records.md#langgraph) | ● | ● | ◐ | ◐ | — | ● |
| [CrewAI](../agents/crewai.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | — | ● |
| [LlamaIndex](../agents/llamaindex.md) | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ○ | — | ● |
| [eve](../agents/eve.md) | ● | ● | ◐ | ● | ● | ● | ● | ● | ● |
| [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | — | ● |
| [Semantic Kernel](../agents/semantic-kernel.md) | ● | ◐ | ◐ | ● | ● | ○ | ○ | — | ● |
| [Haystack](../agents/haystack.md) | ● | ○ | ◐ | ● | ◐ | ◐ | — | ◐ | ● |
| [Pydantic AI](../agents/pydantic-ai.md) | ● | ○ | ○ | ◐ | ◐ | ◐ | ○ | — | ● |
| [DSPy](../agents/dspy.md) | ◐ | ○ | ○ | ● | ○ | ○ | — | — | ● |
| [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | ● | ● | ◐ | ◐ | ● | ◐ | — | — | ● |
| [Google ADK](../agents/google-adk.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | ◐ | ● |
| [Mastra](../agents/mastra.md) | ● | ◐ | [●](memory-records.md#mastra) | ● | ◐ | ◐ | ◐ | ● | ● |

看点：库这一批里，LangGraph 在保存状态和**多 agent**上最强。它的**记忆**是 ◐ *（2026-12-28：原为 ●）*，因为提取和召回长期事实的代码要你自己写，而 Mastra 自带现成做法、只需配置；LlamaIndex 的记忆是数据/检索，不是对话。LangChain、CrewAI、LlamaIndex、Haystack 和 Pydantic AI 的**人工审批**是 ◐（2026-12-28：原为 ○）：官方文档都写明了内置的暂停等人确认的做法，默认不开。更完整的比较见 [AI Agent 框架对比](../comparisons/agent-frameworks.md)。

[eve](../agents/eve.md) 是打破这一组形态的那一行，值得当作对照来读。它上面的每一个在**交互面**上都是 **—**，因为库不决定 agent 最后出现在哪里；eve 自带八个以上渠道适配器，所以它是这里唯一一个**交互面**、**定时**、**人工审批**同时为核心的条目（在工具上设置 `approval`，运行就会停下来等人确认；默认关闭）。它的**代码执行** ● 指的是每个 agent 一个沙箱，不是一个辅助工具；**记忆**是 ◐：持久会话能扛过重新部署，跨会话记忆则是可选配置。**部署控制**是 ● *（2026-12-27：原为 ◐）* ，因为官方文档现在除了 Vercel，也写明了怎么在自己的 Node 服务器上自托管。

[Microsoft Agent Framework](../agents/microsoft-agent-framework.md) 归在库这一边而不是 eve 那一边：**交互面**空着的理由和 LangChain 一样——它给你的是 SDK，不是渠道。在组内把它区分开的是**编排**与**多 agent**：跨 Python、.NET、Go 的具名图模式（顺序、并发、交接、群体协作），外加把**人工审批**当作一等生产关切而不是事后补丁。它的**调度** ○ 反映的是持久性与可重启，那和一个调度器不是一回事。注意这里的继承关系：这一行替代的是本矩阵从来没有过的 AutoGen 行——因为微软已把 AutoGen 归档。

2026-09-06 补进来的四个库，把这一组**交互面**那一列为什么空着说得更清楚了。[Semantic Kernel](../agents/semantic-kernel.md) 在**编排**与**多 agent**上打得像 LangGraph（函数调用加 agent 框架），但微软现在主要做它的继任者 Agent Framework；它主要适合已经在用的应用。[Haystack](../agents/haystack.md) 是**交互面**上的例外——Hayhooks 把 pipeline 暴露成 HTTP 与 MCP 端点，这是排在它上面的库都没有的——而它的**代码执行**仍是 ○，因为它做的是检索与路由，不是运行。[Pydantic AI](../agents/pydantic-ai.md) 这一行窄得有道理：它的差异点（类型安全、结构化输出、依赖注入）根本不是本矩阵的列，它的**多 agent** 是 ◐（2026-12-28：原为 ○），因为官方文档写明了委派、交接和图。[DSPy](../agents/dspy.md) 是这组里最不像 agent 的一行——**编排** ● 是因为模块可组合，**工具使用** ◐，再往下都空着，因为它是你对着 pipeline 用的一个提示词编译器，不是一个运行时。

2026-12-28 新增三行。[Mastra](../agents/mastra.md) 和 eve 最接近：聊天渠道是核心，记忆更强，但定时任务可能被跳过，所以**调度**是 ◐。[Google ADK](../agents/google-adk.md) 的**记忆**是 ◐，因为功能较全的记忆服务都在 Google Cloud 上，本地的只是简单的文本搜索；**交互面**是 ◐，因为自带 API 服务器和 Slack 接入。[OpenAI Agents SDK](../agents/openai-agents-sdk.md) 的**代码执行**是 ●，因为有沙箱 agent；**编排**是 ◐，因为没有流程图。三者的**人工审批**都是 ◐：内置，但默认不开。

## 运行时、网关 & 上下文基础设施

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [n8n](../agents/n8n.md) | ● | ◐ | ○ | ● | ◐ | ◐ | ● | ◐ | ● |
| [Letta (MemGPT)](../agents/memgpt.md) | ◐ | ○ | [●](memory-records.md#letta-memgpt) | ◐ | ◐ | ○ | ○ | — | ● |
| [Open Interpreter](../agents/open-interpreter.md) | ● | ● | ○ | ○ | ◐ | ◐ | ○ | ◐ | ● |
| [Flowise](../agents/flowise.md) | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [RocketRide](../agents/rocketride.md) | ● | ◐ | ○ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [LiteLLM](../agents/litellm.md) | — | — | — | ○ | — | — | — | — | ● |
| [Claude Code Router](../agents/claude-code-router.md) | ◐ | — | — | ○ | ○ | ○ | — | ◐ | ● |
| [CC Switch](../agents/cc-switch.md) | ○ | — | — | ○ | — | — | — | ○ | ● |
| [Langfuse](../agents/langfuse.md) | — | ○ | ○ | — | — | ◐ | ○ | ◐ | ● |
| [CodeGraph](../agents/codegraph.md) | ◐ | — | [●](memory-records.md#codegraph) | — | — | — | — | ◐ | ● |
| [Graft](../agents/graft.md) | ◐ | — | [●](memory-records.md#graft) | — | ○ | — | — | ◐ | ● |
| [claude-mem](../agents/claude-mem.md) | ◐ | — | [●](memory-records.md#claude-mem) | — | — | — | — | ◐ | ◐ |
| [Graphify](../agents/graphify.md) | ◐ | — | [●](memory-records.md#graphify) | — | ○ | — | — | ◐ | ● |
| [Understand Anything](../agents/understand-anything.md) | ◐ | — | [◐](memory-records.md#understand-anything) | — | ○ | — | — | ● | ● |
| [CLI-Anything](../agents/cli-anything.md) | ● | ◐ | — | — | — | — | — | ◐ | ● |

看点：这组是黏合层，所以形状很偏。n8n 在**调度**（事件/cron 触发）上领先；Letta 是自编辑**记忆**的参照；CodeGraph、Graft 和 Graphify 的"记忆"主要是代码地图（上下文，不是对话）——它们差在存储形态而不是记什么：CodeGraph 用 MCP 供一份 SQLite 索引，Graft 写成 agent 当文件读的互链 markdown，另外还会存下关于过往决定的短笔记，Graphify 写出一份团队可带 union 合并驱动提交的 `graph.json`，并经可选的语义那一遍覆盖文档与媒体；claude-mem 记的是会话历史而不是代码，部署给 ◐ 是因为写笔记那一步要用模型，默认是远程模型；LiteLLM 是纯网关——唯一真正的列是**部署控制**。[Langfuse](../agents/langfuse.md) 在这里几乎什么都不得分，而这是设计使然：它*观察* agent 而不行动，所以它真正的列是**部署控制**（自托管免费不限量）和**人工审批**（标注队列、LLM-as-a-judge 评审）——见[观测与评估](../comparisons/observability-and-evals.md)。 2026-12-03 新加的几行里，[Understand Anything](../agents/understand-anything.md) 是唯一一个把给人看的 dashboard 当招牌的上下文层（**交互面** ●），图谱由宿主 agent 自己的模型来写；[Claude Code Router](../agents/claude-code-router.md) 是面向 agent 的 LiteLLM：一个本地桌面网关，按 profile 启动具体的 agent，再把它们的请求在服务商之间路由；[CC Switch](../agents/cc-switch.md) 在一个桌面应用里改写各编码 CLI 的供应商配置，和 LiteLLM 一样主要得分在**部署控制**。2027-01-01 新加的 [RocketRide](../agents/rocketride.md) 形状接近 Flowise：**编排**靠流水线拿到 ●；**人工审批**是 ○，因为运行中不能暂停等人；**记忆**是 ○，因为没有内置的对话存储。

## 自托管、多渠道 & 自主

| 项目 | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Hermes Agent](../agents/hermes-agent.md) | ● | ● | [●](memory-records.md#hermes-agent) | ● | ● | ◐ | ◐ | ● | ● |
| [OpenClaw](../agents/openclaw.md) | ● | ● | ◐ | ● | ● | ◐ | ◐ | ● | ● |
| [Mercury Agent](../agents/mercury-agent.md) | ● | ◐ | [●](memory-records.md#mercury-agent) | ◐ | ◐ | ● | ● | ● | ● |
| [Goose](../agents/goose.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ● |
| [OpenHuman](../agents/openhuman.md) | ● | ○ | [◐](memory-records.md#openhuman) | ◐ | — | ◐ | ● | ● | ◐ |
| [AutoGPT](../agents/autogpt.md) | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [AI Edge Gallery](../agents/ai-edge-gallery.md) | ◐ | ○ | ○ | — | — | ◐ | — | ◐ | ● |
| [WorkBuddy](../agents/workbuddy.md) | ● | ◐ | ○ | ● | ● | ○ | ● | ● | ○ |
| [Kimi Work](../agents/kimi-work.md) | ● | ◐ | ◐ | ● | ● | ◐ | ● | ◐ | ○ |
| [Agent Zero](../agents/agent-zero.md) | ● | ● | [◐](memory-records.md#agent-zero) | ◐ | ● | ○ | — | ○ | ● |
| [Julep](../agents/julep.md) | ● | ◐ | ◐ | ● | ◐ | ● | ◐ | ○ | ● |
| [GenericAgent](../agents/generic-agent.md) | ● | ● | [●](memory-records.md#genericagent) | ○ | — | ○ | — | ○ | ● |
| [ml-intern](../agents/ml-intern.md) | ● | ● | ○ | ◐ | — | ○ | — | ○ | ● |
| [DeerFlow](../agents/deer-flow.md) | ● | ● | [●](memory-records.md#deerflow) | ● | ● | ◐ | ◐ | ● | ● |
| [nanobot](../agents/nanobot.md) | ● | ◐ | [◐](memory-records.md#nanobot) | ◐ | ◐ | ○ | ● | ● | ● |
| [CowAgent](../agents/cowagent.md) | ● | ◐ | [●](memory-records.md#cowagent) | ◐ | ● | ○ | ◐ | ● | ● |
| [QwenPaw](../agents/qwenpaw.md) | ● | ◐ | [●](memory-records.md#qwenpaw) | ◐ | ● | ◐ | ◐ | ● | ● |
| [ZeroClaw](../agents/zeroclaw.md) | ● | ● | ◐ | ◐ | ◐ | ● | ◐ | ● | ● |
| [NanoClaw](../agents/nanoclaw.md) | ● | ● | ◐ | ◐ | ● | ◐ | ◐ | ● | ● |
| [Rakazo](../agents/rakazo.md) | ● | ● | ◐ | ◐ | ● | ● | ● | ● | ● |
| [Nod](../agents/nod.md) | ● | ◐ | [●](memory-records.md#nod) | ◐ | ◐ | ● | ● | ◐ | ● |

看点：[eve](../agents/eve.md) 现在是全图覆盖面最广的单个 profile（八个 ●；2026-12-27 按自托管文档把部署控制改为 ●）。其次是 Hermes、[Omnigent](../agents/omnigent.md)、[DeerFlow](../agents/deer-flow.md)、[Rakazo](../agents/rakazo.md)（各有七个 ●），几乎每个维度都强。*（2026-11-18：这句此前漏了 Omnigent；DeerFlow 是新加的，打分与 Hermes 完全相同，审批和调度要运营者手动开启。）* 另一个新行 [nanobot](../agents/nanobot.md)：**调度**是 ●，因为 heartbeat 默认开启；**记忆**是 ◐ *（2026-12-28：原为 ●；Dream 默认运行，但旧笔记没有排序检索，项目也不主打记忆）*；审批是 ○，因为它只有访问配对，没有逐个动作的审批。2026-11-27 新加的四行里，[ZeroClaw](../agents/zeroclaw.md) 和 Mercury 一样在**人工审批**上拿 ● *（2026-12-03：这里原写"仅有的两个 ●"，加入 Rakazo 和 Nod 后已不成立）*（默认 `supervised` autonomy，中风险操作会在发起对话的渠道里等批准）；[CowAgent](../agents/cowagent.md) 和 [QwenPaw](../agents/qwenpaw.md) 在**记忆**上拿 ●，CowAgent 的审批是 ○，因为它的权限模式只会放行或拒绝，不会先问你。两者的**调度**是 ◐ 而不是 nanobot 那样的 ●：夜间的记忆任务默认会跑，但面向用户的调度在 CowAgent 里只是一个工具，QwenPaw 的 heartbeat 默认关闭；[NanoClaw](../agents/nanoclaw.md) 把每个 agent 会话放进独立的 Docker 容器。Mercury 把招牌级**人工审批**和**调度**配在一起（权限硬化、常驻）；OpenHuman 有**调度**，记忆则要登录或接上自己的存储才会开启（◐，2026-12-28）。 2026-12-03 新加的两行里，[Rakazo](../agents/rakazo.md) 给每个 bot 一台自己的 Linux 电脑，群聊里的 bot 可以互相委派，每个空间默认 Auto 审批，上面再叠审批卡片、拦截规则和花费上限；记忆是 ◐，因为按语义召回要接外部记忆服务。[Nod](../agents/nod.md) 在**人工审批**和**记忆**上拿 ● 是同一个原因：服务端信任检查会拦下你原话没覆盖的任何操作，笔记也只从主人自己的消息里写入，唯一例外是从已发 Gmail 学到的一条写作风格笔记。

[WorkBuddy](../agents/workbuddy.md) 与 [Kimi Work](../agents/kimi-work.md) 是本矩阵里第一批桌面知识工作 agent，两行打分几乎一致，是有原因的：它们就是同一套循环，只不过指向文档而不是代码仓库。两者在**编排**、**多 agent**、**调度**上都是 ●——多个专职 agent 并行处理同一个目标，按 cron 或在厂商云里全天候跑——而两者在**部署控制**上都是 ○，这才是诚实的代价。它们是闭源客户端，握着对你文件系统的授权访问，在 Kimi Work 的情形里还握着一个你已经登录的浏览器。**人工审批**上 Kimi Work 是 ◐ *（2026-12-27：原为 ○）* ：默认会在改文件或运行代码前询问，全自动档则从不询问。WorkBuddy 仍是 ○。

2026-09-06 补进来的四个分成两种形态。[Agent Zero](../agents/agent-zero.md) 与 [GenericAgent](../agents/generic-agent.md) 都会把有效的做法存下来，以后再用。GenericAgent 的**记忆**是 ●，因为它就靠保存下来的流程变强；Agent Zero 是 ◐ *（2026-12-28：原为 ●）*，召回虽然自动，但项目现在主打的是 Linux 工作环境。[ml-intern](../agents/ml-intern.md) 打得像一个窄口径的自主编码 agent（工具与执行 ●，多 agent —），读它要连着它自己的定位读：整个设计是为 ML 工程，不是通用工作。[Julep](../agents/julep.md) 是最奇怪也最有用的一行——它是 Temporal 支撑的工作流引擎，所以**调度**与**记忆**核心到这一组里没有第二个能做到，代价是交互面 ○，以及一个**已经不存在的托管选项**。

## 浏览器 agent

| 项目 | 工具 | 执行 | 记忆 | 编排 | 多 agent | 审批 | 调度 | 交互面 | 部署 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Browser Use](../agents/browser-use.md) | ● | ○ | ○ | ○ | — | ○ | — | ◐ | ● |

看点：这一行窄得是故意的，因为 Browser Use 是**你交给 agent 的一项能力**，不是替代 agent 的东西。**工具使用**是 ●——驱动一个真浏览器就是它的全部产品——**部署控制**是 ●（MIT、可自托管、与模型无关，托管云是选项而不是前提）。其余都薄，也是刻意的：它不编排、不调度、不跨运行记忆；那些得由你带来的 harness 负责。真正值得争论的格子是 ○ 的**人工审批**。这个库是可以被划范围的，但它的默认姿态是一个自主循环在你的活跃会话里行动，而本地图打分打的是声明的默认值，不是一个谨慎的操作者能配出什么。可比的还有 Stagehand（MIT，TypeScript，SDK 形态）与 Skyvern（AGPL-3.0，工作流形态），两者都在候补名单上。

## 本矩阵刻意不打分的东西

这里的覆盖是判断，不是疏漏；把缺口写出来，是为了不让"少一行"被读成"少一个项目"。

- **消费级个人 agent** —— [ChatGPT dots](../agents/chatgpt-dots.md)、[Gemini Task](../agents/gemini-task.md)、[Claude（Cowork）](../agents/claude-cowork.md)、[Claude Duet](../agents/claude-duet.md)、[Muse](../agents/meta-muse.md)、[Instinct](../agents/instinct.md)、[Grok Bot](../agents/grok-bot.md)、[Cue](../agents/manus-cue.md)、[豆包](../agents/doubao.md)、[千问 App](../agents/qwen-app.md)、[AutoGLM](../agents/autoglm.md)、[元宝](../agents/yuanbao.md)、[Today](../agents/today-ai.md) —— 在[个人 agent](../comparisons/personal-agents.md)里用它们自己的格子打分，维度适合消费级产品（跑腿、成品、你的设备、审批控制），厂商没写的一律打 **?**。硬塞进这张表，就得去猜闭源产品从不公开的部署和编排两列。
- **模型** —— [Fable 5.2](../agents/claude-fable-5.md)、[Opus 5](../agents/claude-opus-5.md)、[GPT-6 Astra](../agents/gpt-6-astra.md)、[GPT-5.5](../agents/gpt-5.5.md)、[Kimi K3](../agents/kimi-k3.md)、[GLM-5.3](../agents/glm-5.md)、[DeepSeek V4](../agents/deepseek-v4.md)、[Qwen3-Coder](../agents/qwen3-coder.md)。这里的每一列都是 agent *产品*的属性——审批闸、调度、交互面、部署控制。模型一个都不具备。比较模型请去[基准与计费](../comparisons/benchmarks-and-billing.md)。
- **[Superpowers](../agents/superpowers.md)** —— 一个跑在*别的* agent 内部的 skills 框架，自己没有循环。它的能力取决于你把它挂在哪个 agent 上，所以给它一行，量的是宿主而不是它本身。
- **[ECC](../agents/ecc.md)** —— 和 Superpowers 一样是跑在宿主 agent *内部*的插件（Claude Code 优先；Codex、Qoder 原生；其余为 beta 或实验性）。它的 hooks、记忆库和 subagent 都是真的，但能做到什么取决于宿主，且按它自己的支持表逐个 harness 不同，所以一行分数衡量的是宿主而不是 ECC。
- **[gstack](../agents/gstack.md)** —— 和 Superpowers、ECC 一样，是跑在宿主 agent *内部*的 skill 加 hook。它的拦截和约定 hook 只在 Claude Code 和 Codex CLI 上真正拦截，在其他宿主上只是提示，所以一行分数衡量的是宿主而不是 gstack。
- **[BabyAGI](../agents/babyagi.md)** —— 它留在本地图里是作为历史与教学条目；它自己的 profile 就写着它不是生产工具，而它的能力表打的是"历史影响力"和"教育价值"而不是能力。在本矩阵里给它一行，会暗示它是一个活的候选项——那是错误信号。

如果一个项目已有 profile 且不属于以上任何一类，那么缺一行就是待办，不是决定。

## 用它做选型

1. **圈出对你的工作流必需的列**——不是那些听起来不错的。
2. 只保留在这些列上打 **●** 的行。你需要 ● 的地方却只有 ◐ 或 ○，就是那些项目日后悄悄让你失望的地方。
3. 对幸存者，翻到账本的另一侧：[基准与计费](../comparisons/benchmarks-and-billing.md) 看编码能力和计费方式，profile 自己的"使用成本"一节看每项强项背后的运维负担。

完整路线视图见 [agents/](../agents/README.md)；随时间的热度见 [rankings/](../rankings/README.md)。
