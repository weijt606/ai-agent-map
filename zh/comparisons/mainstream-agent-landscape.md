# 主流 Agent 选型矩阵

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](mainstream-agent-landscape.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/mainstream-agent-landscape.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这不是排行榜，而是一张能快速缩小候选集的横向表。

每一行只回答一件事：它更适合拿来解决什么问题。

这张表没有收进每一个 profile。有几条路线另有专门的对比页，就留在那边：9 月以来补进的终端编码 CLI，比如 [OpenCode](../agents/opencode.md)、[Gemini CLI](../agents/gemini-cli.md)、[Qwen Code](../agents/qwen-code.md) 和 [Google Antigravity](../agents/antigravity.md) 的 CLI，见[终端编码 CLI 对比](coding-cli-agents.md)；[Pi](../agents/pi.md)、[TrueForge](../agents/trueforge.md) 和几个元 harness 见 [agent harness 框架对比](agent-harness-frameworks.md)；消费级个人 agent 见[个人 agent 对比](personal-agents.md)；[Langfuse](../agents/langfuse.md) 见[观测与评估](observability-and-evals.md)。skills 框架、较新的编排层（[Ruflo](../agents/ruflo.md)、[Orca](../agents/orca.md)、[Paperclip](../agents/paperclip.md)、[Paradev](../agents/paradev.md)、[Alma](../agents/alma.md)）以及其余项目，按路线列在 [agents 目录](../agents/README.md)里。

## 一页式横向对比

| 项目 | 路线 | 运行位置 | 操作节奏 | 最适合 | 主要负担 |
| --- | --- | --- | --- | --- | --- |
| [Aider](../agents/aider.md) | 终端优先结对编程 agent | 本地终端和仓库 | 高频交互、git 中心 | 想在本地仓库里带着 diff 和模型选择写代码 | 2026 年 5 月起没有新提交；API 和模型要自己配 |
| [Claude Code](../agents/claude-code.md) | 本地协作型 coding agent | 终端、IDE、桌面、Web | 高频交互 | 想边做边和 agent 配合写代码 | 不适合完全脱离人的后台执行 |
| [Claude Managed Agents](../agents/claude-managed-agents.md) | 管理式自动化路径 | Anthropic 管理式 / 云端执行 | 后台、定时、程序化 | 想把 Claude 跑成后台工作流 | 官方公开边界分散在多个概念里 |
| [Codex](../agents/codex.md) | 云端委派型 coding agent | 云端隔离环境 + CLI / IDE | 异步委派 | 想丢任务、等结果、看日志和测试证据 | 本地即时协作感弱一些 |
| [Kimi Code](../agents/kimi-code.md) | 厂商官方终端 coding CLI | 本地终端、ACP 编辑器、VS Code | 高交互 | Kimi 原生的编码循环，IDE/ACP 触达强 | 正从旧版 kimi-cli 迁移中 |
| [MiMoCode](../agents/mimocode.md) | 带文件记忆的终端 coding CLI | 本地终端 | 高交互、长程 | 单仓库的长期工作，记忆能看也能改 | 2026-06-10 才上线，变化很快；主分支从 2026-12-26 起默认关闭记忆 |
| [CodeWhale](../agents/codewhale.md) | provider 中立的终端 coding agent（起步时只支持 DeepSeek） | 本地终端（Rust TUI） | 高交互 | 在 40 多条 provider 路线或本地模型上跑 Claude Code 循环，默认 DeepSeek | 社区项目；循环质量跟着你接进去的模型走 |
| [DeepSeek Harness](../agents/deepseek-harness.md) | 插件组合式 agent harness | Web UI、headless、JSON-RPC SDK、ACP server | 组合并打补丁，而不是 fork | 想替换循环里某一个零件、又不想拥有全部的团队 | developer preview；明说会有破坏兼容性的变更 |
| [ZCode](../agents/zcode.md) | 桌面 agentic 开发环境 | macOS / Windows / Linux 桌面 + IM 远程操控 | 长周期目标，远程查看进度 | GLM 优先、想要任务面而非编辑器的团队 | 自 2026-09-20 起源码以 Apache-2.0 开放（本表此前写作闭源）；最深的能力绑在智谱自家模型上 |
| [WorkBuddy](../agents/workbuddy.md) | 桌面办公 agent | 桌面、网页、微信小程序、企业入口 | 交付一份可验收的办公成品 | 中国企业协作栈里的非工程工作 | 闭源，且带授权访问本地文件 |
| [Kimi Work](../agents/kimi-work.md) | 桌面知识工作 agent | macOS / Windows 桌面 + 浏览器扩展 | 落在本地文件与实时网页上的常驻自动化 | 重复发生的"调研到交付物"工作 | 驱动你已登录的浏览器；闭源 |
| [GPT-6 Astra](../agents/gpt-6-astra.md) | 前沿 agentic 模型 | ChatGPT、Codex、API | OpenAI 当前天花板，2026-09-03 | 想要最强 OpenAI 模型、且能接受其边界的 agent builder | 公开版本会拒绝一部分网安能力 |
| [Claude Fable 5.2](../agents/claude-fable-5.md) | 前沿 agentic 模型 | Claude Code、Claude.ai、API | Anthropic 当前天花板，2026-11-09 | 最难任务值得按量使用前沿模型的团队 | 按额度计费 |
| [Claude Opus 5](../agents/claude-opus-5.md) | 前沿 agentic 模型（上一任默认档） | Claude Code、Claude.ai、Claude Cowork、API | 9 月 22 日之前是 Claude Code 的默认 Opus，此后由 Opus 5.5 接替（12 月 21 日起多数方案的默认是 Opus 5.6 和 Sonnet 5.6） | 想用一个模型把 agent 跑一整天、不盯额度表的人 | 网安上落后于 Mythos；完全闭源 |
| [Kimi K3](../agents/kimi-k3.md) | 开放权重 agentic 模型 | 自托管，或月之暗面自家入口 | 在自己手里的权重上拿到前沿能力 | 需要上限但不想路径上有闭源厂商的团队 | 2.8T 参数是集群；自定义许可 |
| [GLM-5.3](../agents/glm-5.md) | 开放权重 agentic 模型 | 自托管、Z.ai API、ZCode | 在自己托管的权重上跑编码 agent | 做长周期编码，能接受自定义许可（或选 MIT 的 5.3-Flash） | 厂商自测 benchmark；不设闸的网安能力要你自己定政策 |
| [DeepSeek V4](../agents/deepseek-v4.md) | 开放权重 agentic 模型 | 自托管、DeepSeek API | 前沿规模上的宽松许可 | 有 MIT 硬要求、需要可复现评测 | Pro 是 1.6T 参数；模型内无视觉 |
| [Qwen3-Coder](../agents/qwen3-coder.md) | 开放权重 agentic 模型 | 自托管；Qwen Code、Cline、Claude Code | 塞进你已有的硬件 | 本地或隔离网部署 | 不是开放档的上限 |
| [GPT-5.5](../agents/gpt-5.5.md) | 前沿 agentic 模型（参照） | API、用 API key 登录的 Codex、GitHub Copilot | 2026 春季参照点 | 想理清 OpenAI 模型血统的读者 | 2026-10-14 起从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）；作血统参照保留，不建议用于新项目 |
| [oh-my-claudecode](../agents/oh-my-claudecode.md) | 工作流 / orchestration layer | Claude Code 插件、终端、tmux | session 内驱动 + 编排侧流程 | 已经在用 Claude Code，想补上 skills、teams 和更强运行控制 | 前提是你本来就接受 Claude Code 这层基础表面 |
| [oh-my-codex](../agents/oh-my-codex.md) | 工作流 / orchestration layer | Codex CLI、本地终端、tmux | 本地工作流标准化 | 已经在用 Codex，想补上 teams、hooks 和持久会话状态 | 流程会更厚，而且最好跑在 macOS / Linux + tmux |
| [Grok Build 桌面版（原 Cursor）](../agents/cursor.md) | AI 编辑器 / agent 平台 | 编辑器、cloud、web、mobile；CLI 需另外安装 | 编辑器中心，可延伸后台委派 | 想把编码和委派收进一个打磨完整的表面 | 产品边界很宽，可能超过一些团队真实需要 |
| [GitHub Copilot](../agents/github-copilot.md) | agent 平台 | VS Code、本地 CLI、cloud、GitHub | 本地到云端切换 | 已经工作在 VS Code / GitHub 生态里 | 最佳体验更依赖生态绑定 |
| [Cline](../agents/cline.md) | 可设置批准的编辑器 coding agent | 编辑器、本地终端 | 按操作类型设置批准 | 想自己决定哪些操作要等批准的人 | 默认改文件前不询问，要先设置 |
| [CoStrict](../agents/costrict.md) | 企业 review-first coding agent | VS Code、JetBrains、CLI、私有化部署 | 标准化流程 + 评审关卡 | 需要可审计 AI 编码、代码评审、本地隔离的企业 | 严格流程对单人/快速迭代是负担 |
| [Devin Desktop](../agents/windsurf.md) | AI 原生 IDE | 专用编辑器和本地环境 | 编辑器中心、顺滑 in-flow | 想在一个应用里写代码、并行跑本地 agent、跟进 Devin 云端会话（原 Windsurf） | 闭源，有用量限制，扩展默认来自 Open VSX |
| [OpenHands](../agents/openhands.md) | 自托管 agent 控制台 | 自托管、cloud、enterprise | 灵活切换 | 想用一个界面管理多个 coding agent、并做自动化的人 | 后端要自己跑，隔离方式要自己定 |
| [Devin](../agents/devin.md) | 托管执行器 | 托管云产品 | 委派后 review | 想直接把 issue 交给 agent 跑 | 自定义和自托管空间更小 |
| [Jules](../agents/jules.md) | 托管云端 coding agent | Google 托管云端 | 异步委派 | 只剩老用户导出数据 | 2026 年 12 月 31 日关闭 |
| [AI Edge Gallery](../agents/ai-edge-gallery.md) | 端侧 assistant 沙盒 | 移动设备 | 本地试验型 | 想要私有本地模型、mobile actions 和 edge-agent skills | 不是 coding-first agent，也不是通用 orchestration 平台 |
| [Goose](../agents/goose.md) | 可扩展本地 agent | desktop、CLI、API、本机 | 本地优先、可扩展 | 想要开源本地 agent，加上 extensions、MCP 和共享配置 | 产品边界不只在 coding 上 |
| [Hermes Agent](../agents/hermes-agent.md) | 自托管多 agent 环境 | CLI + gateway | 长期经营型 | 想要 memory、skills、delegation 和消息渠道 | 需要持续整理权限与环境 |
| [Mercury Agent](../agents/mercury-agent.md) | 权限硬化多通道 agent | 自托管服务；桌面、终端、网页和聊天应用 | 常驻 + 显式审批 | 想要长期常驻、严格审批、有 token 预算和持久记忆的个人或团队 | 你自己负责 daemon、权限策略和通道表面 |
| [OpenClaw](../agents/openclaw.md) | runtime / gateway | 本地优先 self-hosted | 常驻运行型 | 需要渠道、设备、工具和 runtime 控制面 | 对纯 coding 工作偏重 |
| [LangChain](../agents/langchain.md) | 高层框架 | 开源库 | 快速搭建型 | 想快速做自定义 agent 原型 | 精细状态控制不如更底层框架 |
| [LangGraph](../agents/langgraph.md) | 底层 orchestration 框架 | 开源库 | 平台建设型 | 需要持久化、有状态、可恢复 workflow | 设计和运维成本最高 |
| [Continue](../agents/continue.md) | 开源编辑器 AI 扩展，已停止维护 | VS Code、JetBrains、CLI | 编辑器中心、自选模型 | 已经在用它的人 | 不会再更新：已被 Cursor 收购，仓库只读 |
| [AutoGPT](../agents/autogpt.md) | 自主 agent 平台 | 云平台或自托管 Docker | 自主循环执行 | 可视化 agent 搭建，带市场和多模型支持 | 可靠性仍在追赶；自主循环 token 消耗很快 |
| [CrewAI](../agents/crewai.md) | 多 agent 编排框架 | 本地或 CrewAI Cloud | 角色型 crew 协作 | 按角色分工快速搭多 agent 原型 | 每多一个 agent，token 花费就更高；固定步骤顺序要用 Flows |
| [LlamaIndex](../agents/llamaindex.md) | 数据优先 RAG 与 agent 框架 | 本地或 LlamaCloud | 数据摄取和检索优先 | 需要 agent 基于文档、数据库和 API 推理的应用 | 不是通用 agent 编排器 |
| [n8n](../agents/n8n.md) | 可视化工作流自动化 | 自托管或 n8n Cloud | 事件驱动工作流 | 带 400+ 真实集成的 AI agent 工作流和可视化构建 | Fair-code license，不是纯 OSI 开源 |
| [Letta (MemGPT)](../agents/memgpt.md) | 有状态 agent harness | 终端、网页和聊天应用；本地或 Letta Cloud | 长期运行、有状态 | 需要跨会话记忆和不断学习的 agent | 记忆管理会增加额外 LLM 调用；会替换你现有的 agent 栈 |
| [Agent Zero](../agents/agent-zero.md) | 自主 agent 框架 | 自托管 Docker | 自主执行，自带 Linux 工作环境 | 想让 agent 有一台自己的电脑的开发者 | 无企业支持，无托管选项 |
| [BabyAGI](../agents/babyagi.md) | 实验性自主 agent | 本地 Python | 实验 | 研究自主 agent 设计模式 | 非生产用——仅供教学 |
| [Julep](../agents/julep.md) | 持久化 agent 框架 | 自己运行（本地、Temporal 或 DBOS） | Python 代码写流程 | 重视审批和审计、能接受候选版本的 Python 团队 | 候选版本，2026 年 7 月起没有新提交 |
| [Haystack](../agents/haystack.md) | RAG 和 agent 框架 | 本地 Python 或 deepset Enterprise | 生产 pipeline | 想要显式 pipeline 控制的生产 RAG | 生态比 LangChain 小 |
| [Semantic Kernel](../agents/semantic-kernel.md) | 企业级 AI 编排 SDK | .NET、Python、Java | 插件驱动编排 | 已有的 Semantic Kernel 应用 | 已由 Microsoft Agent Framework 接替 |
| [DSPy](../agents/dspy.md) | Prompt 优化框架 | 本地 Python | 编译器驱动优化 | 想在规模化场景下用算法优化 prompt | 学习曲线陡，工具链偏研究级 |
| [Open Interpreter](../agents/open-interpreter.md) | 终端编码 agent | 本机终端，或支持 ACP 的编辑器 | 可切换 harness 的终端循环 | 想用低成本模型和开放模型写代码的开发者 | 已不是早先那个 Python 工具；旧教程不适用 |
| [LiteLLM](../agents/litellm.md) | LLM API 网关 | 自托管代理 | 基础设施层 | 同时用多家 LLM provider、需要统一访问的团队 | 自托管基础设施开销，高负载下延迟 |
| [Claude Code Router](../agents/claude-code-router.md) | 面向编码 agent 的本地模型网关 | 桌面应用、npm CLI 或 Docker | 基础设施层 | 想让 Claude Code、Codex 等 agent 接自选服务商和模型、并要降级兜底的开发者 | 会改写请求；可选的 MITM 代理和 cookie 导入；主要靠一位维护者 |
| [CC Switch](../agents/cc-switch.md) | 编码 CLI 的供应商切换器和本地路由 | 本地桌面应用（Tauri） | 配置管理，可选本地代理 | 同时把几个编码 CLI 接到多家供应商或中转的开发者 | 会改写各 agent 的配置文件；不是团队网关；供应商列表里赞助商很多 |
| [Pydantic AI](../agents/pydantic-ai.md) | 类型安全 agent 框架 | 本地 Python | 类型驱动开发 | 想要类型安全和结构化输出的 Python 团队 | 生态比 LangChain 小 |
| [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | agent 开发库 | 你的 Python 或 TypeScript 应用 | agent 之间交接，流程用代码写 | 已经在用 OpenAI 模型的团队 | 仍是 0.x 版；运行记录默认发给 OpenAI |
| [Google ADK](../agents/google-adk.md) | agent 开发框架 | Google Cloud 或自己的容器 | 图形工作流，协调者带子 agent | 用 Google Cloud 的团队，或后端用 Java、Go、Kotlin | 托管的记忆服务在 Google Cloud 上；各语言功能不一样 |
| [Mastra](../agents/mastra.md) | agent 开发框架 | 你的 TypeScript 应用或独立服务器 | 工作流加带记忆的 agent | TypeScript 网页产品 | 默认上报使用数据；权限管理需要商业许可 |
| [Flowise](../agents/flowise.md) | 可视化 LLM 应用构建器 | 自托管 | 拖拽可视化 | 已有部署、愿意自己维护分支的团队 | 2026 年 8 月已停止维护；复杂流程在规模化时变脆弱 |
| [RocketRide](../agents/rocketride.md) | 流水线和 agent 引擎 | 本地引擎、自己的服务器或 RocketRide Cloud | 由应用调用或定时运行的流水线 | 想把文档处理、检索和 agent 放进同一个服务的开发者 | 要多运行一个引擎；不能暂停等人，停止后不能接着跑 |
| [Automagik Genie](../agents/froge-code.md) | review-first 工作流 | 在 Claude Code 或 Codex 里 | 规划、编写、评审，再由人合并 | 值得先规划、再独立评审的改动 | 每次改动都多花步骤、时间和 token |
| [OpenHuman](../agents/openhuman.md) | 连接很多应用的个人助手 | 桌面、终端或服务器；默认用托管服务 | 常驻 | 想让一个助手连上邮件、日历、笔记和聊天的人 | 早期 beta；默认托管记忆、关闭审批 |
| [CodeGraph](../agents/codegraph.md) | Agent 上下文基础设施 | 本地 MCP server + SQLite | 一次索引 + 文件实时 watch | 给 Claude Code、Cursor、Codex CLI、opencode、Hermes Agent 做代码问答 | 多了一层索引；只在中到大仓库回本 |
| [Graft](../agents/graft.md) | Agent 上下文基础设施 | 互链的 markdown 文件 + 可选 MCP；Claude Code 里的 `/inbox` 和会话共享 | 每次查询先核对改过的文件 | 给多种编码 agent 用的可读代码上下文，并把决定留给以后的会话 | 0.x，变化很快；代码地图不进 git，每个同事各自重建 |
| [CLI-Anything](../agents/cli-anything.md) | Agent-native 软件桥接 | 生成 Click PyPI CLI 的 pipeline | 一次生成、持续维护 | 让 agent 驱动那些没有 API 的软件（Blender、GIMP、LibreOffice 等） | 上游应用演进后生成的 CLI 需要重新验证 |
| [jcode](../agents/jcode.md) | 性能优先的 coding harness | 本地终端（Rust） | 多会话、自己掌控循环 | 用自己的模型账号并行跑很多会话 | 变化快；没有内置沙箱；记忆召回要用远程服务 |
| [SWE-agent](../agents/swe-agent.md) | 研究级 SWE harness | 本地 Python | single-YAML 实验循环 | 复现已发表的 SWE-agent 结果；CTF 只支持 v0.7 | 已被 mini-swe-agent 取代 |
| [mini-swe-agent](../agents/mini-swe-agent.md) | 极简 SWE harness | 本地 Python | fork-and-modify | 一次看完整个 agent loop、改任何想改的部分 | 故意做得很轻——工具、UI 和可运维性自己补 |
| [OpenHarness](../agents/openharness.md) | 生产形态开源 harness | 本地 CLI / TUI | 按子系统逐个可审计 | 自托管一个带权限、skills、MCP 的生产级 harness | 比 mini-swe-agent 重；价值取决于你是否真的用上更宽的功能 |
| [Grok Build 终端版](../agents/grok-build.md) | 厂商官方终端 coding agent | 本地终端、headless CI、ACP 编辑器、cloud send | 高交互，可以交接给云端 agent | 在用 Grok 模型，想用一个命令覆盖终端、CI 和编辑器的人 | 公开源码不含 2.x 版；内置哪些其他厂商的模型取决于套餐 |
| [QM](../agents/qm.md) | 多人协作 agent harness | Slack、web 应用，自托管（Docker、Render、Fly 或 AWS） | 一套部署；按人、按房间各一个隔离作用域 | 想让全公司共用一个 agent、但不共用状态的团队 | 2026 年 7 月下旬才公开；是一套真要运维的部署，而且功能建议要提 issue，不收 pull request |
| [Omnigent](../agents/omnigent.md) | 跨其它 harness 的元 harness | 终端、浏览器、手机、macOS 应用、九家云沙箱供应商 | 在一个会话里混用多个 harness | 本来就在跑多个 harness、想要统一策略的开发者 | 自标 alpha；前置依赖链横跨三个语言生态 |
| [Open Code Review](../agents/open-code-review.md) | 专职代码评审 agent | CLI、四套 CI 系统、Claude Code / Codex / Cursor / OpenCode 插件 | 准确率优先的评审；只留评论，从不动手 | 想在 CI 里用零头的 token 拿到可复现、行级精确评审的团队 | 召回被刻意压得比通用 agent 低，而支撑这个说法的 benchmark 是厂商自跑的 |

## 怎么读这张表

1. 先看“路线”，确定你是本地协作、云端委派、review-first 还是自建平台。
2. 再看“运行位置”，排掉明显不符合你环境边界的项目。
3. 最后看“主要负担”，这往往比功能表更能决定是否适合你。

## 读表时别混淆三件事

- framework 不等于成品 agent。
- 支持某个能力，不等于在那个能力上最强。
- 操作负担也是产品的一部分。