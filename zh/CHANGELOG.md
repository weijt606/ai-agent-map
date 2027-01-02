# 更新日志

[English](../CHANGELOG.md) | [中文](CHANGELOG.md)

记录本仓库的结构性里程碑，新的在前。热度表每周三例行刷新，例行更新见 git 历史和 [agents/README.md](agents/README.md) 的"市场事件"时间线，不在此处逐条记录。

## 2027-01-02 — 营销指南和精选 skill 清单

- 新增指南：[用 agent 做营销与增长](use-cases/marketing-and-growth.md)。覆盖 SEO、内容、广告、应用商店和销售，每一项都写明是 agent、应用、skill 还是官方连接。
- [scripts/skills.json](../scripts/skills.json) 收录 23 个按用途挑选的 skill，写明许可证、是否带脚本，以及安装前要知道什么。网站的 Skills 页读取这份数据。

## 2027-01-01 — 许可证、商标和引文

- [README](README.md#第三方内容与商标) 写明本仓库的 MIT 许可证适用于什么、不包括什么：第三方的名称、商标、logo 和引用的原文不在其中。同时说明本仓库与所介绍的项目没有隶属关系。
- [贡献指南](CONTRIBUTING.md#法律与版权边界)写明贡献按 MIT 许可证发布，以及怎样引用和注明第三方内容。
- 14 份档案在“是否开源”一栏写明许可证名称，并附上链接。
- 5 份档案里最长的 README 或文档引文改为自己的概括。英文版 Today 档案有两处译文标明由本仓库翻译；中文版 DeepSeek Harness 的引文改用项目自己的中文原文。
- 删除两张带厂商 logo 的旧插图，它们没有被任何页面使用。

## 2027-01-01 — 新档案：RocketRide

[RocketRide](agents/rocketride.md) 是一个开源的 AI 流水线和 agent 引擎，带可视化构建器。本图现有 123 份档案。

- 它进入运行时 & 工具这一组和[能力矩阵](capabilities/matrix.md)。
- 推荐来自一个 issue，提交人是它的开发者或为其厂商工作。档案由本图独立写成，依据是文档、安全公告和源代码；没有实际运行。
- 档案写明了一个已在服务器 3.7.0 修复的严重安全问题，以及一个在 4.0 改名、而现有文档已经改用新名字的 key 设置。

## 2026-12-31 — 新指南：哪个 AI agent 最好？

[哪个 AI agent 最好？](use-cases/which-ai-agent-is-best.md)说明为什么榜单回答不了这个问题，并给出五个问题和比较候选的办法。

- [编码指南](use-cases/coding-automation.md)和[个人 agent 对比](comparisons/personal-agents.md)的开头新增常见情况表：先看哪个、理由、代价，以及还可以比较什么。这些是编辑给出的起点，不是排名。
- **核对时更正：** [Continue](agents/continue.md) 已停止维护；据媒体报道，[豆包](agents/doubao.md)的手机助手已于 12 月 14 日停止操作应用。此前两处都写成现状。[Cline](agents/cline.md) 此前写成重要操作都会先问，而它现在的默认设置改文件前不询问。

## 2026-12-30 — 新档案：Alma

[Alma](agents/alma.md) 把你已经在用的编码 agent 显示成电脑和手机上的聊天，也自带一个 agent。本图现有 122 份档案。

- 它进入工作流编排层、[能力矩阵](capabilities/matrix.md)和[同时运行多个编码 agent](comparisons/parallel-coding-agents.md)指南。
- 档案写明哪些操作不会问你，以及 Alma 自己的 agent 在服务器版上默认直接执行。内容来自阅读文档和代码，没有实际运行。

## 2026-12-30 — 个人 agent 页重读

[个人 agent 对比](comparisons/personal-agents.md)按各家自己的页面重读了一遍，相关档案一并更正。改动最大的是 [ChatGPT dots](agents/chatgpt-dots.md)、[Skydive](agents/openai-skydive.md)、[Gemini Task](agents/gemini-task.md) 和 [Claude Duet](agents/claude-duet.md)，逐条见该页的更新记录。

## 2026-12-28 — 20 个 agent 说的“记忆”到底是什么

[20 个 agent 的记忆到底怎么工作](capabilities/memory-records.md)逐个写明存什么、怎么用回来、能不能删，以及读了哪些资料。全部靠读代码和文档，没有实际运行。

- **七个项目的记忆从 ● 改为 ◐：** Agent Zero、LangGraph、MiMoCode、nanobot、OpenHuman、QM 和 Understand Anything。另外 13 个保留 ●。
- **顺带更正的档案。** [Letta](agents/memgpt.md) 按 Letta Code 重写；[QM](agents/qm.md) 现在只跑 Pi，不再列为元 harness；[Graft](agents/graft.md) 已并入 Trail-code；[CowAgent](agents/cowagent.md) 新安装时默认限制写入范围。
- **[证据记录](capabilities/evidence-records.md)：** 不再计划给每个分数都补记录。分数变化或有人提出异议时才写，记忆这一栏由校验脚本检查。
- **重读 [Muse](agents/meta-muse.md)：** 已在欧盟、英国、印度等地开放。对话默认用于训练，可以关闭。
- **个人 agent：** 每份档案都写明适合谁、代价是什么。
- **新档案：[Instinct](agents/instinct.md)**，独立公司做的个人 agent，120 → 121。它也进入[个人 agent 对比](comparisons/personal-agents.md)。

## 2026-12-28 — Cursor 改名为 Grok Build

SpaceX 在 11 月 30 日给 Cursor 改了名。共用新名字的两份档案已重写，推荐它的对比、指南和表格都同时写出新旧两个名字。

- **[Grok Build 桌面版（原 Cursor）](agents/cursor.md)：** 改了什么、哪些套餐包含其他厂商的模型、运行模式、训练设置，以及 10 月的安全事件。
- **[Grok Build 终端版](agents/grok-build.md)：** 改为介绍 2.x 版。原档案没有提到其他厂商的模型和云端交接。公开源码早于 2.x 版。能力评分也已更新。
- **[推荐一个 agent](CONTRIBUTING.md#推荐一个-agent)：** 新增简短表单，项目作者也可以提交。

## 2026-12-28 — 同时运行多个编码 agent

新增指南[怎样同时运行多个编码 agent](comparisons/parallel-coding-agents.md)：git worktree 怎么用，Claude Code 和 Codex 自带了什么，以及 Orca、T3 Code、Paseo、herdr、Paradev 有什么不同，包括哪些默认不问就执行命令。

- **[Paseo](agents/paseo.md)：** 用来启动其他 agent 的工具现在默认开启，档案原先写的是关闭。它启动 Codex 时默认用 Auto-review，不再由你逐个确认。
- **[herdr](agents/herdr.md)：** 补充说明另有独立的桌面应用和手机应用，本档案说的是终端版。

## 2026-12-28 — OpenAI Agents SDK、Google ADK 和 Mastra

对比指南里原先只能一笔带过的三个框架，现在有了完整档案，全图共 120 个项目。

- **[OpenAI Agents SDK](agents/openai-agents-sdk.md)：** 轻量、好上手。运行记录默认发给 OpenAI。
- **[Google ADK](agents/google-adk.md)：** 支持五种语言。官方文档写明，审批功能不支持它的数据库和 Google Cloud 会话存储。
- **[Mastra](agents/mastra.md)：** 给 TypeScript 产品用的工作流、记忆和渠道。档案里提醒了 2026 年 6 月的恶意包事件。
- **[AI Agent 框架对比](comparisons/agent-frameworks.md)** 把三者都纳入比较，并新增两组两两对比。

## 2026-12-28 — AI agent 框架对比

新增指南 [AI Agent 框架对比](comparisons/agent-frameworks.md)，覆盖 LangChain、LangGraph、CrewAI、Pydantic AI、Microsoft Agent Framework、LlamaIndex、Haystack 和 eve：先选哪个、各自怎么保存进度和等人确认、决定之前要查什么。

- **[Semantic Kernel](agents/semantic-kernel.md)** 写明继任者是 Microsoft Agent Framework。档案里称赞的 Planner，产品早已移除。
- **AutoGen** 已归档，不再是维护模式；[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 已同步更新。
- **[CrewAI](agents/crewai.md)** 补上 Flows、检查点和人工反馈。旧页面说它不适合有状态、带分支的任务。
- **[能力矩阵](capabilities/matrix.md)：** LangChain、CrewAI、LlamaIndex、Haystack 和 Pydantic AI 的人工审批 ○ → ◐；Pydantic AI 的多 agent ○ → ◐。

## 2026-12-27 — 30 份旧档案对照官方来源核查

把两个多月没有更新的 30 份档案逐个对照了项目自己的来源，只有 LangGraph 不需要改。

- **关停或停滞：** [Jules](agents/jules.md) 将于 2026 年 12 月 31 日关闭，已从各处推荐中撤下。[Aider](agents/aider.md) 从 2026 年 5 月起没有新提交，终端类推荐改为 [OpenCode](agents/opencode.md)。
- **产品已经变了，重写：** [OpenHands](agents/openhands.md)、[Julep](agents/julep.md)、[OpenHuman](agents/openhuman.md)、[jcode](agents/jcode.md) 和 [Mercury Agent](agents/mercury-agent.md)。
- **改名：** 原来叫 “Froge Code” 的页面改为 [Automagik Genie](agents/froge-code.md)。没有查到叫 Froge Code 的产品，旧页面还混了两个不同的项目。页面地址不变。
- **补上安全默认值：** 写明哪些工具默认不询问就执行、或者没有沙箱，包括 [OpenClaw](agents/openclaw.md)、[Goose](agents/goose.md)、[eve](agents/eve.md) 等。
- **[能力矩阵](capabilities/matrix.md)：** eve 部署控制 ◐ → ●；Kimi Work 人工审批 ○ → ◐；jcode 记忆 ● → ◐；OpenHuman 部署控制 ● → ◐、交互面 ◐ → ●；Mercury 交互面 ◐ → ●；Julep 按第 3 版重新打分（记忆 ● → ◐，审批 ○ → ●，定时 ● → ◐）。

## 2026-12-27 — 许可证逐个对照来源核验

凡标为开源或部分开源的档案，都对照了仓库里的许可证文件；开放权重的对照了模型卡。更正：**[GLM-5.3](agents/glm-5.md)** 的权重用的是自定义的 GLM-5.3 License，不是 Apache-2.0，后者只覆盖 GitHub 上的代码（5、5.1、5.2 和 5.3-Flash 是 MIT）。[AutoGPT](agents/autogpt.md) 当前的平台是 Polyform Shield。[LiteLLM](agents/litellm.md) 和 [Flowise](agents/flowise.md) 的企业版代码是商业许可。[Qwen3-Coder](agents/qwen3-coder.md) 的主要 checkpoint 是 Apache-2.0。[ml-intern](agents/ml-intern.md) 已归档，并入 HuggingChat。[Flowise](agents/flowise.md) 的团队在 2026 年 8 月宣布关停，本图此前没有找到这份公告。

重写了 [Open Interpreter 档案](agents/open-interpreter.md)：这个仓库现在是从 Codex 分出来的 Rust 编码 agent，用 Apache-2.0，不再是早先那个 Python 工具。

## 2026-12-27：Windsurf 已改名 Devin Desktop

重写了 [Windsurf 档案](agents/windsurf.md)：Cognition 在 2026 年 6 月 2 日把它改名为 Devin Desktop，9 月 8 日移除了 Cascade agent，本地图此前都没有记录。页面地址不变，内容改为说明变了什么、新的本地 agent、通过 ACP 接入第三方 agent、用量额度，以及它和 [Devin](agents/devin.md) 的区别。[能力矩阵](capabilities/matrix.md)里它的**多 agent** 从 ○ 改为 ◐，依据是并行会话、worktree 和预览中的 subagent。

## 2026-12-27：选型决策图与社交分享图

[从哪里开始](README.md#从哪里开始)和[代码自动化指南](use-cases/coding-automation.md)新增一张决策图：三个问题，逐步缩小该先看哪些编码 agent。中英双语的社交分享图放在 `assets/social-preview.png`，上面没有数量和日期，所以不会过期。

## 2026-12-27：新 banner 与两张新图

首页 banner 重画成地铁线路图：五条线从中心向外发散，对应五类决策，一站一条路线，标出收录数和最多两个代表项目，发车牌上是本周涨星最快的项目。它替换了 4 月那张仍停在四个区域的插画。新增两张图：本周涨星条形图，以及从[能力矩阵](capabilities/matrix.md)统计各组核心强项的热力图。排名趋势图改为最近 12 个窗口，字号能看清，项目名直接标在图上，Orca、T3 Code 和 DeepSeek Harness 有了自己的颜色。这些图都由仓库自己的数据生成，每周刷新时自动重画，落后于数据时校验会报错。路线图里的 Claude Fable 5.1 也改成了 5.2。

## 2026-12-23 —— 记录 Claude 5.6 成为默认、Cline 易主、Antigravity 模型表更新

[Claude Code](agents/claude-code.md) profile，以及各页提到它当前默认模型的地方，都改为 Opus 5.6 和 Sonnet 5.6（12 月 21 日起，多数方案）。[基准与计费](comparisons/benchmarks-and-billing.md)页新增 Claude Opus 5.6、Claude Sonnet 5.6 和 Gemini Helium 三行，补记 Anthropic 公布的 GPT-6.3 Astra 分数，开放权重表加入 Mistral 5 Flash Preview。[Cline](agents/cline.md) profile 记下它被 Replit 收购，以及 Cline 额度和 ClinePass 到 2027 年 1 月 15 日为止。[Antigravity](agents/antigravity.md) 的模型表重读了一遍。更正：[Codex](agents/codex.md) profile 和主页漏记了 `rust-v0.176.0`（12 月 10 日）撤回 12 月 9 日的自动审批默认；两处现已写明完整过程，包括它在 `rust-v0.180.0`（12 月 23 日）恢复。[Orca](agents/orca.md) profile 补上此前漏记的 Orca Bots（11 月 19 日），并在[能力矩阵](capabilities/matrix.md)里调高记忆和调度两格。更正：Orca、[Paradev](agents/paradev.md)、[T3 Code](agents/t3-code.md) 和 [Paseo](agents/paseo.md) 四个 profile 原先说 Orca 把权限交给各 agent 自己管；实际上它默认带着跳过权限的参数启动它们。[编码自动化指南](use-cases/coding-automation.md)新增"在工作台里指挥"与"交出 issue 换 PR"的对比。profile 总数不变，仍是 117 个。

## 2026-12-16 —— 收录 Skydive（117 个）；记录 Codex 的新默认模型；跟进 Understand Anything 搬家

OpenAI 的 **[Skydive](agents/openai-skydive.md)**（12 月 14 日），即 macOS 版 ChatGPT 桌面应用里的实时电脑操作，进入**消费级个人 agent**路线，成为[个人 agent 对比](comparisons/personal-agents.md)页第十三个 agent，116 → 117。[Gemini Task](agents/gemini-task.md) profile 记下新的 Gemini agent（12 月 14 日）：即 Gemini 应用里的"Agent"标签页。

[Codex](agents/codex.md) profile、[编码 CLI 对比](comparisons/coding-cli-agents.md)和 [GPT-6 Astra](agents/gpt-6-astra.md) profile 记下 `rust-v0.177.3`（12 月 11 日）把打包默认换成 GPT-6.3 Astra，替掉 GPT-6.2 Sol。[基准与计费](comparisons/benchmarks-and-billing.md)页加了 GPT-6.3 Astra 一行（没有基准分），开放权重表记下 DeepSeek 的 V4.1-Flash-1214 小版本更新。[Understand Anything](agents/understand-anything.md) 从 `Egonex-AI` 搬到 `KnowifyLab`，profile 链接和 star 跟踪一并迁移。2026-12-09 的市场事件条目补注：GitHub 把 Copilot 下线 Kimi K3 的日期改到 12 月 18 日。

## 2026-12-09 —— 记录 Codex 审批默认值变化；八个仓库进入跟踪；更正上一期窗口长度

[Codex](agents/codex.md) profile 记下 `rust-v0.175.0` 的变化：符合条件的 OpenAI 提供方会话，除非设置了 `approvals_reviewer`，审批提示会交给自动审查。[基准与计费](comparisons/benchmarks-and-billing.md)页的开放权重表加入 Qwen4-35B-A3B（Apache-2.0），因为模型卡只以图片形式给出结果，所以不记分数。2026-12-03 收录的八个仓库进入 star 跟踪。[agents 索引](agents/README.md)里 2026-12-03 那条窗口笔记和 [rankings](rankings/README.md) 的趋势解读已就地更正：那个窗口实际是 8.00 天，不是约 7.71 天，按实际时长的比较已重算。

## 2026-12-03 —— 新增八个 profile（共 116 个）：gstack、CC Switch、Understand Anything、Claude Code Router、Paradev、Rakazo、Nod、cc-haha

本周刷新时的覆盖扫描找到八个本图从未提过的仓库，八个都在这里收录。[gstack](agents/gstack.md) 加入 agentic skills 框架，和 Superpowers、ECC 并列，并写进 [agent skills 对比](comparisons/agent-skills.md)，在[能力矩阵](capabilities/matrix.md)里列为刻意不打分的一类。[Paradev](agents/paradev.md)（原名 Superset）加入工作流编排层。[Understand Anything](agents/understand-anything.md)、[Claude Code Router](agents/claude-code-router.md) 和 [CC Switch](agents/cc-switch.md) 加入运行时 & 工具；Understand Anything 写进[记忆方案对比](comparisons/memory-approaches.md)，两个网关写进[全景表](comparisons/mainstream-agent-landscape.md)，排在 LiteLLM 后面。[Rakazo](agents/rakazo.md) 和 [Nod](agents/nod.md) 加入自托管 runtime，并写进[个人 agent 对比](comparisons/personal-agents.md)和记忆方案对比。七个在能力矩阵里打了分；自托管那组的看点里原写"人工审批仅有的两个 ●"，加入 Rakazo 和 Nod 后不再成立，已在原文更正。[cc-haha](agents/cc-haha.md) 加入直接执行型，profile 开头先写来源：按它自己最早的 README 和 LICENSE，引擎由 2026-03-31 泄露的 Claude Code 源码改成，当前许可是自定义的非商用许可。八个都以 `"tracked": false` 写进 `catalog.json`，下次刷新起进入 star 跟踪。

## 2026-12-03 —— Gemini 4 Argon 标为已弃用；九个仓库进入跟踪；Flowise 已归档

[基准与计费](comparisons/benchmarks-and-billing.md)的 Argon 一行记下 Google 12 月 1 日的弃用（12 月 15 日起 API 请求路由到 `gemini-4-carbon`）；[Gemini CLI](agents/gemini-cli.md) profile 记下 Google 把 `gemini-2.5-pro` → `gemini-3.8-flash` 的 API 路由生效日定在 12 月 1 日，而它源码里的默认仍是 `gemini-2.5-pro`。2026-11-27 新增的八个 profile 进入 star 跟踪；[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 的仓库重新公开、star 从 137 重新算起，也恢复跟踪。[Flowise](agents/flowise.md) 加了带日期的说明：仓库已归档。

## 2026-11-27 —— 新增八个 profile（共 108 个）：T3 Code、Paseo、herdr、oh-my-pi、CowAgent、QwenPaw、ZeroClaw、NanoClaw

按产品形态做的一次覆盖扫描，找到八个本图从未提过、且在收录范围内的开源项目。三个进工作流编排层，和 [Orca](agents/orca.md) 并列：[T3 Code](agents/t3-code.md) 与 [Paseo](agents/paseo.md) 从一个 server 驱动你已有的编码 agent，配桌面、网页和手机客户端；[herdr](agents/herdr.md) 是给 agent 用的终端工作区。[oh-my-pi](agents/oh-my-pi.md) 是 [Pi](agents/pi.md) 的 fork，进直接执行。四个进自托管 runtime，和 [nanobot](agents/nanobot.md) 并列：[CowAgent](agents/cowagent.md)、[QwenPaw](agents/qwenpaw.md)、[ZeroClaw](agents/zeroclaw.md)、[NanoClaw](agents/nanoclaw.md)。八个都已在[能力矩阵](capabilities/matrix.md)里打分；CowAgent 与 QwenPaw 加进了[记忆方式](comparisons/memory-approaches.md)。它们在 `catalog.json` 里带 `"tracked": false`，下一期（2026-12-03 运行）起跟踪 star。DeepSeek-Reasonix 考虑过但没有收录：它的仓库已于 2026-11-12 归档。直接执行那组的矩阵看点里补上了此前漏掉的 CodeBuddy。

## 2026-11-25 —— Gemini 4 Neon 进入基准表；记录 GPT-6.2 Sol 成为 Codex 与 Pi 的默认；DeerFlow 与 nanobot 进入跟踪

[基准与计费](comparisons/benchmarks-and-billing.md)新增 Gemini 4 Neon 及 Google 自报的 Terminal-Bench 4.1 与 FrontierCode 2.0 分数；GPT-6.2 Sol 与 GPT-6.1 Sol 两行记下 11 月 20 日 [Codex CLI](agents/codex.md) `rust-v0.171.0` 与 [Pi](agents/pi.md) `v1.6.0` 的换默认；Codex、Pi、GPT-6 Astra 三个 profile、编码 CLI 对比页和主页 Market Pulse 已同步。[Gemini Task](agents/gemini-task.md) 的前提条件按谷歌帮助页从 Keep Activity 改为 History。[DeerFlow](agents/deer-flow.md) 与 [nanobot](agents/nanobot.md) 进入 star 跟踪。

## 2026-11-19 —— 复核消费级个人 agent 与 Agent Skills 两页

这两页错过了 2026-11-18 的周更，隔天按一手来源重读。[消费级个人 agent](comparisons/personal-agents.md)：Gemini Task 于 11 月 17 日在六个国家免费开放，Task 模型按套餐改为 Hydrogen、Neon 和 Carbon；Muse 在澳大利亚开放，地区格更正为包含加拿大和日本；Cue 的使用渠道已更新；[Gemini Task](agents/gemini-task.md) 和 [Muse](agents/meta-muse.md) 的 profile 同步修改。[Agent Skills](comparisons/agent-skills.md)：star 改用 11-18 快照，addyosmani/agent-skills 现在 26 个 skill、十个命令，ECC 的 README 现在写 327 个 skill、72 个 agent（[它的 profile](agents/ecc.md) 和索引页也已更新），另有几行更正：Claude API 一行拆开了 Messages API 和 Managed Agents，VS Code 的 skill 目录按 harness 列出。页面还注明，Claude Code 文档说内置的 `pdf` 和 `xlsx` skill 会同步进来，这与 Anthropic 总览页相互矛盾。

## 2026-11-18 —— 收录 DeerFlow 与 nanobot（100 个 profile）

[DeerFlow](agents/deer-flow.md)（`bytedance/deer-flow`，MIT）进入通用自主 agent 路线，[nanobot](agents/nanobot.md)（`HKUDS/nanobot`，MIT）进入自托管 / 本地 runtime 路线。两者都已在[能力矩阵](capabilities/matrix.md)打分（其中"覆盖面最广"那句也补上了此前漏掉的 Omnigent），nanobot 加进[记忆方式](comparisons/memory-approaches.md)，两者都以待翻正条目进入 catalog。

## 2026-11-18 —— GPT-6.2 与 Gemini 4 Hydrogen 进入基准表；Antigravity 模型表重读；Microsoft Agent Framework 暂停跟踪

[基准与计费](comparisons/benchmarks-and-billing.md)加入 GPT-6.2 Astra、GPT-6.2 Sol 和 Gemini 4 Hydrogen。[Antigravity](agents/antigravity.md) 的模型表对照 Google 页面重读：加入 Carbon、Hydrogen 和两个 Orchestrator 选项，并把 Claude 4.6 与 GPT-OSS-120b 的下线日期从 11 月 2 日改为 11 月 18 日。本次刷新时 `microsoft/agent-framework` 返回 404，所以 [Microsoft Agent Framework](agents/microsoft-agent-framework.md) 在仓库恢复或确认新地址之前不再跟踪 star；profile 已加带日期的说明。

## 2026-11-11 —— Claude Fable profile 升到 5.2；Gemini 4 Carbon 与 Kimi K3.1 Pro 进入基准表

[Claude Fable](agents/claude-fable-5.md) 就地更新到 Fable 5.2 / Mythos 5.2（2026-11-09）；profile 沿用原路径，既有链接不断，全图描述当前状态的链接都已改称 5.2。[基准与计费](comparisons/benchmarks-and-billing.md)加入 Gemini 4 Carbon（Google 10 月 28 日发布时本图漏记了），并在权重公开后把 Kimi K3.1 Pro 加进开放权重表。

## 2026-11-04 —— 本图不再列出或比较价格

所有页面都移除了价格数字、价格列和成本排名，包括过去的市场事件和这份 changelog；旧内容仍在 git 历史里。`comparisons/cost-and-benchmarks.md` 改名为 [`comparisons/benchmarks-and-billing.md`](comparisons/benchmarks-and-billing.md)，保留基准分数和每个 agent 的计费方式。计费方式（开源、订阅、按量）、套餐可用范围和地区继续保留。

## 2026-11-04 —— 热度榜按周三重新发布

标着 2026-11-03 的那一期提前一天跑在周二，窗口只有 6 天。本期用 2026-10-28 → 2026-11-04 的窗口取代它。11-03 窗口已从 `history.json` 的 `windows` 移除，所以[趋势图](rankings/README.md)和窗口计数都不算它；那次抓取留在 `raw`。说明现在按实际时长比较，因为最近两个窗口按日期都是 7 天，两次抓取实际相隔约 6.24 天和 7.45 天。

## 2026-11-03 —— 五个覆盖面补齐的仓库进入跟踪

2026-10-28 写了 profile 的 Graphify、ECC、Orca、claude-mem、Paperclip 现在开始抓 star，跟踪仓库从 57 个增加到 62 个。它们已进[分类榜](rankings/README.md)，ECC 在 [skill 榜](rankings/skill-verticals.md)排第三；第一个可测增量在下一期。profile 数仍是 98。ECC 与 Superpowers 的 profile 已按它们现在的 README 更正，这是下面 2026-11-01 条目提到的事。

## 2026-11-01 —— 新增对比页：Agent Skills

**新增对比页 [Agent Skills](comparisons/agent-skills.md)**，起因是 Anthropic 10 月 22 日把这个标准捐给了 Agentic AI Foundation。profile 数仍是 98。

- **skill 是什么、在哪里能用。** 本页按 Anthropic 文档写清格式和渐进式披露各阶段的加载开销，用各自官方的说法把 skill 和提示词、MCP、插件、Project 分开，并逐个列出官方文档写明支持的 agent 的目录和调用方式：Claude 应用、Claude Code、Agent SDK、API、Codex 与 ChatGPT、Cursor、VS Code 里的 Copilot、Gemini CLI、OpenCode。
- **集合在这里比较，不写 profile。** 原有政策不变：精选 skill 集合是内容资产，不是 agent 本身。Superpowers、mattpocock/skills、ECC、anthropics/skills、addyosmani/agent-skills 放进同一张表，列出类型、skill 数、覆盖的 agent、体量、维护者、许可证和 2026-10-28 的 star 数。"70 多个平台""100 万个 skill"都标明是 Anthropic 自报。
- **安全建议引用原文。** 引用了 Anthropic"只用可信来源的 skill、像对待安装软件一样审查"的建议，Claude Code 关于 `allowed-tools` 和 shell 注入的提醒，以及每个已装 skill 都要付出的上下文开销。
- 顺带发现、尚未改进 profile 的（2026-11-03 已更正）：ECC 的 README 现在写 314 个 skill、98 个命令，[它的 profile](agents/ecc.md) 写的是 311 和 97；Superpowers 的 README 列了 16 个安装目标和七个 skill 组成的流程，[它的 profile](agents/superpowers.md) 列得更少。

## 2026-10-31 —— 收录 Today

主打记忆与主动帮助的个人 AI 助理 **[Today](agents/today-ai.md)** 进**消费级个人 agent**路线，成为[个人 agent 对比](comparisons/personal-agents.md)页第十二个 agent，97 → 98。它分中国版（todayai.cn，汇翮（上海）智能科技有限公司运营）和国际版（today.ai，App Store 卖家 Today AI PTE. LTD.）。profile 里每条事实都来自它自己的官网、隐私政策、服务条款、App Store、Google Play 和 Chrome 应用店页面；创始人、发布日期和融资只有媒体报道，标了 *媒体*。新用户权益以官网现在写的"3亿 Tokens + 3 个月 Pro"为准，而不是媒体 10 月 22 日写的"1亿 Token + 一个月 Pro"。能力格里审批控制给 ◐（只写了"关键步骤由你确认或接手"），多 agent 给 **?**。

## 2026-10-30（稍后）—— 收录 TRAE

字节跳动的 AI IDE **[TRAE](agents/trae.md)** 进**编辑器中心**路线，和 Cursor、Windsurf、Google Antigravity 放在一起，96 → 97。它分国际版和国内版，模型列表各不相同。它自己的文档写着，对话内容（包括相关代码片段和 AI 输出）"may be used for analytics, product improvement, and model training"，除非每个登录用户自己打开隐私模式；profile 把这一条放进了一眼判断。个人用户没有公开的 CLI（TRAE CLI 2.0 只开放给国内版企业旗舰版）；MIT 许可的 `bytedance/trae-agent` 研究型 CLI 在 profile 里有记录，但没有纳入跟踪，因为 TRAE 的文档从没说过 IDE 用的是它。TRAE 在能力矩阵里打了分，也在终端编码 CLI 对比的"编辑器中心"排除项里列出。

## 2026-10-30 —— 收录 Google Antigravity 与腾讯 CodeBuddy，并对全图做了一次准确性审查

两个此前只被顺带提到的编码产品有了自己的 profile，94 → 96：

- **[Google Antigravity](agents/antigravity.md)** 进**编辑器中心**路线：谷歌的 agent 优先平台（agent 桌面应用、`agy` CLI、独立 IDE、六款编辑器扩展、Python SDK）共用一套 harness。写它的时候查出了这次审查最大的一处错误：**2026-06-18 起，谷歌已把免费档、Google One、AI Pro 和 AI Ultra 用户从 Gemini CLI 转到 Antigravity CLI**，而 [Gemini CLI](agents/gemini-cli.md) 的 profile 和几张对比页还在拿它的免费档当卖点。两处都已就地改正并加了带日期的说明；Antigravity CLI 在[终端编码 CLI 对比](comparisons/coding-cli-agents.md)里单独占一行。
- **[CodeBuddy](agents/codebuddy.md)** 进**直接执行**路线：腾讯云的编程产品线（插件、CodeBuddy IDE、CodeBuddy Code CLI），和 [WorkBuddy](agents/workbuddy.md) 共用账号与 credit 余额。它闭源，没有可跟踪的仓库，所以不进热度榜。
- 两者都在[能力矩阵](capabilities/matrix.md)里打了分。

**审查**把每个 profile 和每张总览页对照 2026-10-28 快照、本图自己的市场事件记录重读了一遍，风险最高的几处再回厂商页面核对。就地改正的包括：仍把 Opus 5 写成 Claude Code 的默认（9 月 22 日起是 Opus 5.5，9 月 28 日起默认 Sonnet 是 Sonnet 5.5）；仍把 GPT-5.5 列为在 Codex 和 ChatGPT 里运行（10 月 14 日已下线）；把 Codex 默认写成 GPT-5.x；过时的 star 数和"才几天"之类的年龄说法；两个改了名的仓库（`trailhq/Trail-Code`、`openinterpreter/openinterpreter`）；agents 索引里缺的行（八个 profile 和观测路线）；六个 profile 英文有、中文缺的句子；以及一句自相矛盾的 Gemini 4 Argon 开放范围。

## 2026-10-28（稍后）—— 覆盖面缺口审计：五个本地图从没提过的大项目

每周的新仓库扫描翻出了一批早已成形、各自超过 10 万 star 的仓库，它们在本地图里一处都没有出现：没有 profile，不在 catalog、候补名单或任何表格里。漏掉的原因是扫描只看*新近创建*的仓库。现收录其中五个，89 → 94：

- **[Orca](agents/orca.md)**（`stablyai/orca`，MIT）与 **[Paperclip](agents/paperclip.md)**（`paperclipai/paperclip`，MIT）进入**工作流 / 编排层**：Orca 把任意 CLI coding agent 放进各自的 worktree 并排跑；Paperclip 是自托管的控制平面，用工单、预算、审批和 routine 管一整个 agent 团队。两者都在[能力矩阵](capabilities/matrix.md)里打分。
- **[ECC](agents/ecc.md)**（`affaan-m/ECC`，MIT）和 **[Superpowers](agents/superpowers.md)** 一起归入 **Agentic skills 框架**；和 Superpowers 一样列入矩阵的"不打分"一节，因为它跑在宿主 agent 内部。
- **[claude-mem](agents/claude-mem.md)**（`thedotmack/claude-mem`，Apache-2.0）与 **[Graphify](agents/graphify.md)**（`Graphify-Labs/graphify`，Apache-2.0）进入**运行时 & 工具**。两者都进矩阵，也都写进了[记忆方式](comparisons/memory-approaches.md)页：claude-mem 是外挂式被动召回，Graphify 是代码图谱在 CodeGraph、Graft 之后的第三种存储决定。
- 五个都以 `tracked: false` 进入 catalog，下一次周更开始抓 star。它们此前缺席，也意味着在此之前所有"跟踪仓库里第 N 大"的说法，都是在一个更窄的集合上算的。

**看过但刻意不收：**`morluto/rea`（逆向工程工具的 MCP 桥，约 39.6 万 star，其中约 37.6 万是它自己的 README 10 月 8 日标出 2 万之后的 20 天里涨的）。它是领域工具而非 agent，star 曲线在本地图没有先例，star 账号也无法审计，所以在积累几个窗口的速率数据之前不进热度榜。它虽然带 `dsh-plugin` 话题，但不是 DeepSeek Harness 插件。`Leonxlnx/taste-skill` 与 `tt-a1i/archify`（各超过 9 万）是单个 skill，而本地图跟踪的是精选集合，不是单个 skill。

## 2026-10-28 —— GPT-6.1 Terra 记入地图，Claude Duet 与 Cue 的新文档写进个人 agent 页

- **[基准与计费](comparisons/benchmarks-and-billing.md)**新增 **GPT-6.1 Terra**（10 月 26 日），"截至"日期改为 10 月 28 日。
- **[消费级个人 agent](comparisons/personal-agents.md)**：第一条每周"最近变化"——Anthropic 的独立应用 **Claude Duet**（10 月 21 日），**收录为第十一个个人 agent**（[Claude Duet](agents/claude-duet.md)；88 → 89 个 profile）；Cue 的调度与记忆两格依据其 App Store 介绍由 **?** 改为 ◐。[Claude（Cowork）](agents/claude-cowork.md)、[Cue](agents/manus-cue.md)两个 profile 加了带日期的说明。
- **对上周的更新：**OpenCode 10 月 17 日的事件现在有了厂商声明；[agents 时间线](agents/README.md)里那条带日期的记录已就地更新。

## 2026-10-21（稍后）—— 第五类决策：消费级个人 agent，收录与比较，而不是排名

本地图新增**第五个路线组"把日常交给 agent"**，下设一条路线——**消费级个人 agent**——和十个 profile：[ChatGPT dots](agents/chatgpt-dots.md)、[Gemini Task](agents/gemini-task.md)、[Claude（Cowork）](agents/claude-cowork.md)、[Muse](agents/meta-muse.md)、[Grok Bot](agents/grok-bot.md)、[Cue](agents/manus-cue.md)、[豆包](agents/doubao.md)、[千问 App](agents/qwen-app.md)、[AutoGLM](agents/autoglm.md)、[元宝](agents/yuanbao.md)。本地图现有 **88 个 profile、16 条路线**。

- **新增对比页[消费级个人 agent](comparisons/personal-agents.md)**：一张事实表（形态、状态、在哪里干活、模型、地区），一张按消费级产品维度打分的能力格，三个选型问题，以及随每周更新刷新、带日期的"最近变化"记录。
- **刻意不做热度排名。** 这些产品是闭源的，没有可以和 GitHub star 相比的公开数字；下载量和活跃用户数是二手的，口径也不统一。拿它们排名会违背本地图"只用一手来源"的规矩。厂商没有写明的格子一律标 **?**，不去猜。
- 这些产品都不开源；AutoGLM 部分例外，它有 Apache-2.0 的 Open-AutoGLM 框架。它们不进热度榜。[能力矩阵](capabilities/matrix.md)改为指向新的能力格，而不是在闭源产品从不公开的列上给它们打分。

## 2026-10-21 —— 新增两行 Meta，一处更正改到了它漏掉的地方

本周刷新附带三项结构性变化，此外是例行的热度表更新。

- **[基准与计费](comparisons/benchmarks-and-billing.md) 新增两行 Meta。** 主表加了 Muse Wonder（10 月 12 日；晚一个窗口才记下），开放权重档加了 Muse Spark Open（10 月 15 日，816B / 激活 42B，Muse Model License）。Muse Spark 两行从 1.2 改名为 1.3，Meta 现在列的就是它。
- **[GPT-5.5 profile](agents/gpt-5.5.md) 记下了它 10 月 14 日的下线**：从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）。已记录在 [market-events](market-events.md)。
- **一处更正改到了本该改的地方。** 上周对 CodeWhale 的更正只改了 profile，没改主页目录和 [agents 索引](agents/README.md)里的一句话定位；这四行（中英）现在都写成 provider 中立。OpenCode 目录行里过时的"20.5 万 star"也更新为 21.9 万。

本窗口的热度解读见 [agents/README.md](agents/README.md)：OpenCode 2.0 爆发到 #3，DeepSeek Harness 总 star 反超 Hermes Agent，Superpowers 越过 30 万，Pi 连续 20 个窗口在榜——本榜有史以来结束的最长一条——就此结束。

## 2026-10-14 —— Haiku 5.5 与 Gemini 4 Argon 记入地图，两个被跟踪的仓库搬了家

本周刷新除常规热度表之外，还落了两项结构性改动。

- **[基准与计费](comparisons/benchmarks-and-billing.md) 新增两行：** Claude Haiku 5.5（10 月 7 日）与 Gemini 4 Argon（10 月 13 日开放付费 API——表上第一行 Google）。两者都已记进[市场事件](market-events.md)。5.5 家族与 GPT-6 各档的模型 profile 仍是待办。
- **两次上游搬家，做的是迁移而不是糊过去。** `trailhq/Graft` 现在是 `trailhq/Trail-Code`（"Trail-code，原 graft"），在没变的 `graft` CLI 前面多了一层 Trail 的 learnings；[profile](agents/graft.md) 保留文件名并加了带日期的说明。`Hmbown/CodeWhale` 在 10 月 7 日抓取之前就已搬到 `codewhale-hq/Codewhale`——本地图漏看了一个窗口——它的 README 现在是 provider 中立、40 多条路线，所以 [CodeWhale](agents/codewhale.md) profile、[CLI 对比](comparisons/coding-cli-agents.md)那一行与[全景表](comparisons/mainstream-agent-landscape.md)那一行都已就地改正；原来"DeepSeek + MiMo 原生、模型集窄"的定位已经过时。两个 slug 在 `tracked-repos.txt`、`catalog.json`、`snapshot.json` 与 `history.json` 里一起重新编了 key，增量历史保持连续。

日常维护：`browser-use/jev-ultrafast`（22.9k，9 月 30 日起没有推送）作为兄弟仓库记在 [Browser Use](agents/browser-use.md) 的 profile 里，不单独收录。本窗口的热度榜解读见 [agents/README.md](agents/README.md)：mattpocock/skills 创下有记录以来最大的 7 天增量，skills 浪潮升到四席，尖峰规矩在 OpenHuman 身上兑现。

## 2026-09-30 —— ZCode 开源十天后本地图才发现，两家的中间档同时换代

本周刷新除常规热度表之外，还落了两项结构性改动。

- **一处在源头改掉的更正：[ZCode](agents/zcode.md) 已经开源。** 智谱于 9 月 20 日以 Apache-2.0 发布 `zai-org/ZCode`，含客户端、后端与 Agent CLI；而本地图的 profile、[能力矩阵](capabilities/matrix.md)行说明与[全景表](comparisons/mainstream-agent-landscape.md)三处都还写着"闭源"。三处都已就地改正并附日期说明；矩阵分数保持不变（一次需要对厂商服务认证的源码发布，并不等于一套可自托管的部署）；该仓库已以 `tracked: false` 登记进 catalog，下次刷新进入榜单。[Codex](agents/codex.md) 的模型段落也已更新：它的打包默认已经不是 Astra。
- **[基准与计费](comparisons/benchmarks-and-billing.md) 新增两行：** Claude Sonnet 5.5（9 月 28 日）与 GPT-6.1 Sol（9 月 29 日），都在一天之内成了自家编码 agent 的默认。5.5 家族与 GPT-6 各档的模型 profile 仍是后续待办。

日常维护：[Graft](agents/graft.md) 进入跟踪（tracked slug 56 个）；周更手册里自 2026-08-27 起就过期的"待翻正条目"那一行，现在写的是当前的待翻正条目。本窗口的热度榜解读见 [agents/README.md](agents/README.md)。

## 2026-09-24 —— Graft 进入地图，Opus 5.5 与 GPT-6 Sol 和 Luna 发布

本周刷新除常规热度表之外，还落了三项结构性改动。

- **第 78 个 profile：[Graft](agents/graft.md)**（`trailhq/Graft`，MIT，TypeScript，9.1k）。它在 2026-08-27 因与 [CodeGraph](agents/codegraph.md) 重叠被按住；四周、+69% 之后，那个"重叠"已经清楚地分成两种值得各占一页的形态——CodeGraph 用 MCP 供一份 SQLite 索引，Graft 把代码图谱写成 agent 用普通文件工具就能读的互链 markdown。已接入路线表、覆盖表、能力矩阵、[记忆方案对比](comparisons/memory-approaches.md)（现在是七种而不是六种）与路线图。
- **两家在同一天发布了自家天花板之下的模型。** [Claude Opus 5.5](market-events.md#2026-09-22--opus-55-与-gpt-6-sol-和-luna-在同一天发布) 与 GPT-6 Sol / Luna，都在 9 月 22 日。[基准与计费](comparisons/benchmarks-and-billing.md) 新增三行，并加了一条要点：`GPT-6 Sol` 不是 `GPT-5.6 Sol`。5.5 家族与 GPT-6 低档的模型 profile 留作后续。
- **一处维护问题：修掉并写出来，而不是静默改掉。** 两个主页上的"更多窗口笔记"块最后一次重写是 2026-09-01，之后原封不动地熬过了 09-09 与 09-17 两次刷新，一直在对外显示那一期的 5 天数字，以及一个和它上方主 bullet 早已矛盾的 skills 浪潮计数。本期按这一窗口的抓取整体重写，榜外增长清单也改成从快照生成。market-events 时间线顶部此前也不是严格倒序，已重排。
- 本窗口的热度解读见 [agents/README.md](agents/README.md)：[Open Code Review](agents/open-code-review.md) 的 Trending 尖峰得到确认，[Claude Code](agents/claude-code.md) 在 23 个记录窗口里第一次拿到前十席位，而上期对 TradingAgents 的确认落空——这是两个窗口里第二次确认失败，被记为本榜"两窗口规矩"本身的弱点，而不是一次偶发。

## 2026-09-06 —— 审查：四处发现，以及一条"改了但没改到源头"的更正

对 2026-09-06 当天所有改动做了一次完整复查——76 个文件——覆盖中英文结构对齐、跨文件数字自洽与文字质量。四处发现，其中三处就是当天引入的。

- **一条已被指出的错误，从未在源头改掉。** 下面那条覆盖面审计说了 8 月"Meta 补上第一方编码 CLI 阵营最后一块"是错的，却把 8 月那条原封不动留着，标题也没动。现已就地更正：标题改为"Meta **进入**厂商 CLI 阵营"，加一条带日期的更正说明点出错在哪，原段落保留在下方而不是无声改写。它援引的那份 7 月名单，漏掉了当时早已在发的 [Gemini CLI](agents/gemini-cli.md) 与 [Qwen Code](agents/qwen-code.md)。
- **"三周"在八处是错的，而且错的方向一致**——既美化了增长速度，也缩短了自己承认的扫描失职。DeepSeek Harness 于 8 月 13 日发布，审查发生在 9 月 6 日，实为 24 天。Sonnet 5 到 Opus 5 的间隔也犯了同样的错。双语统一改为"24 天"与"三周半"。
- **一处 star 数与已 stamp 的快照不符**（正文写 213.8k，`snapshot.json` 是 213,948，因为 profile 写在刷新之前）。已统一。
- **因绕开工具报错而引入的引号风格混用**，涉及七个 zh 文件。已统一；另两处是原有的，不动。

复查通过项：32 对中英文文档的标题数、表格行数、profile 链接集合完全一致；三处 profile 计数均为 77；benchmark 数字在所有重复出现的位置一致。

写进周更坑清单的长期教训：**比较型最高级与时长断言，每期都要从数据现算，不能靠推理**——以及，一条只写在新条目里的更正，在原文没改之前不算更正。

## 2026-09-06 —— 能力矩阵收口：67 个打分、10 个明确不打

矩阵已经漂移成在描述一张不存在的地图——77 个 profile 只有 49 行，而且没有任何地方说明哪些缺席是决定。

- **为当天新增的产品类 profile 补 9 行**：OpenCode、Gemini CLI、Qwen Code、ZCode 进直接执行；DeepSeek Harness 进 harness 路线；Microsoft Agent Framework 进自建；WorkBuddy、Kimi Work 进自托管；并为 Browser Use **新开"浏览器 agent"一节**。
- **再补 9 个历史遗留**：Semantic Kernel、Haystack、Pydantic AI、DSPy、Agent Zero、Julep、GenericAgent、ml-intern、Froge Code。
- **新增一节「本矩阵刻意不打分的东西」**，写明 10 个不收的理由：8 个模型 profile（这里每一列都是模型不具备的 agent 产品属性）、[Superpowers](agents/superpowers.md)（跑在别的 agent 内部的 skills 框架——给它一行量的是宿主）、[BabyAGI](agents/babyagi.md)（历史与教学条目，它自己的 profile 就写着不是生产工具）。

这一节把逻辑闭上了：*如果一个项目已有 profile 且不属于以上任何一类，那么缺一行就是待办，不是决定。* 脚本核对确认每一个没有行的 profile 都在那里被点名。

"终端编码 CLI"一节改名为**"直接执行型 agent（终端与桌面）"**以容纳桌面 GUI 形态的 ZCode；没有锚点链接指向旧标题。打分是靠读 profile 正文完成的，而不是套用它们自带的"能力形状"表——那些表用的是各项目自己的维度（Pydantic AI 是类型安全与依赖注入，BabyAGI 是历史影响力与教育价值），与这九列并不对应。

## 2026-09-06 —— 覆盖面审计：五个本地图早就在依赖的 profile

这次做的是完整覆盖扫描而不是周差异。新增五个 profile（EN + zh）与第十五条路线，收录数到 77——而这些遗漏共享一个值得点名的模式。

- **新增 [OpenCode](agents/opencode.md)**（`anomalyco/opencode`，MIT，**20.5 万 star**）—— 在五个既有 profile 里被点名为集成对象，却从来没有自己的页面。它是现存体量最大的厂商中立编码 agent，也是 [QM](agents/qm.md) 与 [Omnigent](agents/omnigent.md) 和 Claude Code、Codex 并列驱动的那个。
- **新增 [Gemini CLI](agents/gemini-cli.md)**（Apache-2.0，10.7 万）—— 顺带纠正一个事实错误：[market-events](market-events.md) 在 8 月写了 Meta"补上第一方编码 CLI 阵营的最后一块"，而谷歌那一个从来就没进过这个阵营。它也是这里唯一一个免费档真能干活的 CLI，并把谷歌搜索接地做成内置工具。
- **新增 [Browser Use](agents/browser-use.md)**（MIT，11.3 万）—— 开出**新路线：浏览器 agent**。本地图此前已经把浏览器自动化记为 [Kimi Work](agents/kimi-work.md) 的头条功能、把 Claude in Chrome 取消逐动作审批记在案，却没有一条覆盖这项能力本身的路线。
- **新增 [Microsoft Agent Framework](agents/microsoft-agent-framework.md)**（MIT）—— 按微软自己的声明，AutoGen 处于**维护模式**，所以 profile 给继任者，AutoGen 记在它里面。[命名说明](agents/README.md)里写下新政策：维护模式的项目不单独收录，因为一个 profile 会被读成当前推荐。
- **新增 [Qwen Code](agents/qwen-code.md)**（Apache-2.0）—— 与 [Qwen3-Coder](agents/qwen3-coder.md) 配成一对；它是这里唯一一个客户端与权重两层都开放的第一方 CLI。

作为流程记录写进 [market-events](market-events.md) 的那个发现：**一个项目可以在本地图自己的正文里变成承重结构，却从未走过它的收录流程。** 交叉引用不等于覆盖。

另外：[编码 CLI 对比](comparisons/coding-cli-agents.md)加三行并重写了"从你想跑的模型出发"那一步；[命名说明](agents/README.md)现在记下了 `sst/opencode` → `anomalyco/opencode` 的迁移、AutoGen 的继承关系、GLM 一仓多版本的形态，以及 `claude-fable-5.md` 为什么保留原路径。两张路线图 SVG 重生成为 15 条路线 / 77 个 profile，三处计数全部对齐。

## 2026-09-06 —— 第十四条路线：开放权重模型档

本地图的模型层此前只有两家闭源厂商，于是它回答不了自己一半条目底下的那个问题——[CodeWhale](agents/codewhale.md) 跑 DeepSeek 与 MiMo，[ZCode](agents/zcode.md) 跑 GLM，[Kimi Work](agents/kimi-work.md) 跑 Kimi。新增四个 profile（EN + zh）与一条新路线，收录数到 72。

- **新路线：开放权重 agentic 模型。** 有意与"前沿 agentic 模型"分开——"选哪个闭源天花板"和"我能自己托管、自己承担许可的是什么"是两个决策，而后者由许可决定的次数远多于由 benchmark 决定。
- **新增 [Kimi K3](agents/kimi-k3.md)** —— 2.8T 参数，首个开放的 3T 级模型，原生多模态，100 万上下文，自定义许可。按月之暗面自己的对照，其 Terminal-Bench 2.1 为 88.3，对 GPT-5.6 Sol 的 88.8 与 Fable 5 的 88.0。
- **新增 [GLM-5.3](agents/glm-5.md)**（Apache-2.0）—— 按厂商数字最强的开放权重编码模型，也是本地图第一次不得不写下"双用途能力不设闸"这个发现的 profile：智谱称其在 CyberGym 上的漏洞发现是 SOTA，利用链上的增益比 GLM-5.2 翻倍还多，而它带着宽松许可和一个下载链接。
- **新增 [DeepSeek V4](agents/deepseek-v4.md)**（MIT）—— 1.6T/49B，100 万上下文，SWE-bench Verified 80.6，另有 284B/13B 的 Flash 变体。
- **新增 [Qwen3-Coder](agents/qwen3-coder.md)** —— 回答"塞得进什么"的那个条目：Next 在 80B 里激活约 3B，256K 到 100 万上下文，在 Qwen Code、Cline、Claude Code 里都有一等支持。

结构性后果：[基准与计费](comparisons/benchmarks-and-billing.md)新增开放权重一节，讲的是**硬件与许可而不是 token**；[market-events](market-events.md) 记录这一档追到前沿，以及它与 [GPT-6 Astra](agents/gpt-6-astra.md)、Mythos 之间在网安能力上的不对称；[主流格局](comparisons/mainstream-agent-landscape.md)加上四行。

工具改动：`render-route-map.py` 现在**自动算出路线数**，不再把"13 条路线"写死在四处字符串里，以后加路线不会再让 SVG 标题过期。

有一处"拒绝做"值得记下来。DeepSeek 报 SWE-bench Verified，Anthropic 报 SWE-bench Pro，OpenAI 报 DeepSWE，智谱报自家 benchmark。本次发布**没有**把这四个数字排进同一列——因为它们不是同一种测量；每家的数字都记在它自己的 benchmark 名下，就停在那里。

## 2026-09-06 —— 四个补漏：没有内核的 harness，以及中国的桌面 agent 品类

一次覆盖面扫描找出的不是"判断结果"而是"漏掉了"的缺口。新增四个 profile（EN + zh），收录数到 68：

- **新增 [DeepSeek Harness](agents/deepseek-harness.md)**（`deepseek-ai/deepseek-harness`，MIT，TypeScript）—— 2026-08-13 发布，24 天后 **21.4 万 star / 2.51 万 fork**，是本地图迄今漏掉过的最大一个。它是 [harness 路线](comparisons/agent-harness-frameworks.md)上的第四种形态：不是你 fork 的循环，不是 meta-harness，也不是 HTTP 后面的 harness，而是**一个没有特权内核的 harness**——建在 Cordis 内核上，模型适配层、工具注册表、会话日志与 agent 循环本身全是可从配置替换的插件。按惯例带一个窗口的 `tracked: false`。
- **新增 [ZCode](agents/zcode.md)**（智谱）—— 一个 GLM 优先的开发者真正会打开的那个工具。桌面 agentic 开发环境，主对象是任务而不是文件，带长周期 "Goal" 运行，并可从微信、飞书、Telegram 远程操控。正因如此它进"直接执行"而不是编辑器路线。
- **新增 [WorkBuddy](agents/workbuddy.md)**（腾讯）与 **[Kimi Work](agents/kimi-work.md)**（月之暗面）—— 同一套 agent 循环，指向桌面知识工作。Kimi Work 是本目录里最锋利的例子：厂商明说它的内核是 [Kimi Code](agents/kimi-code.md)，于是一个编码 agent 的循环、长处与失效模式，现在跑在你挂载的文件夹和你已登录的浏览器上。

结构性后果：[market-events](market-events.md) 补两条（DeepSeek 那次发布，以及 3–6 月中国桌面 agent 品类的打开）；[agent harness 框架对比](comparisons/agent-harness-frameworks.md)与[主流格局](comparisons/mainstream-agent-landscape.md)加上新行；路线表里，ZCode 进直接执行，DeepSeek Harness 进 harness 路线，WorkBuddy 与 Kimi Work 进通用自主 agent。

有两件事本条目选择写明而不是藏起来。DeepSeek 那个仓库在本榜外躺了 24 天，那是扫描环节的失职，在 market-events 里如实记了一笔。以及四个新 profile 里有三个是**带授权本地文件访问的闭源产品**——桌面 agent 这个品类默认闭源，与本地图开放那一侧的惯例正好相反，profile 里都写清楚了。

## 2026-09-06 —— 前沿模型路线一次补齐两代

自本地图上次写下模型层以来，两侧各自又动了两次，而路线表还指着已经被接棒的条目。新增两个 profile（EN + zh），收录数到 64：

- **新增 [Claude Opus 5](agents/claude-opus-5.md)**（2026-07-24）—— 这条路线一直缺的那个条目：不是天花板，而是 Claude 系 agent 真正在跑的模型。CursorBench 3.2 距 Fable 5 峰值 0.5% 以内，1M 上下文既是默认也是上限。它在 Claude Code 里接替 Opus 4.8 成为可靠默认档——而本仓库好几页此前还写着旧的说法。
- **新增 [GPT-6 Astra](agents/gpt-6-astra.md)**（2026-09-03）—— OpenAI 当前的天花板，也是本地图记录到的第一个**公开版本本身就是受限版本**的前沿模型（它会拒绝自己一部分网安能力，进阶访问走 Daybreak Blue）。次日 Codex CLI `rust-v0.153.4` 把它设为打包默认，于是这条限制落到了产品默认之下。
- **[Claude Fable 5](agents/claude-fable-5.md) 更新到 Fable 5.1 / Mythos 5.1**（2026-09-01）。profile 沿用原路径，既有链接不断。
- **[GPT-5.5](agents/gpt-5.5.md) 重新定位为血统参照** —— 其"发布后格局"表现在是 GPT-5.5 → GPT-5.6 → Astra，与 Opus 4.8 → Fable 5 → Sonnet 5 → Opus 5 → Fable 5.1 并列。

结构性后果：[market-events](market-events.md) 新增三条（Opus 5、Fable 5.1、Astra）；[README](README.md) 与 [agents/](agents/README.md) 的路线表现在把天花板和其下的默认档分开列，因为那是两个不同的决策。

两处刻意保留的来源纪律：Artificial Analysis 编码 agent 指数目前没有本地图愿意照抄的 Astra / Fable 5.1 / Opus 5 数字，因此那些格子留破折号，不用第三方榜单去填；外面流传的 Fable 5.1"SWE-bench Verified 95%"是第三方数字，Anthropic 公布的是 SWE-bench Pro 81.2，本地图记的是后者。

## 2026-08-12 —— 周更不再漂了

只动工具链，没有改任何内容页。此前周更会打两次独立的 GitHub 请求——一次在 `check`（它的数字被手写进热度表），另一次在 `publish`（它 stamp 出的 snapshot 驱动 `rankings/` 和几张 SVG）。两次之间 star 会涨，于是每周结束时热度表和生成的榜单都会差几个 star，必须再做一轮人工对账。

- **`check` 现在会把这次抓取记录到** `scripts/.fetch-cache.json`（已 gitignore），**`publish` 直接复用当天这份结果**而不再打 API。snapshot 和热度表从构造上就是同一批数字。两次调用之间新加进 `tracked-repos.txt` 的 slug——正是 playbook 里"pending pickup"那一步会做的事——会被单独抓取并合并进来；非当天的缓存视为过期忽略。`publish "<msg>" --refetch` 可强制重新抓取。
- **`validate.py` 新增 `[drift]` 检查**，把 README 热度表的增量与真正被 stamp 的那次抓取（`history.json` 最新的 `raw` 条目）对照。原有的 history 交叉校验永远抓不到这类问题，因为它的 window 就是*从* README 抄进去的，天然自洽。这条是为仍会抓两次的路径（`--refetch`，或在 check 之后隔天才 publish）兜底。
- 负增量现在显示成 `-1,234`，不再是 `+-1,234`。

## 2026-08-05 —— 元 harness 这一层，以及一个专职评审 agent

三个新 profile（EN + zh），地图收录数来到 60：

- **新增 [QM](agents/qm.md)**（`yc-software/qm`，MIT）—— Y Combinator 面向 Slack 和 web 的多人协作 agent harness。这是本地图第一个围绕"很多人共用一套部署"来设计的条目：按人、按房间各一个作用域，各自拥有记忆、文件、keychain、权限、cron 和常驻沙箱，底下的 core 可以互换地跑 Pi、OpenCode、Codex 或 Claude Code。
- **新增 [Omnigent](agents/omnigent.md)**（`omnigent-ai/omnigent`，Apache-2.0）—— 同一个元 harness 思路，但收窄到单个开发者：在一个会话里跑多个 harness，跟着你在终端、浏览器、手机和桌面之间走，带策略和九家云沙箱供应商。自标 alpha。
- **新增 [Open Code Review](agents/open-code-review.md)**（`alibaba/open-code-review`，Apache-2.0）—— 阿里跑了两年的内部评审助手，开源版。在模型外面包一条确定性流水线，用召回换准确，还有一个直接跑在你现有 coding agent 大模型上的委派模式。

结构性影响：[agent harness 框架](comparisons/agent-harness-frameworks.md) 新增**元 harness**小节，把"运行 harness 的层"和"harness 本身"分开；[市场事件](../market-events.md) 记录了这个模式的出现；[能力矩阵](capabilities/matrix.md)、[主流格局](comparisons/mainstream-agent-landscape.md)、[编码自动化](use-cases/coding-automation.md) 都补上了新行。同时把 Grok Build 补进主流格局矩阵，并把市场事件按该页声明的"新的在前"重新排序。

## 2026-07-22 —— 路线地图与 Top-10 构成图

两张新的主页可视化（EN + zh），与 bump chart 同一套设计语言：

- **路线生态地图**（`assets/route-map-{en,zh}.svg`，由 `scripts/render-route-map.py` 生成）——把"先摊开"那张表画成真正的地图：12 条路线作为卡片、按四类决策分组，每张卡列出旗舰项目。嵌在两个主页路线区顶部；路线变化时手动重渲（playbook step 5）。
- **Top-10 构成图**（`assets/heat-composition-{en,zh}.svg`，由 `scripts/render-composition.py` 生成）——每周 Top-10 席位按层（agent / infra / skill）的堆叠柱状图，数据来自 `history.json` + `catalog.json`。skills 浪潮故事的量化形态；已接进 `publish` 每周自动刷新，并纳入 `validate.py` 的 SVG 新鲜度闸门。

## 2026-07-22 —— 能力矩阵、成本/benchmark、记忆方案页

三个纯新增的对比面，把地图推过"只看流行度"，且不动现有路线/覆盖结构：

- **新增 [能力矩阵](capabilities/matrix.md)**（EN + zh）——把九个[能力维度](capabilities/README.md)并排应用到约 40 个项目，按核心（●）/ 支持（◐）/ 有限（○）/ 非目标（—）打分，按路线分组。终于用起了此前定义却从未大规模应用的能力词表。
- **新增 [基准与计费](comparisons/benchmarks-and-billing.md)**（EN + zh）——前沿模型能力（Artificial Analysis 编码 agent 指数、SWE-Bench Pro），加上每个编码 agent 怎么收费（开源自带 / 订阅 / 按量额度 / 托管席位）。复用厂商 profile 里已确立的数字。
- **新增 [记忆方案对比](comparisons/memory-approaches.md)**（EN + zh）——把地图上带记忆的项目按*怎么*记分类（自编辑、被动语义、文件/关键词、代码知识图谱、个人数据树、长驻运行时），串起 jcode、MiMoCode、Letta、CodeGraph、OpenHuman、Hermes、Mercury。

两个对比页从 [comparisons/](comparisons/README.md) 链接；矩阵从 [capabilities/](capabilities/README.md) 链接。

## 2026-07-22 —— jcode 加入 harness 路线

- **新增 [jcode](agents/jcode.md) profile**（EN + zh）——这个 Rust 多会话 coding harness（`1jehuang/jcode`，MIT，10.6k）在进入每周增量前 10（#7）后，从候补转正为已收录 profile。它与 [Pi](agents/pi.md) 一起归入 **agent harness 框架** 路线，并接入 [harness 对比](comparisons/agent-harness-frameworks.md)（现为六个）、[选型矩阵](comparisons/mainstream-agent-landscape.md) 和 [编码自动化指南](use-cases/coding-automation.md)。覆盖数升至 55 个 profile；`catalog.json` 已把 jcode 标为已收录。

## 2026-07-16 —— 主页瘦身、厂商信息刷新、市场事件档案

- **README 重构降密度**：两个市场事件板块收成三条"市场脉搏"要点；50 行覆盖表折叠成四个可展开分组；热榜附注折叠；harness 表迁至 [comparisons/agent-harness-frameworks.md](comparisons/agent-harness-frameworks.md)；导航合并并新增排行入口。
- **厂商 profile 追平 2026 年 7 月**：Codex（7 月 9 日并入 ChatGPT 应用、GPT-5.6 驱动）、Claude Code（Fable 5 / Opus 4.8 模型演进）、Cursor、GitHub Copilot、GPT-5.5（发布后格局）。
- **新增 [Claude Fable 5](agents/claude-fable-5.md) profile**——Anthropic 的 Mythos 级加入前沿 agentic 模型路线。
- **新增 [market-events.md](../market-events.md)**（EN + zh）：结构性事件的长期档案，skills 浪潮数据已刷新。

## 2026-07-16 —— 排行体系扩建：趋势图、分类榜、垂类榜

- **每周排名趋势图（bump chart）**（`assets/heat-trend-{en,zh}.svg`），嵌入两个语言的主页和 [rankings/](rankings/README.md)。2026-04-11 以来的每个每周 top-N 窗口已从 git 历史回溯进 `scripts/history.json`；图表随每次发布自动重绘。
- **新增 [rankings/](rankings/README.md) 板块**（EN + zh 镜像）：Agent 榜、Agent 基础设施榜、Skill 榜，按当前 star 总量排序——存量视角，与主页按增量排序的热榜互补。
- **垂类排行**：agent 分为编程开发 / 通用助理 / 金融（[agent-verticals](rankings/agent-verticals.md)），skill 分为通用技能集 / 学术科研 / 金融 / 方法论（[skill-verticals](rankings/skill-verticals.md)）。
- **追踪仓库 23 → 42**：Claude Code、Aider、Cline、Continue、OpenHands、SWE-agent、mini-swe-agent、OpenHarness、Goose、AutoGPT、LangChain、LangGraph、CrewAI、LlamaIndex、n8n、Letta、Open Interpreter、LiteLLM、Flowise 加入每周 star 追踪，分类元数据在 `scripts/catalog.json`。
- **管线**：所有排行表格随发布自动重新生成；`validate.py` 新增历史文件与 README 热表的交叉校验，并拒绝过期图表。

## 2026-06-17 —— 每周更新自动化机制

`scripts/` 增加每周工具链：`fetch-stars.py`（star 抓取 + 快照）、`validate.py`（完整性闸门：链接、中英对等、热表同步）、`weekly-update.sh`（发布闸门——校验不通过一律不推送）、周三 playbook，以及每次 push 都跑的 CI 校验。

## 2026-06-11 —— 终端 Coding CLI 对比

新增对比页[终端 Coding CLI Agent 对比](comparisons/coding-cli-agents.md)；同期收录 Kimi Code、MiMoCode、CoStrict。

## 2026-05-23 —— Agent harness 框架路线

harness 框架拆为一级路线（Pi、OpenHands、SWE-agent、mini-swe-agent、OpenHarness），主页增加聚焦表。同周收录 OpenHuman、CodeGraph、CLI-Anything。

## 2026-05-19 —— 记录 `.claude/skills` 浪潮

skills 浪潮成为持续追踪的市场事件：curated 合集作为候补跟踪，框架端通过 Superpowers 的 profile 覆盖。

## 2026-04-24 —— 框架批次 + 像素风 banner

收录 Continue、CrewAI、AutoGPT、LlamaIndex、n8n、MemGPT；热度表加上更新时间戳和快照窗口；换上像素风 banner。

## 2026-04-11 —— 引入热度排行

第一份每周热度快照：按 star 增量排名的热门 agent 覆盖表。

## 2026-04-09 —— 项目启动

双语（EN + zh）agent 地图启动：路线分类、第一批 coding agent profile、对比页与用例脚手架。
