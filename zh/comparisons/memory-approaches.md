# Agent 记忆方案对比

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](memory-approaches.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/memory-approaches.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

记忆是把"无状态工具"和"真正懂你项目或你生活的 agent"分开的那根轴。整个 2026 年，它成了本图上最响的差异点之一——[Letta](../agents/memgpt.md) 整个围着它建，[claude-mem](../agents/claude-mem.md) 给没有记忆的 agent 加上记忆，几个自托管运行时也主打它。每个项目存什么、怎么用回来、能不能删，见[20 个 agent 的记忆到底怎么工作](../capabilities/memory-records.md)。

但"有记忆"这句话，藏起来的比它说出来的多。这些项目说的"记忆"根本不是一回事。本页按它们*怎么*记来分类，好让你把机制对上你真正需要持久化的东西。

## 七种方案一览

| 方案 | 怎么记 | 代表 | 你需要持久化什么时选它 |
| --- | --- | --- | --- |
| 自编辑托管记忆 | agent 自己编辑记忆文件，用 git 保存历史；核心文件始终在提示词里 | [Letta (MemGPT)](../agents/memgpt.md) | 由 agent 自己策展的长期对话状态 |
| 被动召回 | 自动采集，不用调工具就会带回来：jcode 由远程模型挑选相关记忆，claude-mem 在会话开始时显示近期观察记录的索引 | [jcode](../agents/jcode.md), [claude-mem](../agents/claude-mem.md) | 不用手动调记忆工具的跨会话连续性 |
| 文件 / 关键词项目记忆 | 人类可读文件（`MEMORY.md`、checkpoint），开场载入或用关键词检索取回 | [MiMoCode](../agents/mimocode.md)（需开启）、Claude Code（`CLAUDE.md`） | 跨运行留存、且可查看的项目理解 |
| 预索引代码知识图谱 | 代码库解析成可查询的图/库，按需查询 | [CodeGraph](../agents/codegraph.md), [Graphify](../agents/graphify.md), [Understand Anything](../agents/understand-anything.md) | 架构级代码上下文，不是对话 |
| 写成文件的代码图谱 | 代码库解析成互相链接的 markdown，agent 用普通文件工具就能读 | [Graft](../agents/graft.md) | 同一种代码上下文，但产物是人能读、能审的 |
| 个人数据记忆 | 连接器读取你的应用，记忆存进 CortexDB | [OpenHuman](../agents/openhuman.md) | agent 关于*你*知道什么——邮件、笔记、日历 |
| 长驻运行时记忆 | 记忆是常驻自托管环境里的一个子系统 | [Hermes Agent](../agents/hermes-agent.md)、[Mercury Agent](../agents/mercury-agent.md)、[nanobot](../agents/nanobot.md)、[CowAgent](../agents/cowagent.md)、[QwenPaw](../agents/qwenpaw.md), [Rakazo](../agents/rakazo.md), [Nod](../agents/nod.md) | 跨渠道、跨设备、跨时间的持久状态 |

## 自编辑托管记忆 —— [Letta (MemGPT)](../agents/memgpt.md)

MemGPT 的研究思路，现在的产品是 Letta Code。agent 有一个 Markdown 记忆文件夹，由它自己编辑：核心文件始终在提示词里，其他文件需要时才打开，过去的消息可以搜索，每次改动都存进 git。还有一个叫 dreaming 的后台步骤，会回看旧对话并更新这些文件。代价很实：额外的模型调用，而且要整套采用它的 harness。*（2026-12-28：本节原先写的是旧版的 core、archival、recall 三种存储。）*如果你 agent 的全部职责就是记住并随时间自我改进，这是认真的开源底座。

## 被动语义召回 —— [jcode](../agents/jcode.md)

jcode 把记忆存在本地文件里；新的一轮开始时，由名为 Jev 的远程模型判断哪些相关，再加进对话，不需要你用的模型去调记忆工具。取舍是：存下的记忆[会发送给这个服务](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md)；没有接入它（Jcode 订阅、OpenRouter、TypeSafe 或 AI/ML API）时，只能列出记忆和按关键词搜索。*（2026-12-27：本节原先写的是早期的本地 embedding 图谱，jcode 已经换掉了。）*

**外挂而非内置——[claude-mem](../agents/claude-mem.md)。** 同样是被动召回，只是加装在你已经在用的 agent 上。生命周期 hooks 记录 agent 的动作，由 observer 模型压缩成带类型的观察记录，存进 SQLite（关键词索引和语义索引都在里面），下一次会话开始时显示近期记录的索引；agent 想查更多时，走三步 MCP（`search` → `timeline` → `get_observations`），先拿索引，需要时才取完整内容。取舍在于 observer 跑在哪：用你自己的套餐或 key，或者用付费的托管服务。

## 文件 / 关键词项目记忆 —— [MiMoCode](../agents/mimocode.md)、Claude Code

务实、透明的那一端。[MiMoCode](../agents/mimocode.md) 维护项目 `MEMORY.md`、自动会话 checkpoint、scratch 笔记、逐任务进度。上下文装满时，它用这些内容重建长会话；新会话只会得知文件在哪，再用关键词检索（**SQLite FTS5**）去查。主分支从 2026-12-26 起默认关闭这项功能。[Claude Code](../agents/claude-code.md) 的 `CLAUDE.md` 惯例是同一想法的最轻版本。强项是记忆就是一个你能读、能改、能提交的纯文件——没有黑箱。局限是关键词检索：它召回匹配的，不是语义相关的。

## 预索引代码知识图谱 —— [CodeGraph](../agents/codegraph.md)

另一种记忆：不是对话，是**代码库**。CodeGraph 把仓库（Tree-sitter + SQLite + FTS5）解析成本地可查询的知识图谱，通过 MCP 提供，让 Claude Code、Cursor、Codex 这类 agent 用少得多的工具调用和 token 回答架构问题。它是你挂到别的 agent 上的上下文基础设施，在从头扫描代价很高的中大型仓库上回本。

**偏入职教程的一种——[Understand Anything](../agents/understand-anything.md)。** Tree-sitter 抽结构，再由宿主 agent 自己的模型给每个节点写白话摘要、分层和导览位置，存成团队可以提交的 `.ua/knowledge-graph.json`。好处是有一个能让人读懂代码库的本地 dashboard，agent 也能通过 skill 或 MCP server 读同一张图；代价是首次建图要让 LLM 过一遍每个文件。

## 写成文件的代码图谱 —— [Graft](../agents/graft.md)

目标和 CodeGraph 一样，存储决定恰好相反。[Graft](../agents/graft.md) 现在属于 Trail-code，它把代码库写成 `graft/*.md`（新的 `trail` 命令写到 `.trail/cache/`）——每个子系统一个节点，各自带一段大白话摘要、真正承载逻辑的那几行、带内容哈希的源引用，以及带类型的 `[[wikilink]]`——agent 用它本来就有的文件工具去读。MCP 也提供，但不是唯一一道门，这就消掉了所有“只能查询”型上下文层共有的失败形态：agent 不主动调就看不见索引。结构那一遍是确定性的 tree-sitter（不调模型、不要 key），所以每次查询都能负担得起先重新核一遍工作区再回答。代价是代码地图有意不进 git，每个同事各自重建一份。`trail` 命令还会保存**经验记录**，用短笔记写下定了什么、排除了什么；这些会提交进仓库，团队共享。

**第三种存储决定——[Graphify](../agents/graphify.md)。** 它写出一份 `graph.json`（另加一份报告和一个 HTML 视图），agent 通过 skill、CLI 或本地 MCP server 去查；每条边都带置信标签（`EXTRACTED`、`INFERRED` 或 `AMBIGUOUS`）。它和 CodeGraph、Graft 有两点不同：可选的语义那一遍把文档、PDF、图片和转写后的媒体映射进同一张图；它的团队指南写明可以用 pre-commit hook 加 union 合并驱动把 `graph.json` 提交进仓库，让这张图成为共享产物，而不是每人一份的缓存。

**选 CodeGraph 还是 Graft？** 如果提问的不只是 agent、或者你要的就是一份共享数据库，选 CodeGraph。如果你希望这份记忆可审、希望免费那一档连 API key 都不需要，且接受每个开发者各自重建，选 Graft。

## 个人数据记忆 —— [OpenHuman](../agents/openhuman.md)

记的是你的生活，而不是你的代码。[OpenHuman](../agents/openhuman.md) 连接邮件、笔记、日历和聊天，把了解到的内容存进 CortexDB：要么由厂商托管（厂商能读取），要么放在你自己运行的地址。价值是助手一开始就认识你；代价是要么信任托管存储，要么自己运维。*（2026-12-27：本节原先写的是本地“记忆树”，项目已经移除。）*

## 长驻运行时记忆 —— [Hermes Agent](../agents/hermes-agent.md)、[Mercury Agent](../agents/mercury-agent.md)

这里记忆是常驻、自托管环境里的一个子系统，而不是整个产品。[Hermes Agent](../agents/hermes-agent.md) 把记忆和 skills、delegation、channels 配在一起；[Mercury Agent](../agents/mercury-agent.md) 把持久记忆和权限硬化的常驻守护进程、审批流配在一起；[nanobot](../agents/nanobot.md) 在会话变长时做摘要，并运行默认开启、每两小时一次的 **Dream**，把长期记忆整理进 `USER.md`、`memory/MEMORY.md` 这类可读可改的工作区文件；[CowAgent](../agents/cowagent.md) 按天写记忆文件，每天 23:55 做一次总结，并在夜间运行 **Deep Dream** 把它们提炼进 `MEMORY.md`，这个文件会注入每一次对话；[QwenPaw](../agents/qwenpaw.md) 分三层：工作上下文、聊天原文（默认保留 30 天）和基于 ReMe 的个人知识库，**Auto-Memory** 默认每五轮用户对话写一次 Markdown 笔记；[Rakazo](../agents/rakazo.md) 给每个 bot 一份索引在 `MEMORY.md` 里的简短笔记（默认 4 KB，改写而不是追加），一份空间共享记忆，以及可选的外部记忆服务做语义召回；[Nod](../agents/nod.md) 只保留一份私有笔记文档，只从主人自己的消息里写入，不会来自网页或收到的邮件（唯一例外是从已发 Gmail 学到的一条写作风格笔记），每条都能看到出处，每小时有任务把旧笔记归档。你得到跨渠道跨时间的持久状态，但你也要自己扛守护进程、运维和策展。

## 怎么选

1. **说清什么必须留存。** 对话状态 → [Letta](../agents/memgpt.md)；能接受远程召回服务的话，也可以用 [jcode](../agents/jcode.md)。项目理解 → [claude-mem](../agents/claude-mem.md)、开启记忆的 [MiMoCode](../agents/mimocode.md)，或 `CLAUDE.md` 惯例。代码架构 → [CodeGraph](../agents/codegraph.md) 或 [Graft](../agents/graft.md)。个人数据 → [OpenHuman](../agents/openhuman.md)。长驻多渠道状态 → [Hermes](../agents/hermes-agent.md) / [Mercury](../agents/mercury-agent.md)。
2. **定被动还是显式。** 被动召回（[jcode](../agents/jcode.md)、自编辑的 [Letta](../agents/memgpt.md)）省事但更难审计；文件式记忆（[MiMoCode](../agents/mimocode.md)）完全可查看，但只和它的关键词检索一样好。
3. **盯住隐藏负担。** 每套记忆系统都拿 token、LLM 调用或运维负担换连续性。读 profile 的"使用成本"一节，和[基准与计费](benchmarks-and-billing.md)一起权衡。

想给"没记忆的 agent"加记忆的团队，可以看已收录的外挂层 [claude-mem](../agents/claude-mem.md)；provider 中立的 [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) 仍在候补名单上追踪。要看能力视角，记忆是[能力矩阵](../capabilities/matrix.md)里的一列。
