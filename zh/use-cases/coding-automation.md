# 如何选择用于代码自动化的 Agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](coding-automation.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../use-cases/coding-automation.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这个页面不回答“agent 能不能写代码”。

现在这个问题已经不重要了。真正重要的是：你的代码工作流更适合哪一种 operating model。

## 先看结论

| 你的真实需求 | 先看哪个 |
| --- | --- |
| 我要在本地终端或 IDE 里高频协作 | [Claude Code](../agents/claude-code.md) |
| 我要终端优先、本地写代码，还想保留强 git 节奏 | [Aider](../agents/aider.md) |
| 我要厂商官方、Kimi 原生的终端编码循环 | [Kimi Code](../agents/kimi-code.md) |
| 我要终端写代码，且内置跨会话记忆 | [MiMoCode](../agents/mimocode.md) |
| 我要在 DeepSeek / MiMo 模型上跑 Claude Code 循环 | [CodeWhale](../agents/codewhale.md) |
| 我要一个自己拥有、快、provider 中立、跨多会话带被动记忆的 harness | [jcode](../agents/jcode.md) |
| 我要把各厂商终端编码 CLI 摆一起对比 | [终端编码 CLI agent](../comparisons/coding-cli-agents.md) |
| 我要对比自己掌控循环的 harness 框架 | [agent harness 框架](../comparisons/agent-harness-frameworks.md) |
| 我要把明确任务异步丢到云端跑 | [Codex](../agents/codex.md) |
| 我要当前最强的 OpenAI agentic coding 模型 | [GPT-6 Astra](../agents/gpt-6-astra.md) |
| 我要最强的 Claude 模型，做那些值得按量计费的任务 | [Claude Fable 5.2](../agents/claude-fable-5.md) |
| 我要一个 Claude 模型把 agent 跑一整天、不用盯额度（Claude Code 多数方案的默认 Opus 自 12 月 21 日起是 Opus 5.6，Opus 5 是 9 月 22 日之前的默认） | [Claude Opus 5](../agents/claude-opus-5.md) |
| 我已经在用 Claude Code，只是想补强 teams、skills 和 orchestration | [oh-my-claudecode](../agents/oh-my-claudecode.md) |
| 我已经在用 Codex CLI，只是想补上 teams、hooks 和持久 workflow state | [oh-my-codex](../agents/oh-my-codex.md) |
| 我要 Google 托管、GitHub 连接的云端委派 | [Jules](../agents/jules.md) |
| 我要 Anthropic 的后台 / 定时 / 管理式路径 | [Claude Managed Agents](../agents/claude-managed-agents.md) |
| 我要一个覆盖本地编码、后台 agent 和集成的 AI 编辑器 | [Cursor](../agents/cursor.md) |
| 我要一个专用 AI 编辑器，还能跑本地和云端 agent（原 Windsurf） | [Devin Desktop](../agents/windsurf.md) |
| 我要开源编辑器扩展，模型完全由我自己选 | [Continue](../agents/continue.md) |
| 我要编辑器内强审批、强控制 | [Cline](../agents/cline.md) |
| 我要企业标准化 AI 编码，带评审和私有化部署 | [CoStrict](../agents/costrict.md) |
| 我要 CI 里可复现、行级精确的代码评审，又不想付通用 agent 的 token 账 | [Open Code Review](../agents/open-code-review.md) |
| 我要把好几个 harness 收到同一套审批和花费策略下 | [Omnigent](../agents/omnigent.md)（单个开发者）· [QM](../agents/qm.md)（整个团队） |
| 我要 VS Code + GitHub 里本地和云端切换 | [GitHub Copilot](../agents/github-copilot.md) |
| 我要一个开源、接近 Devin 路线的软件工程 agent | [OpenHands](../agents/openhands.md) |
| 我要把明确 issue 直接交给 agent 执行 | [Devin](../agents/devin.md) |
| 我要 review-first、任务板式、多次尝试对比 | [Froge Code](../agents/froge-code.md) |
| 我要一个开源本地 agent，带 desktop、CLI 和扩展能力 | [Goose](../agents/goose.md) |
| 我要长期自托管，还需要 memory、skills、messaging | [Hermes Agent](../agents/hermes-agent.md) |
| 我要 runtime、渠道、设备和更强控制面 | [OpenClaw](../agents/openclaw.md) |
| 我要快速搭自己的 agent，而不是买现成产品 | [LangChain](../agents/langchain.md) |
| 我要长期运行、有状态、可恢复 workflow | [LangGraph](../agents/langgraph.md) |

## 三步判断

<p align="center">
  <img src="../../assets/decision-zh.svg" alt="决策图：直接用还是自己搭、在哪里运行、想怎么工作，以及对应先看哪些编码 agent。图中项目在代码自动化指南里都有链接" width="100%" />
