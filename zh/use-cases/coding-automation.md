# 如何选择用于代码自动化的 Agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](coding-automation.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../use-cases/coding-automation.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**没有对所有人都最好的编码 agent，最适合你工作方式的，才是对你最好的**。下表为六种常见情况各给一个起点，并写明理由和代价。

## 哪个适合你

| 你的情况 | 先看 | 理由 | 代价 | 也可以比较 |
| --- | --- | --- | --- | --- |
| 在终端里一起改代码 | [Claude Code](../agents/claude-code.md) | 直接在你的本地仓库里工作，终端和 IDE 都能用 | 不开源；围绕 Claude 模型；新版本启动时默认由分类器而不是你来审查操作，想逐项确认要切到 Manual 模式 | [Codex CLI](../agents/codex.md)、[OpenCode](../agents/opencode.md) |
| 要开源，还要自选模型 | [OpenCode](../agents/opencode.md) | MIT 许可证，不绑定模型厂商 | 模型要自己选、自己配置；它的 README 仍把桌面版标为测试版 | [Pi](../agents/pi.md)、[Goose](../agents/goose.md) |
| 把明确的任务派出去，过后再检查 | [Codex](../agents/codex.md) | 留下日志和测试结果供你检查 | 除 CLI 外不开源；云端任务不适合离线或严格自托管 | [GitHub Copilot](../agents/github-copilot.md)、[Devin](../agents/devin.md)，两者同样把任务交到云端 |
| 从搭环境到验证都交出去 | [Devin](../agents/devin.md) | 由厂商托管，从搭环境到验证一条流程做完 | 不开源；云端 agent 不能自托管；目标不清楚时不合适；结果仍要你审查 | [Codex](../agents/codex.md)、[OpenHands](../agents/openhands.md)（可自托管） |
| 主要在编辑器里工作 | [Grok Build 桌面版（原 Cursor）](../agents/cursor.md) | 本地编辑、云端 agent 和代码审查在一个产品里 | 不开源；云端 agent 和它的代码审查需要 Premium 及以上，或旧的付费套餐；即使用自己的 API key，请求也会经过它的服务器 | [Devin Desktop](../agents/windsurf.md)、[GitHub Copilot](../agents/github-copilot.md) |
| 重要操作都要先批准 | [Cline](../agents/cline.md) | 开源；读取、编辑、命令、浏览器和 MCP 可以分别设置要不要批准 | 要先设置：按扩展的代码，默认跑命令会问你，改文件不会；CLI 默认全部自动批准。2026 年 12 月被 Replit 收购，已停止注册新的 Cline 账号，要用自己的模型 key 或本地模型 | [Claude Code](../agents/claude-code.md) 的 Manual 模式、[Goose](../agents/goose.md) 的 Manual Approval 模式，两者同样要自己打开 |

这些起点是编辑判断：对应产品的档案写明它适合这种情况，其他产品也可能同样适合你。这不是排名，我们也没有把这些产品放在一起实测。如果还没想好需要哪一类 agent，先看[哪个 AI agent 最好？](which-ai-agent-is-best.md)

## 先看结论

