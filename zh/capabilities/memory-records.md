# 20 个 agent 的记忆到底怎么工作

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](memory-records.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../capabilities/memory-records.md)
[![Matrix](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E7%9F%A9%E9%98%B5-0d9488?style=for-the-badge&labelColor=0f766e)](matrix.md)

“有记忆”可以指每次对话都带上你的偏好，也可以指一份要 agent 主动去查的代码索引。本页逐个写清楚 20 个项目实际存什么、怎么用回来、能不能删。它们在[能力矩阵](matrix.md)里的记忆一栏原来都是 ●。

**怎么核实的：** 2026-12-28 阅读各项目当时公开的代码和官方文档，没有实际运行，所以看不出召回效果好不好。每条记录都写明了读过什么、没确认什么。字段含义见[证据记录](evidence-records.md)。

**怎么打分：** ● 要同时满足两点：记忆是项目自己主打的选用理由之一；默认就能用，或者自带完整做法、只需配置。只满足一点的给 ◐。按这个标准，13 个保留 ●，7 个改为 ◐。

## 一览

| 项目 | 记忆 | 记住什么 | 会自己带回对话吗 |
| --- | :-: | --- | --- |
| [claude-mem](#claude-mem) | ● | 工作笔记和会话摘要 | 会，会话开始时给索引 |
| [CodeGraph](#codegraph) | ● | 代码库 | 不会，由 agent 查询 |
| [CowAgent](#cowagent) | ● | 每日笔记和长期事实 | 会，加载主文件 |
| [DeerFlow](#deerflow) | ● | 关于用户的事实和摘要 | 会，有字数预算 |
| [GenericAgent](#genericagent) | ● | 流程、脚本和事实 | 只有索引会 |
| [Graft](#graft) | ● | 代码库和经验记录 | 会，靠 hook 带入匹配的笔记 |
| [Graphify](#graphify) | ● | 代码库和相关文档 | 不会，由 agent 查询 |
| [Hermes Agent](#hermes-agent) | ● | 简短笔记和过去的对话 | 会，加载全部简短笔记 |
| [Mastra](#mastra) | ● | 对话，其余要开启 | 该线程的最近 10 条消息 |
| [Letta (MemGPT)](#letta-memgpt) | ● | agent 自己编辑的文件和对话 | 会，加载核心文件 |
| [Mercury Agent](#mercury-agent) | ● | 关于主人的说法 | 会，每条消息 2 到 8 条 |
| [Nod](#nod) | ● | 关于主人的笔记和任务步骤 | 会，列出全部有效笔记 |
| [QwenPaw](#qwenpaw) | ● | 对话笔记和合并后的知识库 | 默认不会，由 agent 搜索 |
| [Agent Zero](#agent-zero) | ◐ | 事实和有效的解决办法 | 会，带入相近的记忆 |
| [LangGraph](#langgraph) | ◐ | 线程状态，以及你写入的数据 | 配置好后，只有线程状态会 |
| [MiMoCode](#mimocode) | ◐ | 项目事实和检查点 | 只在长会话重建上下文时 |
| [nanobot](#nanobot) | ◐ | 摘要和长期事实 | 会，加载核心文件 |
| [OpenHuman](#openhuman) | ◐ | 对话、文档和经验 | 有时会，用上一次查询的结果 |
| [QM](#qm) | ◐ | 按人、频道或群分开的事实 | 会，每轮带入相关事实 |
| [Understand Anything](#understand-anything) | ◐ | 代码库 | 不会，要调用 skill 或 MCP |

## claude-mem

资料页：[claude-mem](../agents/claude-mem.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 记录编码 agent 做了什么，由模型整理成简短的观察和会话摘要，下次会话开始时给出一份索引。 |
| `score` | ●：跨会话记忆就是整个产品。采集、存储、会话开始时注入、搜索和删除，在代码里都有。 |
| `scope` | 本地安装，默认开始采集。会运行一个后台进程，写笔记需要模型，默认通过 Claude。部分 agent 只能搜索。云同步是可选的。 |
| `source` | [Session-start selection](https://github.com/thedotmack/claude-mem/blob/main/src/services/context/ObservationCompiler.ts) · [Default settings](https://github.com/thedotmack/claude-mem/blob/main/src/shared/SettingsDefaultsManager.ts) · [Delete endpoints](https://github.com/thedotmack/claude-mem/blob/main/src/services/worker/http/routes/DataRoutes.ts) · [Search architecture](https://github.com/thedotmack/claude-mem/blob/main/docs/public/architecture/search-architecture.mdx) |
| `version` | v18.0.1（2026-12-28）；2026-12-28 读取主分支 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了会话开始时如何挑选、默认设置和本地删除的代码。采集步骤和搜索排序来自 README 和文档。没有查托管服务，也没有运行。 |
| `what_may_be_stored` | 观察（类型、标题、正文、事实、相关文件）、会话摘要、提示词和工具记录，存在本地 SQLite。自动采集会跳过 private 标签里的文字，主动保存则会保留。 |
| `what_may_enter_active_context` | 会话开始时，加入一份最多 50 条近期观察的精简索引和上一次摘要。完整记录要等 agent 主动去取。每次提问都附上匹配结果的功能默认关闭。 |
| `how_a_record_is_selected` | 会话开始时，按当前项目和 agent 取最新的观察，并按类型和概念筛选。搜索结合关键词和语义排序，两种索引都在 SQLite 里。 |
| `can_be_superseded_or_removed` | 可以。单条观察、摘要、提示词和会话都能通过本地 API 删除。过时的决定不会被抹掉：搜索可以把新版本排在前面，两条都保留。 |
| `recheck_condition` | 发布新的大版本，或者 50 条观察的默认值、逐次注入、删除接口有变化时。 |

## CodeGraph

资料页：[CodeGraph](../agents/codegraph.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 它记住的是代码库，不是对话：在本地 SQLite 里保存符号、调用关系和文件的图谱，之后任何会话都能查询。 |
| `score` | ●：索引一直留在磁盘上，之后每个会话都能用，重新连接时会和当前文件核对。这就是整个产品。它不保存决定、偏好或聊天记录。 |
| `scope` | 开源命令行工具和 MCP 服务器，按项目使用，先运行 `codegraph init`。不需要 key、云服务或另外的数据库。索引不进 git，每台电脑各有一份。 |
| `source` | [README: how the index stays current](https://github.com/colbymchenry/codegraph/blob/main/README.md) · [SQLite schema](https://github.com/colbymchenry/codegraph/blob/main/src/db/schema.sql) · [MCP server instructions](https://github.com/colbymchenry/codegraph/blob/main/src/mcp/server-instructions.ts) · [Index queries and deletes](https://github.com/colbymchenry/codegraph/blob/main/src/db/queries.ts) |
| `version` | v1.6.7（2026-11-30）；2026-12-28 读取主分支 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了表结构、删除语句、移除索引目录、服务器说明和工具定义的代码。文件监听和重连后的补齐来自 README。没有完整追踪排序代码，也没有运行。 |
| `what_may_be_stored` | 符号及其文件路径、行号范围、签名和说明，符号之间的关系，以及每个文件的哈希。没有哪张表保存对话、决定或用户笔记。 |
| `what_may_enter_active_context` | 调用 `codegraph_explore` 会返回匹配符号的源码、调用路径，以及哪些代码依赖它们。可选的提示词 hook 能在模型选第一个工具之前加入这些内容。 |
| `how_a_record_is_selected` | agent 发来问题，或者符号名和文件名。按名称和已索引的词匹配，不按语义；输出受文件数和字符数限制。 |
| `can_be_superseded_or_removed` | 可以。文件改动或消失后，对应记录会被替换或删除。`codegraph uninit` 会移除整个索引。单条事实不能手工编辑。 |
| `recheck_condition` | 新版本加入笔记或会话历史，或者改变默认的单一工具或自动同步时。 |

## CowAgent

资料页：[CowAgent](../agents/cowagent.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把对话总结成每日 Markdown 文件，每晚再合并进 `MEMORY.md`，新会话会加载它。agent 也能搜索更早的笔记。 |
| `score` | ●：README 开头就列出长期记忆、知识库和自我进化，代码也对得上：自动写每日摘要，默认每晚合并，并能用关键词加向量搜索旧笔记。 |
| `scope` | 自托管的 CowAgent，agent 模式，默认设置。文件和 SQLite 索引都在本地。关键词搜索单独就能用，向量搜索需要 embedding 服务。每晚合并需要一个可用的模型。 |
| `source` | [summarizer.py (daily notes, Deep Dream)](https://github.com/zhayujie/CowAgent/blob/master/agent/memory/summarizer.py) · [manager.py (search and ranking)](https://github.com/zhayujie/CowAgent/blob/master/agent/memory/manager.py) · [workspace.py (what is loaded)](https://github.com/zhayujie/CowAgent/blob/master/agent/prompt/workspace.py) · [Long-term Memory docs](https://github.com/zhayujie/CowAgent/blob/master/docs/memory/index.mdx) |
| `version` | 2.3.1，2026-12-16；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上摘要、每晚合并、搜索、提示词加载和配置的代码，以及记忆文档。没有运行。版本历史和撤销只读了文档。没有检查摘要质量。 |
| `what_may_be_stored` | 每日事件摘要，`MEMORY.md` 里的偏好、决定和事实，梦境日记，自我进化记录和知识页面。提示词要求 agent 不写入密钥；没有查代码里是否有过滤。 |
| `what_may_enter_active_context` | `MEMORY.md` 加载进系统提示词，只保留最后 200 行或 25,000 字节。每日笔记和知识页面只以搜索片段出现，或由 agent 自己打开。 |
| `how_a_record_is_selected` | agent 调用 `memory_search`，合并关键词和向量排名，旧的每日笔记按 30 天半衰期降权，最多返回 10 条。没有 embedding 服务时只用关键词。 |
| `can_be_superseded_or_removed` | 可以。每晚的任务会重写 `MEMORY.md`，提示词要求用新信息替换冲突的旧条目。agent 或用户都能改文件。文档说默认开启可撤销的版本历史，所以旧内容可能还留在里面。 |
| `recheck_condition` | 新版本改变 Deep Dream 的默认值、`MEMORY.md` 的加载上限或搜索排序时。 |

## DeerFlow

资料页：[DeerFlow](../agents/deer-flow.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 每轮聊天后，由模型提取关于用户的长期事实，并更新几份简短摘要；之后的对话会在字数预算内把它们放进系统提示词。 |
| `score` | ●：README 第一句就把记忆列为 DeerFlow 编排的三样东西之一。默认开启，写入前有检查，旧事实会复查，每条都能修改和删除。弱点是默认按可信度挑选，不看当前问题。 |
| `scope` | 自托管 2.x，默认的 DeerMem 后端，中间件模式。不需要另外的数据库或记忆服务，提取用你配置的模型。Mem0、Honcho 和 OpenViking 是可选后端，行为不同。 |
| `source` | [updater.py (write, correct, delete)](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/core/updater.py) · [prompt.py (selection for the prompt)](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/core/prompt.py) · [DeerMem config defaults](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/config.py) · [Long-Term Memory guide](https://github.com/bytedance/deer-flow/blob/main/docs/guide/memory.md) |
| `version` | v2.2.0，2026-11-04；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上更新、移除、删除和写入提示词的代码、默认配置和指南，主分支可能比 v2.2.0 新。没有运行。没有检查提取质量和可选后端。 |
| `what_may_be_stored` | 关于用户的长期描述性事实（默认最多 100 条），以及工作、个人背景、近期关注、思考方式和历史的摘要。只和当前任务有关的事实会被拒绝。项目对话可以另存项目事实。 |
| `what_may_enter_active_context` | 用户摘要加上选中的 agent 事实，默认约 2,000 token。在需要手动开启的工具模式下，只注入摘要，事实由模型用 `memory_search` 去取。 |
| `how_a_record_is_selected` | 按可信度排序，加到预算用完为止。更正类事实优先，另有 500 token 的额度。按当前问题排序的功能有，但默认关闭。 |
| `can_be_superseded_or_removed` | 可以。新事实能替换矛盾的旧事实；超过复查期（默认 90 天）的事实可能经模型复查后移除；到达上限时先丢可信度低的。用户可以修改、删除或清空。 |
| `recheck_condition` | 新版本改变默认记忆后端或模式，或把 `retrieval_relevance_enabled` 改为默认开启时。 |

## GenericAgent

资料页：[GenericAgent](../agents/generic-agent.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把有用的事实、流程和脚本写进本地文件。每个新会话都会加载一份简短索引，需要时 agent 再打开完整文件。 |
| `score` | ●：项目自己说，它靠保存下来的流程不断变强，而且索引始终会加载。局限是由模型决定存什么，也没有内置的语义搜索。 |
| `scope` | 自托管安装，默认文件，不需要额外服务或数据库。只有运行调度器时才会归档旧会话。记忆由用户自己的模型来写。 |
| `source` | [Memory loading and update tool (code)](https://github.com/lsdefine/GenericAgent/blob/main/ga.py) · [Memory rules the agent follows](https://github.com/lsdefine/GenericAgent/blob/main/memory/memory_management_sop.md) · [Session archive (code)](https://github.com/lsdefine/GenericAgent/blob/main/memory/L4_raw_sessions/compress_session.py) · [README: layered memory](https://github.com/lsdefine/GenericAgent/blob/main/README.md) |
| `version` | v0.3.0，2026-12-25 发布；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了加载索引、修改文件和归档会话的代码。存什么、选什么、删什么，大多靠写给模型的说明，代码并不强制。没有测试模型是否照做。 |
| `what_may_be_stored` | 确认过的环境事实、用户偏好、流程和可复用的脚本。规则要求模型不存猜测、临时值和容易查到的细节。调度器还能归档压缩后的旧会话。 |
| `what_may_enter_active_context` | 系统提示词里最多 5,000 个字符的索引，之后的某些轮次会再次加入。事实文件、流程和归档会话要由 agent 打开才会进入。 |
| `how_a_record_is_selected` | 模型读索引，按名字挑文件再打开。读过的记忆代码里没有自动排序，也没有语义搜索。 |
| `can_be_superseded_or_removed` | 可以。agent 通过精确替换一段文字来改文件，规则要求合并或删除过时条目，不留副本。用户可以直接改文件。没有发现自动过期。 |
| `recheck_condition` | 索引上限（`L1_LIMIT`）或 `start_long_term_update` 工具有变化，或项目加入自动保存或搜索索引时。 |

## Graft

资料页：[Graft](../agents/graft.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 它用一份各会话共用的代码地图来记住代码库。用 `trail` 命令时，还会保存简短的经验记录：定了什么、排除了什么、要注意什么。 |
| `score` | ●：代码地图和经验记录都会保留，hook 会把匹配的笔记带进后面的会话。仓库简介第一句就是“One shared memory for every coding agent on your team”，但 README 现在先讲决策收件箱，所以这一格评得比较勉强。 |
| `scope` | 经验记录需要 `trail` 命令（`@trailhq/trail-code`）并运行 `trail init`；旧的 `graft` 命令主要提供代码地图。hook 在 Claude Code 里最完整。基础地图不需要 key。 |
| `source` | [Learning format and storage](https://github.com/trailhq/Trail-Code/blob/main/src/notes/notes.ts) · [How learnings are matched](https://github.com/trailhq/Trail-Code/blob/main/src/notes/find-notes.ts) · [Prompt hook](https://github.com/trailhq/Trail-Code/blob/main/src/claude/prompt-hook.ts) · [Which learnings still count](https://github.com/trailhq/Trail-Code/blob/main/src/notes/learning-fields.ts) |
| `version` | 没有 GitHub 发布版。npm 上 `@trailhq/trail-code` 和 `@nanonets/graft` 都是 0.32.0（2026-12-24），主分支是 0.33.0；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了保存、匹配、替换和废弃经验记录的代码、会话和提示词 hook，以及地图刷新。没有查团队同步，也没有把已发布的 0.32.0 和主分支对比。 |
| `what_may_be_stored` | 代码结构存为 Markdown 卡片和一个图谱文件。经验记录存为 Markdown，含标题、作者、日期、涉及的文件和正文，放在 `.trail/learnings/`，个人的放在用户目录。对话记录不会存成经验记录。 |
| `what_may_enter_active_context` | 会话开始时给出概览和长期有效的经验记录。每次提问可能带入匹配的笔记和代码位置，打开文件时可能带入与它有关的笔记。 |
| `how_a_record_is_selected` | 按笔记与提问共有的词、与代码结果共有的文件打分，要过最低分，默认每次取最好的两条。 |
| `can_be_superseded_or_removed` | 可以。新笔记能替换旧笔记，`trail forget` 会把一条标为停用，旧文件仍留在磁盘上。地图卡片会重建，源文件已删除的卡片会移除。 |
| `recheck_condition` | README 或安装包去掉代码地图或经验记录，或 0.33.0 之后的版本改动 `trail note`、`trail forget` 命令时。 |

## Graphify

资料页：[Graphify](../agents/graphify.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把代码库和相关文档记成一份图谱，供之后的会话查询。可选的一层还会保存问过的问题、答案，以及答案有没有用。 |
| `score` | ●：图谱文件会保留，可以共享，并在各会话重复使用，README 把这列为用途之一。可选的问答记录还能记住一部分过去的工作。 |
| `scope` | 开源的本地软件包。处理代码不需要模型或 key，处理文档和图片需要模型。图谱通过命令、监听模式或 git hook 刷新。保存答案是可选的。 |
| `source` | [Work memory code](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/reflect.py) · [Saving a result](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/ingest.py) · [Graph query code](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/serve.py) · [Docs: record useful findings](https://docs.graphify.com/guides/work-memory) |
| `version` | v0.9.137（2026-12-28）；2026-12-28 读取 v8 分支 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了保存结果、生成经验、查询输出和移除已删来源的代码，以及 Claude skill 的说明。打分只追踪了一部分。没有查 Graphify Cloud，也没有运行。 |
| `what_may_be_stored` | 代码和文档里的节点与关系，存在 `graphify-out/graph.json`。保存的结果是 Markdown 文件，含问题、答案、引用的节点、是否有用和更正。 |
| `what_may_enter_active_context` | agent 执行查询时，结果才会进入上下文。hook 只提醒图谱存在。skill 要求 agent 在用图谱前先读经验文件。 |
| `how_a_record_is_selected` | 用查询词给节点打分，再在 token 预算内顺着关系向外扩展。经验按效果和时间加权，一个来源要有两次有用的结果才会被优先。 |
| `can_be_superseded_or_removed` | 可以。重建会覆盖图谱，并去掉已删除的文件。新的结果比旧的权重高。卸载时加 `--purge` 会删除输出目录。读过的文件里没有找到删除单条已存答案的命令。 |
| `recheck_condition` | 发布 1.0，或新版本自动加载经验文件、改变已存结果的打分方式时。 |

## Hermes Agent

资料页：[Hermes Agent](../agents/hermes-agent.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 保存两个小文本文件，一个是 agent 笔记，一个关于用户，每个新会话都会加载。过去的对话也会保存，可以搜索。 |
| `score` | ●：记忆默认开启，每个新会话都会加载，还能搜索过去的完整对话，README 开头就讲它。局限是容量小且固定，存什么要靠模型自己决定。 |
| `scope` | 自托管安装的内置记忆，默认开启，不需要额外服务或数据库。每个 agent 配置各有一份。外部记忆服务是可选插件，没有评估。 |
| `source` | [Memory file store (code)](https://github.com/NousResearch/hermes-agent/blob/main/tools/memory_tool_store.py) · [Session search tool (code)](https://github.com/NousResearch/hermes-agent/blob/main/tools/session_search_tool.py) · [Default settings (code)](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/config_defaults.py) · [Persistent memory guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) |
| `version` | v1.1.2，2026-12-28 发布；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了文件存储、记忆工具说明、默认设置、会话搜索工具的开头部分和指南。后台整理的时间安排来自指南和设置，没有读对应代码。没有运行。 |
| `what_may_be_stored` | 关于用户、环境和约定的简短笔记：默认笔记 2,200 个字符，用户资料 1,375 个字符。命中威胁特征的内容会被拒绝。对话另存在本地 SQLite。 |
| `what_may_enter_active_context` | 两个文件的全部内容，以会话开始时的快照为准。之后在别处的改动，会随下一条消息附上简短说明。过去的对话只有在 agent 搜索时才进入。 |
| `how_a_record_is_selected` | 两个文件不排序，全部加载。过去的对话用全文搜索查找，定时任务产生的会话排在用户自己的会话后面。 |
| `can_be_superseded_or_removed` | 可以。agent 能修改或移除条目，用户能改文件或用 `journey` 命令。文件满了以后，腾出空间前无法新增。会话可以删除，自动清理默认关闭。 |
| `recheck_condition` | 默认字符上限、`memory_enabled` 或会话开始快照的做法有变化，或外部服务成为默认时。 |

## Mastra

资料页：[Mastra](../agents/mastra.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 保存对话，还可以维护用户资料、按语义搜索旧消息，或把长线程压缩成带日期的笔记。这些都是 Mastra agent 可以直接选用的功能。 |
| `score` | ●：README 把对话历史和记忆列在“上下文管理”这项主要功能下。自带几种完整的记忆方式，写入、召回和加入提示词都已做好，开发者主要是做配置。默认只用同一线程的最近消息，其余要手动开启。 |
| `scope` | 给 agent 配了 `@mastra/memory` 的 Memory 对象，并有存储数据库。默认用最近 10 条消息。工作记忆、语义召回和观察式记忆默认关闭；语义召回还需要向量库和 embedding 模型。 |
| `source` | [Docs: Memory overview](https://mastra.ai/docs/memory/overview) · [Docs: Observational memory](https://mastra.ai/docs/memory/observational-memory) · [Memory package source](https://github.com/mastra-ai/mastra/blob/main/packages/memory/src/index.ts) · [Default options in core](https://github.com/mastra-ai/mastra/blob/main/packages/core/src/memory/memory.ts) |
| `version` | `@mastra/core` 1.91.0，2026-12-18（`@mastra/memory` 1.45.0，2026-12-17）；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上默认选项、召回、工作记忆和删除的代码。工作记忆规则、语义召回和观察式记忆主要读的是文档。没有运行，也没有确认压缩质量和各个数据库适配器。 |
| `what_may_be_stored` | 按线程和用户保存用户消息、agent 回复和工具结果。开启后还有：用户或任务资料、消息向量，以及由后台模型写的带日期观察和反思。 |
| `what_may_enter_active_context` | 默认是该线程的最近 10 条消息。开启后还有资料和匹配的旧消息。观察式记忆会用笔记代替较早的原始消息。 |
| `how_a_record_is_selected` | 历史消息按线程内的时间先后选取。语义召回按相似度排序，默认范围是同一用户的所有线程。工作记忆整份加载。观察默认只留在各自的线程里。 |
| `can_be_superseded_or_removed` | 消息和线程可以通过 API 删除，工作记忆会被重写或合并。删除线程会一并清除它的观察；删除单条消息的代码里没有对应步骤，所以由它生成的笔记可能还在。 |
| `recheck_condition` | `@mastra/core` 的 `memoryDefaultOptions` 有变化，例如观察式记忆成为默认，或发布新的大版本时。 |

## Letta (MemGPT)

资料页：[Letta (MemGPT)](../agents/memgpt.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 每个 agent 有自己的记忆：带版本管理、由 agent 自己编辑的 Markdown 文件，加上可搜索的对话历史。同一个 agent 的所有对话共用这份记忆。 |
| `score` | ●：记忆是这个产品的主要目的。核心文件会加载进每个新的系统提示词，agent 能改写它们，后台进程还能根据过去的对话更新它们。 |
| `scope` | 本记录讲的是当前产品 Letta Code（`letta-ai/letta-code`）。`letta-ai/letta` 仓库现在只指向它，旧服务器已停用。可以不注册、在本地使用，也可以用默认的 Letta Cloud。 |
| `source` | [Docs: MemFS](https://docs.letta.com/concepts/memfs) · [Docs: Memory and dreaming](https://docs.letta.com/configuration/memory) · [How memory enters the system prompt](https://github.com/letta-ai/letta-code/blob/main/src/backend/local/system-prompt-compilation.ts) · [letta-ai/letta README on the move](https://github.com/letta-ai/letta/blob/main/README.md) |
| `version` | letta-code v0.34.127，2026-12-28；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了本地生成提示词、记忆格式、触发反思的代码、记忆提示词和文档。没有运行。Letta Cloud 的服务器代码不在这个仓库里，也没有确认能否删除对话。 |
| `what_may_be_stored` | agent 身份、用户偏好、项目事实、工作规则、参考文件和 skills，都以文件保存。消息历史自动保存。提示词要求 agent 不存密钥，但这只是要求，不是保证。 |
| `what_may_enter_active_context` | 记忆根目录下的全部 Markdown 文件，默认上限 65,536 个字符，加上其他文件所在目录的列表，还有最近的消息和更早消息的摘要。 |
| `how_a_record_is_selected` | 根目录文件总是加载。其他文件由 agent 顺着索引文件或用文件搜索去打开，没有内置的语义搜索。过去的消息另外搜索，本地 agent 只能按文字搜。 |
| `can_be_superseded_or_removed` | 可以。agent、后台反思进程或用户都能修改或删除文件，提交后对之后的提示词生效。Git 会保留旧内容。agent 不能改自己的消息历史。 |
| `recheck_condition` | letta-code 的记忆目录格式或默认反思触发方式改变，或 `letta-ai/letta` 重新有新代码时。 |

## Mercury Agent

资料页：[Mercury Agent](../agents/mercury-agent.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把关于主人的说法（称为 belief）存进本地 SQLite，附上依据和会衰减的可信度，并把相关的加进每条消息。保存的聊天可以另外搜索。 |
| `score` | ●：默认开启，每轮之后学习，每条消息之前召回，并记录哪些说法被替换或互相矛盾。README 把它列为选用本产品的主要理由之一。 |
| `scope` | 自托管服务，开启 Second Brain（默认开启）。学习要调用模型。语义搜索需要带 embedding 的服务或本地 Ollama，否则只用关键词。 |
| `source` | [Belief store (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/memory/beliefs.ts) · [Learning rules (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/learning/extract.ts) · [Recall and clearing (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/memory/user-memory.ts) · [Second Brain reference](https://github.com/cosmicstack-labs/mercury-agent/blob/main/website/docs/reference/second-brain.mdx) |
| `version` | v1.5.7，2026-12-24 发布；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了 belief 的存储、召回、学习提示词和开关设置。每小时复查的安排和聊天搜索的限制来自参考文档。没有测试学习质量。 |
| `what_may_be_stored` | 从主人的话里提取的事实、偏好、工作习惯、目标、项目和人际关系，以及部分事件。规则要求模型跳过密码和密钥，代码也会丢弃看起来像密钥的内容。 |
| `what_may_enter_active_context` | 每次提示词里有一段关于主人的简介，加上 2 到 8 条与消息相关的 belief；当天 token 预算用得越多，条数越少。更早的聊天只能通过搜索工具进入。 |
| `how_a_record_is_selected` | 关键词匹配与语义最接近的结果合并（有 embedding 时）。在两个会话里出现过或经确认的排在前面，可信度低的不用。 |
| `can_be_superseded_or_removed` | 可以。更正会替换旧 belief 并链接到新的。忘掉一条只是隐藏，数据库里那一行还在；清空全部记忆才会删掉这些行。原始聊天要另外删除。 |
| `recheck_condition` | “忘掉”开始真正删除数据、Second Brain 不再默认开启，或存储不再用本地 SQLite 时。 |

## Nod

资料页：[Nod](../agents/nod.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 根据主人自己的消息，保存关于主人的简短笔记，用在之后的聊天里。做过的任务还会存成可重复使用的步骤。 |
| `score` | ●：README 专门用一节讲记忆，代码也对得上：默认开启保存，笔记带有来源消息，每小时整理一次，每条都能更正、归档或忘掉。 |
| `scope` | 自托管或桌面版 Nod，每台服务器一位主人，默认开启保存。笔记存在 Nod 自己的数据库里。写笔记需要连接模型，为请求挑选笔记则不需要。 |
| `source` | [memory.ts (store, edit, forget)](https://github.com/n8n-io/nod/blob/main/src/server/memory.ts) · [memory-ops.ts (write checks, replacing)](https://github.com/n8n-io/nod/blob/main/src/server/memory-ops.ts) · [memory-recall.ts (ranking)](https://github.com/n8n-io/nod/blob/main/src/server/memory-recall.ts) · [How memory works](https://nod.n8n.io/docs/how-it-works/memory/) |
| `version` | nod-v0.11.4，2026-12-24；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上笔记存储、写入检查、每小时学习、排序限制的代码和文档。没有运行。没有核对 README 里的记忆测试分数。学到的 skill 只读了文档。 |
| `what_may_be_stored` | 关于主人、偏好、人物、日常安排和经验的笔记，每条最多 4,000 个字符，总共 256 KiB；还有学到的任务步骤，以及根据已发 Gmail 总结的写作风格。检测到的密钥会被拒绝，敏感话题要先同意或主动要求。 |
| `what_may_enter_active_context` | 提示词里列出所有有效笔记，不确定的会标明。一次请求还可能带入匹配的笔记和当前对话的较早消息。已归档的笔记和重置过的对话不会进入。 |
| `how_a_record_is_selected` | 所有有效笔记都会列入。每次请求由代码（不用模型）按共有的词、名字和日期排序，最多取 12 条笔记和 30 条消息；做统计和比较时各最多 100 条。 |
| `can_be_superseded_or_removed` | 可以。更正会归档旧笔记并链接到新的。主人可以修改、归档、恢复或忘掉笔记，忘掉时归档版本也一起删除。到达容量上限时，先丢最早归档的。 |
| `recheck_condition` | 新版本改变 256 KiB 上限、不再把所有笔记列进提示词，或加入团队共享记忆时。 |

## QwenPaw

资料页：[QwenPaw](../agents/qwenpaw.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把对话里有用的部分存成 Markdown 笔记，每天合并进长期知识库。agent 可以搜索两者，也能查过去的对话原文。 |
| `score` | ●：README 把“从不遗忘”列为主要功能。记笔记、每日合并、搜索笔记和查找过去的对话都默认开启。弱点是召回通常要靠 agent 自己去搜。 |
| `scope` | 自托管 QwenPaw，默认的 ReMeLight 后端，在同一个进程里运行。除了模型，不需要额外的数据库或 key。向量搜索和每次请求前的自动搜索默认关闭。每个 agent 各有记忆。 |
| `source` | [ReMeLight memory manager](https://github.com/agentscope-ai/QwenPaw/blob/main/src/qwenpaw/agents/memory/reme_light_memory_manager.py) · [config.py (defaults)](https://github.com/agentscope-ai/QwenPaw/blob/main/src/qwenpaw/config/config.py) · [ReMe merge step (tag v0.4.2.0, the version QwenPaw pins)](https://github.com/agentscope-ai/ReMe/blob/v0.4.2.0/reme/steps/evolve/dream/integrate.yaml) · [Long-Term Memory docs](https://github.com/agentscope-ai/QwenPaw/blob/main/website/public/docs/memory.en.md) |
| `version` | v2.3.1.post1，2026-12-25；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上 QwenPaw 的记忆管理、默认值、提示词和历史清理代码，以及所用 ReMe 0.4.2.0 的笔记和合并说明。没有运行。ReMe 的搜索排序来自 QwenPaw 的配置和文档，没有读 ReMe 的代码。 |
| `what_may_be_stored` | 记录事实、决定、进展和流程的会话笔记，`digest/` 里的合并笔记，以及手工编辑的 `MEMORY.md`。来源对话也会保存，完整的逐轮历史默认保留 30 天。 |
| `what_may_enter_active_context` | 系统提示词里只有怎么使用记忆的说明，没有笔记本身。`MEMORY.md`、笔记片段和过去的对话，在 agent 读取或搜索时进入。可选的自动搜索默认最多加入 2 条。 |
| `how_a_record_is_selected` | agent 调用 `memory_search`，按关键词给笔记段落排序，设置了 embedding 模型时再加语义，默认返回 5 条。`MEMORY.md` 不在搜索范围内。过去的对话用 `recall_history` 搜索。 |
| `can_be_superseded_or_removed` | 可以。每日合并能更正笔记或标为有矛盾，但说明要求它多增少删。用户可以改 Markdown 文件。逐轮历史默认 30 天后清除。没有查明有没有专门的“忘掉”命令。 |
| `recheck_condition` | 自动搜索记忆改为默认开启、默认后端改变，或 QwenPaw 换用更新的 ReMe 版本时。 |

## Agent Zero

资料页：[Agent Zero](../agents/agent-zero.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 每轮对话后，把长期有用的事实和有效的解决办法存进本地向量索引；之后聊天时检索这个索引，把相近的记忆加进提示词。 |
| `score` | ◐（原为 ●）：保存和召回都自动进行，默认开启，还有可以修改记忆的面板。但 README 现在主打“一台完整的 Linux 电脑”，记忆主要在介绍项目时提到，官方的记忆指南也说需要人工打理。 |
| `scope` | 自托管安装里的内置记忆插件，默认开启，使用本地 FAISS 索引。需要一个辅助模型和一个 embedding 模型。每个项目默认有独立的记忆。没有评估插件市场里的插件。 |
| `source` | [Automatic recall (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/extensions/python/message_loop_prompts_after/_50_recall_memories.py) · [Merging and replacing memories (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/helpers/memory_consolidation.py) · [Memory store (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/helpers/memory.py) · [Default settings](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/default_config.yaml) |
| `version` | v2.16，2026-11-17 发布；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了召回、保存、记忆工具、默认设置和索引的代码，合并记忆的代码只读了一部分。没有查明默认的 embedding 模型，也没有测试召回质量。主分支可能比 v2.16 新。 |
| `what_may_be_stored` | 长期的用户偏好、项目事实和限制，以及问题和对应的解决办法，由辅助模型挑选。agent 也可以用记忆工具保存任意文字，知识文件会被导入。 |
| `what_may_enter_active_context` | 默认最多五条记忆和三条解决办法，加进提示词时会注明可能不相关。agent 还可以用工具再取。 |
| `how_a_record_is_selected` | 用当前消息和最近的对话，与已存文字比较相似度，门槛为 0.7。第一步执行一次，之后每三步一次。另有一道模型复核，默认关闭。 |
| `can_be_superseded_or_removed` | 可以。新记忆与旧记忆相近时，由模型决定合并、替换、更新、都保留或跳过。agent 可以按编号或按查询删除，用户可以在面板里修改或删除。 |
| `recheck_condition` | `memory_recall_enabled` 或 `memory_memorize_enabled` 的默认值改变、内置记忆插件被替换，或 README 重新把记忆当作主要功能时。 |

## LangGraph

资料页：[LangGraph](../agents/langgraph.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 提供两块基础件：checkpointer 保存单个对话线程的状态，store 跨线程保存数据。长期存什么、什么时候用，由开发者决定。 |
| `score` | ◐（原为 ●）：配置好之后，线程状态的保存和恢复很可靠。但长期记忆只是一个存储接口：提取、更新、召回和加进提示词，都要开发者自己写代码。两部分默认都没有接上。README 确实把记忆列为核心优势，所以两个条件满足一个。 |
| `scope` | Python 库 `langgraph`。编译时要传入 checkpointer 和 store，内存版重启后数据就没了。LangChain 的 Agent Server 会自己配好持久化。没有查 LangGraph.js。 |
| `source` | [Docs: Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) · [Docs: Stores](https://docs.langchain.com/oss/python/langgraph/stores) · [Store interface](https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint/langgraph/store/base/__init__.py) · [Postgres store](https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint-postgres/langgraph/store/postgres/base.py) |
| `version` | 1.3.6，2026-12-22；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了 store 接口、内存版和 Postgres 版 store、内存版 checkpointer、编译函数的参数，以及文档。没有运行。Postgres 和 SQLite 的 checkpointer、第三方 store 和 Agent Server 没有读代码。 |
| `what_may_be_stored` | Checkpointer：一个线程的图状态，状态里有消息就包括消息。Store：开发者按命名空间和键写入的任意字典，例如用户偏好。 |
| `what_may_enter_active_context` | 同一线程再次运行时，从已保存的状态开始，哪些消息给模型看由开发者的节点决定。Store 里的内容，只有开发者的代码取出并加入后，模型才看得到。 |
| `how_a_record_is_selected` | Checkpoint：按线程编号取最新的，或指定某一个。Store：按键精确读取，或按命名空间加筛选条件，默认最多 10 条。语义搜索需要配置 embedding。 |
| `can_be_superseded_or_removed` | Store：写入同一个键会替换旧值，也能删除，Postgres 版支持过期时间。Checkpoint：可以删除整个线程。没有发现自动处理矛盾事实的功能。 |
| `recheck_condition` | LangGraph 加入内置的提取或自动召回长期记忆，或发布 2.0 时。 |

## MiMoCode

资料页：[MiMoCode](../agents/mimocode.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把项目事实、全局偏好和会话检查点存成本地 Markdown 文件，并建全文索引。agent 可以在之后的会话里搜索；长会话重建上下文时会加载它们。 |
| `score` | ◐（原为 ●）：设计很完整，但主分支在 2026-12-26 把记忆改成了需要手动开启。即使开启，新会话拿到的也只是文件路径和搜索说明，不是记住的内容。最新发布版仍默认开启。 |
| `scope` | MiMo Code 命令行工具，本地文件和 SQLite，不需要额外服务。主分支：除非设置 `MIMOCODE_ENABLE_MEMORY=1`，否则关闭。v0.1.18 早于这个开关，默认开启。 |
| `source` | [Memory switches in flag.ts](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/flag/flag.ts) · [Memory search service](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/memory/service.ts) · [Checkpoint writer and context rebuild](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/session/checkpoint.ts) · [README, Persistent Memory](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/README.md) |
| `version` | v0.1.18，2026-11-27；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上开关、搜索、索引、检查点、系统提示词和 dream 的代码，以及 v0.1.18 里的开关。没有运行。没有确认模型是否照提示词写入，也没有确认删除会话后文件会怎样。 |
| `what_may_be_stored` | `MEMORY.md` 里的项目背景、用户规则、架构决定和长期事实，还有全局偏好、会话检查点、笔记和任务进度。写检查点的提示词还要求照抄精确的值，包括 API token 和密钥。 |
| `what_may_enter_active_context` | 重建上下文时：检查点、项目记忆、笔记、全局记忆和最近的用户消息，各有 token 上限。其他时候只有搜索片段和 agent 自己打开的文件。 |
| `how_a_record_is_selected` | 搜索匹配任意一个查询词，用 BM25 排序，默认返回 10 条，并去掉弱匹配。可以按范围和类型筛选。这部分代码里没有 embedding 搜索。重建时加载固定文件，不用搜索结果。 |
| `can_be_superseded_or_removed` | 可以，直接修改或删除 Markdown 文件，索引会跟着更新或移除。`/dream` 命令让模型合并重复、移除过时条目。记忆工具本身只能搜索。 |
| `recheck_condition` | v0.1.18 之后的第一个发布版，看记忆是否默认关闭；或 `flag.ts` 里的 `MIMOCODE_ENABLE_MEMORY` 有变化时。 |

## nanobot

资料页：[nanobot](../agents/nanobot.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把较早的聊天总结到文件里，再由名为 Dream 的定时任务编辑长期 Markdown 文件，其中核心文件每次对话都会加载。 |
| `score` | ◐（原为 ●）：记忆确实有，也默认开启，但不是主打：README 现在主推快速的自托管工作区，记忆只是一个文档链接。旧笔记没有排序检索，要由 agent 打开文件或按文字搜索。 |
| `scope` | 自托管 nanobot，默认设置。Dream 默认开启，每 2 小时一次，只在 gateway 运行时执行，用你的模型。不需要额外数据库。同一个实例里的所有话题和项目共用一份记忆。 |
| `source` | [memory.py (store, history, Dream input)](https://github.com/HKUDS/nanobot/blob/main/nanobot/agent/memory.py) · [context.py (what is loaded)](https://github.com/HKUDS/nanobot/blob/main/nanobot/agent/context.py) · [Dream instructions](https://github.com/HKUDS/nanobot/blob/main/nanobot/templates/agent/dream.md) · [Memory docs](https://github.com/HKUDS/nanobot/blob/main/docs/memory.md) |
| `version` | v0.5.1，2026-12-14；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上记忆存储、Dream 执行、提示词生成、默认配置、Dream 和记忆 skill 的说明，以及文档。没有运行。Dream 保留什么取决于模型，回滚命令只读了文档。 |
| `what_may_be_stored` | `history.jsonl` 里较早对话的摘要，以及记录 agent 规则、用户事实、关键事实和主题 wiki 的 Markdown 文件。Dream 还可能写 skill。说明要求不存密钥，没有查代码里是否有过滤。 |
| `what_may_enter_active_context` | `SOUL.md`、`USER.md` 和 `MEMORY.md` 加载进系统提示词，再加当前会话的摘要。wiki 页面和历史文件只有 agent 去读才会进入。 |
| `how_a_record_is_selected` | 核心文件整份加载，不排序。其余的由 agent 顺着 `MEMORY.md` 或 wiki 索引里的链接去找，或在 `history.jsonl` 里按文字搜索。读过的文件里没有 embedding 或排序搜索。 |
| `can_be_superseded_or_removed` | 可以。说明要求 agent 和 Dream 就地替换过时事实，用户也能改文件。Dream 的改动存在 Git 里可以回滚，所以旧内容可能还在。历史超过 1,000 条会裁剪。 |
| `recheck_condition` | 新版本给 wiki 或历史加上排序或 embedding 搜索，或改变 Dream 默认值时。 |

## OpenHuman

资料页：[OpenHuman](../agents/openhuman.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 把对话、文档和简短的经验存进独立的记忆服务 CortexDB。agent 可以搜索，最近的搜索结果也可能自动加进当前这一轮。 |
| `score` | ◐（原为 ●）：记忆覆盖面广，也确实可用，但没有登录或 CortexDB key 时是关闭的。主分支的自动召回用的是上一次查询的结果，一分钟后过期，所以第一轮可能什么都没有。README 把内置记忆当作主要卖点，还说开箱即用，但代码并非如此，所以两个条件只满足一个。 |
| `scope` | 主分支，比最近的发布版新。需要登录厂商的托管服务，或用自己的 CortexDB 和 key。纯本地模式要求 CortexDB 在同一台电脑上。否则记忆关闭。 |
| `source` | [Memory module notes, in the source folder](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/README.md) · [Automatic recall (code)](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/lifecycle/prefetch.rs) · [Deletion queue (code)](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/deletion.rs) · [Privacy page: where memory is stored](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-and-security.md) |
| `version` | v0.64.15，2026-10-09 发布（主分支有后续改动）；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了选择引擎、自动召回、删除的代码，TinyMemory 库的一部分，以及文档。v0.64.15 没有这个缓存召回文件，它的说明写的是每轮之前召回。没有读 CortexDB 自己的排序和删除代码。 |
| `what_may_be_stored` | 对话（工具结果只留一行）、文档和同步的来源、经验，以及服务据此形成的看法。文档说发送前会去掉密钥和个人标识，工具参数从不保存。 |
| `what_may_enter_active_context` | 缓存里有已完成的结果时，加入一份记忆包，含经验、文档和较早的对话，默认约 1,200 token。agent 也能用记忆工具搜索。 |
| `how_a_record_is_selected` | CortexDB 按问题给条目排序。记忆包依次放入经验、文档、本 agent 的历史、其他 agent 的对话，超出时从最后一组开始裁。 |
| `can_be_superseded_or_removed` | 可以逐条、按来源或全部删除，服务连不上时会排队。没有查明能否直接修改一条经验：工具只提供 learn 和 forget，更正会存成新的经验。 |
| `recheck_condition` | v0.64.15 之后的第一个发布版，或本地记忆引擎回归，或自动召回默认等待当前消息时。 |

## QM

资料页：[QM](../agents/qm.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 从对话里提取事实，存进每个人、频道或群各自的笔记本，之后的对话会带回相关内容。笔记本存在部署方自己的 Postgres 里。 |
| `score` | ◐（原为 ●）：保存和召回都自动进行，默认开启，按人或房间分开存，每晚整理。但 README 主打的是全公司共用一个 agent，记忆只是每个人或房间各自拥有的几样东西之一。 |
| `scope` | 自托管 QM，带 Postgres 数据库和模型 key，默认用内置笔记本。按语义排序需要组织选定 embedding 模型，外部记忆服务是可选的。 |
| `source` | [Memory module guide](https://github.com/yc-software/qm/blob/main/src/memory/INDEX.md) · [Notebook logic](https://github.com/yc-software/qm/blob/main/src/memory/memory-service.ts) · [Automatic fact capture](https://github.com/yc-software/qm/blob/main/src/memory/strategies/per-turn.ts) · [Recall ranking](https://github.com/yc-software/qm/blob/main/src/memory/semantic-recall.ts) |
| `version` | 核心 v0.1.20，2026-11-26（最新发布是 desktop-v0.1.16，2026-12-17）；2026-12-28 读取 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了主分支上采集、笔记本、Postgres、召回、策略和整理的代码，信息披露规则和外部服务来自模块指南。没有运行，也没有确认提取质量和外部服务。 |
| `what_may_be_stored` | 由模型从对话里提取的简短事实：偏好、项目、决定、谁负责什么和长期指示，带来源和敏感度标签。提示词要求排除密钥和琐事。频道里没有叫它的消息也可能被采集。用户可以要求它保存。 |
| `what_may_enter_active_context` | 每轮最多 6,000 个字符的召回事实，来自这个对话有权读取的笔记本。同一会话刚采集的不会放进来。agent 也可以用工具搜索或阅读笔记本。 |
| `how_a_record_is_selected` | 设置了 embedding 模型时，按与消息和近期对话的相似度排序；没有设置或出错时，最新的在前。搜索工具要求每个查询词都出现。 |
| `can_be_superseded_or_removed` | 可以。agent 能按编号修改或删除事实，每晚的任务让模型合并重复、去掉过时的。删除只是标记，笔记本代码里没有看到永久抹除。 |
| `recheck_condition` | 核心 v0.1.20 之后的发布版，或 `src/memory/policy.ts` 里默认的召回或采集模式有变化时。 |

## Understand Anything

资料页：[Understand Anything](../agents/understand-anything.md)

| 字段 | 值 |
| --- | --- |
| `claim` | 它记住的是代码库，不是对话：把文件、函数和关系存成带文字摘要的图谱，人和 agent 之后的会话都能打开。 |
| `score` | ◐（原为 ●）：图谱建好后会保留，后面的会话都能查询，满足第二个条件。第一个不满足：README 主打的是帮人读懂代码库，没有把它当记忆来介绍。也没有 hook 会把图谱内容带进会话。 |
| `scope` | 开源插件和 skills，运行 `/understand` 之后可用，用的是所在 agent 的模型。MCP 服务器要从仓库自己构建。更新 hook 需要 Claude Code 或 Devin 插件。 |
| `source` | [Graph storage](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/core/src/persistence/index.ts) · [Context selection](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/src/context-builder.ts) · [Session-start check](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/hooks/session-start-stale-check.mjs) · [Incremental update](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand/prepare-incremental.mjs) |
| `version` | v2.10.6（2026-12-17）；2026-12-28 读取主分支 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`：读了保存、搜索、挑选上下文、会话开始 hook 和清理的代码，以及聊天 skill 和 MCP 的 README。没有检查生成摘要的质量，也没有运行。 |
| `what_may_be_stored` | 节点（名称、类型、路径、行号范围、摘要、标签），加上关系、分层和导览，以 JSON 存在项目的 `.ua` 目录。不记录对话。 |
| `what_may_enter_active_context` | 调用 skill 或 MCP 服务器时，加入匹配的节点、相连的节点和源码片段。会话开始时，hook 只提醒更新，而且要先开启自动更新。 |
| `how_a_record_is_selected` | 关键词搜索（BM25+，带模糊匹配）最多选 15 个节点，再按关系类型和权重加入最多 15 个相连节点，默认控制在约 3,500 token 内。 |
| `can_be_superseded_or_removed` | 可以。更新会替换有改动的文件的节点，去掉已删除文件的节点。JSON 可以手工修改或删除。读过的文件里没有找到移除单条记录的命令。 |
| `recheck_condition` | 自动更新成为默认，或有 hook 开始在会话开始时加载图谱内容时。 |