</p>

1. 先决定你是要“直接用 agent”，还是“自己搭系统”。
2. 再决定它在哪里运行：你的电脑上、厂商的云端（运维最少），还是你自己托管的环境（控制最强）。
3. 最后决定你想怎么工作：在终端或编辑器里一起做、交出去回头验收，还是每处改动都由你批准了才落地。

## 最常见的路线

| 路线 | 代表项目 | 核心感觉 |
| --- | --- | --- |
| 本地协作型 | [Claude Code](../agents/claude-code.md), [Aider](../agents/aider.md), [Kimi Code](../agents/kimi-code.md), [MiMoCode](../agents/mimocode.md), [CodeWhale](../agents/codewhale.md), [OpenCode](../agents/opencode.md), [Gemini CLI](../agents/gemini-cli.md) / [Google Antigravity](../agents/antigravity.md), [Qwen Code](../agents/qwen-code.md), [CodeBuddy](../agents/codebuddy.md), [Grok Build](../agents/grok-build.md), [ZCode](../agents/zcode.md) | 边聊边做，节奏快，操作感强 |
| 底层 agent 之上的工作流层 | [oh-my-claudecode](../agents/oh-my-claudecode.md), [oh-my-codex](../agents/oh-my-codex.md), [Ruflo](../agents/ruflo.md), [Orca](../agents/orca.md), [Paperclip](../agents/paperclip.md) | 保留 Claude Code 或 Codex 作为执行引擎，再往上叠可复用 orchestration（Orca 和 Paperclip 同时调度多个不同的 agent） |
| 编辑器中心工作流 | [Cursor](../agents/cursor.md), [Devin Desktop](../agents/windsurf.md), [Continue](../agents/continue.md), [Google Antigravity](../agents/antigravity.md) | 编辑器本身就是选型的一部分 |
| 云端委派型 | [Codex](../agents/codex.md), [Devin](../agents/devin.md), [Jules](../agents/jules.md) | 先交任务，再回来 review |
| 管理式后台路径 | [Claude Managed Agents](../agents/claude-managed-agents.md) | 更偏定时、后台、程序化 Anthropic 工作流 |
| review-first 自动化 | [Cline](../agents/cline.md), [GitHub Copilot](../agents/github-copilot.md), [Froge Code](../agents/froge-code.md), [CoStrict](../agents/costrict.md), [Open Code Review](../agents/open-code-review.md) | 让 agent 很强，但把合并和节奏留给人（Open Code Review 是纯评审那一端——只留评论，从不落改动） |
| 自己掌控循环的 harness | [Pi](../agents/pi.md), [jcode](../agents/jcode.md), [DeepSeek Harness](../agents/deepseek-harness.md), [OpenHands](../agents/openhands.md), [mini-swe-agent](../agents/mini-swe-agent.md), [OpenHarness](../agents/openharness.md) | 把厂商成品挡在外面——你拥有循环、工具和权限（见 [harness 框架对比](../comparisons/agent-harness-frameworks.md)） |
| 跨多个循环的元 harness | [Omnigent](../agents/omnigent.md), [QM](../agents/qm.md) | 你本来就在跑不止一个 harness，想要一个统一管审批、花费、沙箱和会话连续性的地方 |
| 自建 / 自托管 | [OpenHands](../agents/openhands.md), [Goose](../agents/goose.md), [Hermes Agent](../agents/hermes-agent.md), [LangChain](../agents/langchain.md), [LangGraph](../agents/langgraph.md) | 灵活，但要自己承担环境和运维 |

## 在工作台里盯着改，还是等 PR 送上门？

现在好几种工具都能并行跑多个编码 agent，单看这一点选不出来。先问团队想在哪里下指令、在哪里做审查。