| 你的真实需求 | 先看哪个 |
| --- | --- |
| 我要在本地终端或 IDE 里高频协作 | [Claude Code](../agents/claude-code.md) |
| 我要终端优先、模型自由选择的开源 agent | [OpenCode](../agents/opencode.md) |
| 我要厂商官方、Kimi 原生的终端编码循环 | [Kimi Code](../agents/kimi-code.md) |
| 我要终端写代码，并把项目记忆存成能看懂的文件 | [MiMoCode](../agents/mimocode.md) |
| 我要在 DeepSeek / MiMo 模型上跑 Claude Code 循环 | [CodeWhale](../agents/codewhale.md) |
| 我要一个快、provider 中立、能并行跑很多会话的终端 harness | [jcode](../agents/jcode.md) |
| 我要把各厂商终端编码 CLI 摆一起对比 | [终端编码 CLI agent](../comparisons/coding-cli-agents.md) |
| 我要对比自己掌控循环的 harness 框架 | [agent harness 框架](../comparisons/agent-harness-frameworks.md) |
| 我要把明确任务异步丢到云端跑 | [Codex](../agents/codex.md) |
| 我要当前最强的 OpenAI agentic coding 模型 | [GPT-6 Astra](../agents/gpt-6-astra.md) |
| 我要最强的 Claude 模型，做那些值得按量计费的任务 | [Claude Fable 5.2](../agents/claude-fable-5.md) |
| 我要一个 Claude 模型把 agent 跑一整天、不用盯额度（Claude Code 多数方案的默认 Opus 自 12 月 21 日起是 Opus 5.6，Opus 5 是 9 月 22 日之前的默认） | [Claude Opus 5](../agents/claude-opus-5.md) |
| 我已经在用 Claude Code，只是想补强 teams、skills 和 orchestration | [oh-my-claudecode](../agents/oh-my-claudecode.md) |
| 我已经在用 Codex CLI，只是想补上 teams、hooks 和持久 workflow state | [oh-my-codex](../agents/oh-my-codex.md) |
| 我要 Anthropic 的后台 / 定时 / 管理式路径 | [Claude Managed Agents](../agents/claude-managed-agents.md) |
| 我要一个覆盖本地编码、后台 agent 和集成的 AI 编辑器 | [Grok Build 桌面版（原 Cursor）](../agents/cursor.md) |
| 我要一个专用 AI 编辑器，还能跑本地和云端 agent（原 Windsurf） | [Devin Desktop](../agents/windsurf.md) |
| 我要在编辑器里按操作类型设置批准 | [Cline](../agents/cline.md) |
| 我要企业标准化 AI 编码，带评审和私有化部署 | [CoStrict](../agents/costrict.md) |
| 我要 CI 里可复现、行级精确的代码评审，又不想付通用 agent 的 token 账 | [Open Code Review](../agents/open-code-review.md) |
| 我要把好几个 harness 收到同一套审批和花费策略下 | [Omnigent](../agents/omnigent.md) |
| 我要 VS Code + GitHub 里本地和云端切换 | [GitHub Copilot](../agents/github-copilot.md) |
| 我要用一个自托管界面管理多个 coding agent | [OpenHands](../agents/openhands.md) |
| 我要把明确 issue 直接交给 agent 执行 | [Devin](../agents/devin.md) |
| 我要在 Claude Code 或 Codex 里先规划、再独立评审 | [Automagik Genie](../agents/froge-code.md) |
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
| 本地协作型 | [Claude Code](../agents/claude-code.md), [Aider](../agents/aider.md), [Kimi Code](../agents/kimi-code.md), [MiMoCode](../agents/mimocode.md), [CodeWhale](../agents/codewhale.md), [OpenCode](../agents/opencode.md), [Gemini CLI](../agents/gemini-cli.md) / [Google Antigravity](../agents/antigravity.md), [Qwen Code](../agents/qwen-code.md), [CodeBuddy](../agents/codebuddy.md), [Grok Build 终端版](../agents/grok-build.md), [ZCode](../agents/zcode.md) | 边聊边做，节奏快，操作感强 |
| 底层 agent 之上的工作流层 | [oh-my-claudecode](../agents/oh-my-claudecode.md), [oh-my-codex](../agents/oh-my-codex.md), [Ruflo](../agents/ruflo.md), [Orca](../agents/orca.md), [Paperclip](../agents/paperclip.md) | 保留 Claude Code 或 Codex 作为执行引擎，再往上叠可复用 orchestration（Orca 和 Paperclip 同时调度多个不同的 agent） |
| 编辑器中心工作流 | [Grok Build 桌面版（原 Cursor）](../agents/cursor.md), [Devin Desktop](../agents/windsurf.md), [Google Antigravity](../agents/antigravity.md) | 编辑器本身就是选型的一部分 |
| 云端委派型 | [Codex](../agents/codex.md), [Devin](../agents/devin.md) | 先交任务，再回来 review |
| 管理式后台路径 | [Claude Managed Agents](../agents/claude-managed-agents.md) | 更偏定时、后台、程序化 Anthropic 工作流 |
| review-first 自动化 | [Cline](../agents/cline.md), [GitHub Copilot](../agents/github-copilot.md), [Automagik Genie](../agents/froge-code.md), [CoStrict](../agents/costrict.md), [Open Code Review](../agents/open-code-review.md) | 让 agent 很强，但把合并和节奏留给人（Open Code Review 是纯评审那一端——只留评论，从不落改动） |
| 自己掌控循环的 harness | [Pi](../agents/pi.md), [jcode](../agents/jcode.md), [DeepSeek Harness](../agents/deepseek-harness.md), [OpenHands](../agents/openhands.md), [mini-swe-agent](../agents/mini-swe-agent.md), [OpenHarness](../agents/openharness.md) | 把厂商成品挡在外面——你拥有循环、工具和权限（见 [harness 框架对比](../comparisons/agent-harness-frameworks.md)） |
| 跨多个循环的元 harness | [Omnigent](../agents/omnigent.md) | 你本来就在跑不止一个 harness，想要一个统一管审批、花费、沙箱和会话连续性的地方 |
| 自建 / 自托管 | [OpenHands](../agents/openhands.md), [Goose](../agents/goose.md), [Hermes Agent](../agents/hermes-agent.md), [LangChain](../agents/langchain.md), [LangGraph](../agents/langgraph.md) | 灵活，但要自己承担环境和运维 |