| 如果你想…… | 先看 | 先知道这些 |
| --- | --- | --- |
| 看着几个 agent 同时干活，比较各自的 worktree，会话进行中就在 diff 行上留言 | [Orca](../agents/orca.md) | agent 和订阅都要自带，而且得有人守在工作台前。[行内留言会发回给 agent](https://orca.dev/docs/review/annotate-ai-diff) |
| 把一个 GitHub issue 交出去，收回一个 PR | [Jules](../agents/jules.md)、[GitHub Copilot](../agents/github-copilot.md)、[OpenHands](../agents/openhands.md) Cloud | Jules 靠[加 `jules` 标签](https://jules.google/docs/running-tasks/)启动；Copilot 靠[把 issue 指派给它](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task)；OpenHands Cloud 靠[加 `openhands` 标签或提及 `@openhands`](https://docs.openhands.dev/openhands/usage/cloud/github-installation)。三者都需要仓库访问权限 |
| 把一个开着的 PR 交给 agent 接手 | [Devin](../agents/devin.md) | 在 PR 里发一条以 [`/devin`](https://docs.devin.ai/integrations/gh) 开头的评论，就会以这个 PR 为上下文开一个会话 |

两条路线的界线并不严格。[Orca Bots](https://orca.dev/bots) 也能从 GitHub、Slack 或 Linear 接任务并交回 PR，但它跑在你自己的电脑或配对的服务器上，机器醒着才会工作。

开发者打算边做边纠正 agent，就选工作台。任务能写清楚、审查的人只需要判断结果，就走 issue 路线。issue 写得含糊，收回来的 PR 往往得重做。

以上于 2026-12-23 对照厂商文档核对。

## 关键取舍

| 项目 | 最值得看的优点 | 最需要接受的负担 |
| --- | --- | --- |
| Claude Code | 本地 loop 很顺，MCP、instructions、subagents 组合完整 | 权限、环境和节奏还是你自己管 |
| Aider | 终端里的 AI 结对编程依然贴着 git 走 | 模型配置和终端 ergonomics 还是要自己扛 |
| Claude Managed Agents | 更适合后台、定时和程序化运行 | 官方公开边界不是单一产品页 |
| Codex | 云端隔离、日志和测试证据很清楚 | 更偏异步，不如编辑器内 agent 即时 |
| GPT-6 Astra | OpenAI 当前天花板；agentic 执行、计算机与浏览器操作 | 公开版本会拒绝一部分网安能力 |
| Claude Fable 5.1 | SWE-bench Pro 81.2 | 按额度计费而非订阅内含 |
| Claude Opus 5 | 1M 上下文既是默认也是上限；9 月 22 日之前是 Claude Code 的默认 Opus（12 月 21 日起多数方案是 Opus 5.6） | 网安上落后于 Mythos；完全闭源 |
| GPT-5.5 | 2026 年 4 月发布时 agentic coding benchmark 最高、百万 token 上下文 | 2026-10-14 起从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）；作血统参照保留 |
| oh-my-claudecode | 给 Claude Code 补上 teams、可复用 skills 和更强运行控制 | 你会多背一层工作流，而且仍然依赖 Claude Code |
| oh-my-codex | 给 Codex 带来更清晰的 clarify-plan-execute operating model | 配置更多、流程更重，而且最佳路径通常离不开 tmux |
| Cursor | 一个打磨完整的表面把编辑、委派、集成都串起来 | 产品边界更宽，而且闭源属性很明确 |
| GitHub Copilot | 本地、CLI、cloud 都能串起来 | 最佳体验更依赖 VS Code / GitHub |
| Cline | 编辑器内强能力 + 强审批 | 高频审批会带来摩擦 |
| Devin Desktop（原 Windsurf） | 编辑器加一个统一列表，管理本地、第三方和 Devin 云端 agent | 闭源，有用量限制，扩展默认来自 Open VSX |
| Continue | 开源、模型完全自由、支持团队配置共享 | 模型配置自己管——上手门槛比开箱即用产品高 |
| OpenHands | 开源路线完整，CLI / GUI / cloud 都能走 | 安装、Docker、模型配置成本更高 |
| Devin | 托管式执行很直接 | 自定义和控制边界更少 |
| Jules | GitHub 连接、托管云端执行、PR 回收路径清楚 | cloud-first，而且 API 边界还在演进 |
| Goose | 开源本地 agent，加 extensions、MCP 和共享配置 | 产品边界比纯 coding 更宽 |
| Froge Code | 多尝试、worktree 隔离、人工挑选很清楚 | 流程更重，依赖接入的 provider |
| Hermes Agent | 长期使用的自托管工作环境很完整 | 需要长期整理权限、memory 和 skills |
| OpenClaw | 渠道、设备、runtime 控制面很强 | 对纯 coding 任务往往偏重 |
| LangChain | 自定义 agent 起步快 | 复杂 workflow 最终常常还是要下沉到 LangGraph |
| LangGraph | 持久化、有状态、审批流和恢复能力强 | 工程和运维成本最高 |

## 最容易选错的地方

- 你其实想要现成 agent，却先选了 framework。
- 你其实想要 review-first，却先选了 autonomy-first 执行器。
- 你只是想做代码自动化，却把消息渠道、设备接入、runtime 全一起背上了。
- 你没有先想清楚权限、密钥、代码暴露和测试责任。

## 一个够用的原则

先选能解决当前问题的最小 agent surface。

不要为了“以后可能会用到”，第一天就把 runtime、平台和 orchestration 一次性全装上。