## 在工作台里盯着改，还是等 PR 送上门？

现在好几种工具都能并行跑多个编码 agent，单看这一点选不出来。先问团队想在哪里下指令、在哪里做审查。具体怎么搭、有哪些工具，见[怎样同时运行多个编码 agent](../comparisons/parallel-coding-agents.md)。

| 如果你想…… | 先看 | 先知道这些 |
| --- | --- | --- |
| 看着几个 agent 同时干活，比较各自的 worktree，会话进行中就在 diff 行上留言 | [Orca](../agents/orca.md) | agent 和订阅都要自带，而且得有人守在工作台前。[行内留言会发回给 agent](https://orca.dev/docs/review/annotate-ai-diff) |
| 把一个 GitHub issue 交出去，收回一个 PR | [GitHub Copilot](../agents/github-copilot.md)、[OpenHands](../agents/openhands.md) Cloud | Copilot 靠[把 issue 指派给它](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task)；OpenHands Cloud 靠[加 `openhands` 标签或提及 `@openhands`](https://docs.openhands.dev/openhands/usage/cloud/github-installation)。两者都需要仓库访问权限 |
| 把一个开着的 PR 交给 agent 接手 | [Devin](../agents/devin.md) | 在 PR 里发一条以 [`/devin`](https://docs.devin.ai/integrations/gh) 开头的评论，就会以这个 PR 为上下文开一个会话 |

两条路线的界线并不严格。[Orca Bots](https://orca.dev/bots) 也能从 GitHub、Slack 或 Linear 接任务并交回 PR，但它跑在你自己的电脑或配对的服务器上，机器醒着才会工作。

开发者打算边做边纠正 agent，就选工作台。任务能写清楚、审查的人只需要判断结果，就走 issue 路线。issue 写得含糊，收回来的 PR 往往得重做。

以上于 2026-12-23 对照厂商文档核对。

## 关键取舍

| 项目 | 最值得看的优点 | 最需要接受的负担 |
| --- | --- | --- |
| Claude Code | 本地 loop 很顺，MCP、instructions、subagents 组合完整 | 权限、环境和节奏还是你自己管 |
| Aider | 终端里的 AI 结对编程依然贴着 git 走 | 2026 年 5 月起没有新提交；模型配置也要自己管 |
| Claude Managed Agents | 更适合后台、定时和程序化运行 | 官方公开边界不是单一产品页 |
| Codex | 云端隔离、日志和测试证据很清楚 | 更偏异步，不如编辑器内 agent 即时 |
| GPT-6 Astra | OpenAI 当前天花板；agentic 执行、计算机与浏览器操作 | 公开版本会拒绝一部分网安能力 |
| Claude Fable 5.1 | SWE-bench Pro 81.2 | 按额度计费而非订阅内含 |
| Claude Opus 5 | 1M 上下文既是默认也是上限；9 月 22 日之前是 Claude Code 的默认 Opus（12 月 21 日起多数方案是 Opus 5.6） | 网安上落后于 Mythos；完全闭源 |
| GPT-5.5 | 2026 年 4 月发布时 agentic coding benchmark 最高、百万 token 上下文 | 2026-10-14 起从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）；作血统参照保留 |
| oh-my-claudecode | 给 Claude Code 补上 teams、可复用 skills 和更强运行控制 | 你会多背一层工作流，而且仍然依赖 Claude Code |
| oh-my-codex | 给 Codex 带来更清晰的 clarify-plan-execute operating model | 配置更多、流程更重，而且最佳路径通常离不开 tmux |
| Grok Build 桌面版（原 Cursor） | 一个打磨完整的表面把编辑、委派、集成都串起来 | 产品边界更宽，而且闭源属性很明确 |
| GitHub Copilot | 本地、CLI、cloud 都能串起来 | 最佳体验更依赖 VS Code / GitHub |
| Cline | 编辑器内工作，可按操作类型设置批准 | 默认改文件前不询问；2026 年 12 月起归 Replit |
| Devin Desktop（原 Windsurf） | 编辑器加一个统一列表，管理本地、第三方和 Devin 云端 agent | 闭源，有用量限制，扩展默认来自 Open VSX |
| Continue | 开源，模型自选 | 已停止维护；已被 Cursor 收购 |
| OpenHands | 一个自托管界面管理多个 coding agent，还能做自动化 | 后端要自己跑，默认 npm 安装没有隔离 |
| Devin | 托管式执行很直接 | 自定义和控制边界更少 |
| Goose | 开源本地 agent，加 extensions、MCP 和共享配置 | 产品边界比纯 coding 更宽 |
| Automagik Genie | 每个任务单独 worktree、独立评审、由人合并 | 每次改动都多花步骤、时间和 token |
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