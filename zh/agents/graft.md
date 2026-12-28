# Graft

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](graft.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/graft.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话判断：Graft 现在是 **Trail-code** 的一部分。Trail-code 是 Claude Code 的加装工具，包含四样东西：决策收件箱、共享会话、从以往会话里记下的经验记录（learnings），以及最初的代码地图。代码地图仍可用 `graft` 命令单独使用，它把代码库的结构写成**一组互相链接的 markdown 文件，agent 像读普通文件一样读它**，不用 embedding、数据库，也没有常驻索引进程。

> **这个产品现在是什么（2026-12-28 核对）。** 仓库在 2026 年 10 月从 `trailhq/Graft` 搬到了 [`trailhq/Trail-Code`](https://github.com/trailhq/Trail-Code)，旧链接会跳转。README 现在主推收件箱和共享会话，代码地图和经验记录写在 [docs/code-map.md](https://github.com/trailhq/Trail-Code/blob/main/docs/code-map.md) 里。本地图保留 `graft.md` 这个文件名。

| 你想要什么 | 怎么用 |
| --- | --- |
| 决策收件箱：看各个 Claude Code 会话在等你决定什么 | 安装 `@trailhq/trail-code`，跑 `trail init`，再在 Claude Code 里输入 `/inbox` |
| 共享会话：把正在进行的会话发成链接，同事可以看，也可以向它提问 | 同样安装后，在 Claude Code 里输入 `/share-session` |
|经验记录：记下决定了什么、排除了什么、要留意什么 | 同样安装。你让 agent 保存，它会跑 `trail note`；之后由 hooks 带出相关的几条；`trail check` 拿改动和它们对照，`trail forget` 停用某一条 |
| 代码地图 | `trail build` 和 `trail ask`，或者用较早的 `@nanonets/graft` 里的 `graft build` 和 `graft ask` |

> 两个命令跑的是同一套代码，但 `graft` 保持原来的行为。用 `trail` 设置过的仓库，代码地图会从 `graft/` 移到 `.trail/cache/`，两处都不进 git。团队的经验记录在 `.trail/learnings/`，会提交进仓库；个人的留在本机 `~/.trail/`。

> **真正的分野在存储形态，不在检索。** [CodeGraph](codegraph.md) 把仓库索引进一个可查询的 SQLite 数据库，通过 MCP 交给 agent；agent 必须**主动调工具**才看得见任何东西。代码地图写的是 `graft/*.md`（用 `trail` 时在 `.trail/cache/` 下）——每个子系统一个节点，节点之间用 `[[wikilink]]` 相连——agent 用它本来就有的文件工具去打开、grep、跟着链接走。MCP 也提供，但那是第二道门，不是唯一一道。

> **它给出了第三方评分的基准，这在这条路线上很少见。** 多数上下文层只报自家 harness 的数字。Graft 既报了自家的，也报了 **SWE-bench Verified 的 50 个实例**，由官方 `swebench` 4.1.0 评分——真实仓库、维护者自己的测试。请把它当作厂商自己跑的一个 50 实例子集来读，但要读：它记录的失败形态（基线只补一个文件、漏掉同属那几个）是一个具体可核的断言，而不是一个省 token 的百分比。

## 快速判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Trail（`trailhq/Trail-Code`，原 `trailhq/Graft`，trailhq.com）——`trailhq` 组织建于 2026-08-24；较早的那个 npm 包仍留着此前 NanoNets 的名字 |
| 路线 | 运行时 & 工具——给别的 agent 用的代码上下文层，外加 Claude Code 里的决策收件箱和会话共享 |
| 开源 | MIT；npm 包 `@trailhq/trail-code`（命令 `trail`），较早的 `@nanonets/graft`（命令 `graft`）仍在发布 |
| 实现 | Node 上的 TypeScript；结构层用 tree-sitter |
| 核心思想 | 代码地图：仓库里一堆互相链接的 markdown 文件，不是查询 API 背后的数据库。经验记录：记录决定的短笔记，放在仓库里，随 git 共享 |
| 模型 | 自带——OpenAI 兼容、Anthropic 原生、OpenRouter、Fireworks、Groq、LiteLLM 代理，或本地模型。结构那一遍完全不调模型 |
| 已接入的 agent | Claude Code（skill 文件、hooks、statusline，外加 Trail 插件；`trail init` 不再给它加 MCP server）、Codex、OpenCode 等读 `AGENTS.md` 的 CLI、Cursor、Gemini CLI、Copilot、Kiro、Windsurf、Grok、AdaL |
| 语言 | 参考文档列了 28 种，另加 Vue、Svelte、Astro 文件。TS/JS、Python、Go、Java、Kotlin、PHP、Swift、R 是全保真；其余能识别符号，多数还能识别调用关系；另有可选 LSP 层拿编译器级精度的边 |
| 最适合 | 仓库够大、agent 每次任务的开销主要花在重新认路、又希望产物本身可读的团队 |
| 主要代价 | 0.x、迭代很快，产品重心也在变；代码地图是每个人各自重建的本地缓存；`init` 可能写入机器级的 Codex 配置 |
| GitHub 仓库 | https://github.com/trailhq/Trail-Code |

## 什么时候选它

- **你的 agent 开销在探索，不在生成。** Graft 点出的问题正是本地图在 [coding CLI 路线](../comparisons/coding-cli-agents.md)上反复看到的那个：每个任务都重新 grep、重新打开、重新顺着 import 走一遍一小时前刚摸清的仓库，然后丢掉。如果你的 token 账单是被读而不是被改撑起来的，这就是对症的那一层。
- **你希望产物对人也可读。** 一个节点就是一个 markdown 文件：一段大白话摘要、真正承载逻辑的那几行、构建它所用的源文件（带内容哈希），以及带类型的链接（`depends_on`、`part_of`、`uses`、`implements`、`produces`）。你能读它、审它，还能在下面写自己的笔记——笔记在重新生成时会保留。
- **你不想再养一个索引。** 每次查询都会拿工作区和上次构建的指纹重新比对（文档说约几十毫秒），只重建动过的部分，所以回答描述的是此刻的代码，包括还没提交的改动。没有守护进程，也没有要预热的索引。
- **你希望免费的那一档是真免费。** `graft build` 与 `graft check`（新命令是 `trail build` 与 `trail build --check`）是确定性的 tree-sitter——不调模型、不要 key、不联网。写摘要和概念节点的那遍 LLM（`--deep`）是可选的，且跑在你自己的 provider key 下。
- **你同时用不止一个 agent。** 每个 agent 都有自己的原生指令文件，而不是一份最小公约数。直接跑 `trail init` 时，只要检测到 Claude Code 就先设置它，其他 agent 会告诉你用哪条命令添加；`--dry-run` 会先把所有将要动的路径打出来再动手。
- **你希望以前的决定能传到下一次会话。** 用 `trail` 时，一条经验记录会记下决定了什么、排除了什么、要留意什么。它是 `.trail/learnings/` 里的一个 markdown 文件，跟代码一起提交，之后的会话会看到相关的几条。提 PR 前，`trail check` 会拿改动和它们对照。
- **你同时开着好几个 Claude Code 会话。** `/inbox` 列出每个会话在等你决定什么，`/share-session` 生成一个链接，让同事看到你正在进行的会话。
- **你想看到机制，不只看到省了多少。** 公布的 SWE-bench 那一臂是 33/50，对冷启动 Claude Sonnet 5 基线的 27/50，同时少用 23% 的 token；而且文章逐条讲清每次赢在哪，没有把它们平均掉。

## 什么时候不要选

- **仓库太小。** agent 几次工具调用就能读完的东西，给它一张地图没有收益，你只是多了一个构建步骤。
- **你要的是一个别的工具也能 join 的可查询存储。** 如果提问的不止是 agent，[CodeGraph](codegraph.md) 的 SQLite 是更合适的形态。
- **你需要把代码地图本身提交进仓库、大家共享。** 代码地图放在 `graft/` 或 `.trail/cache/`，有意不进 git。你提交的是接线，用 `trail` 时还有经验记录；每个同事各自重新生成自己的地图（也各自付自己的富化成本）才能拿到同一张图。
- **机器级写入对你是问题。** 选了 Codex 这个宿主，它同时会改 `~/.codex/config.toml`、`~/.codex/hooks.json` 并放一个 hook shim——这些是用户级的，对你用 Codex 打开的**每一个**仓库都生效。选择器里有标注、`--no-global` 可以跳过，但默认并不是只作用于本仓库。
- **你需要稳定的接口。** npm 上是 `0.32.0`（2026-12-24），GitHub 上没有正式 release；而且项目已经改过两次名：NanoNets → Trail（组织），再 Graft → Trail-Code（仓库，2026 年 10 月）。现在两个包、两个命令跑的是同一套代码，README 的重点也从代码地图换成了收件箱。
- **你要厂商中立的治理。** 绝大多数提交来自两个账号，Trail 还在做一个托管的团队工作区，文档里仍写着即将推出。MIT 且可 fork，不等于社区治理——本地图对 [TrueForge](trueforge.md) 画的是同一条线。
- **默认开启的遥测是硬阻断。** 默认会发一条批量的匿名使用统计。它有文档、能用 `graft telemetry debug` 查看、在 CI 和源码构建里默认关闭、`DO_NOT_TRACK=1` 也能关——但它是 opt-out，不是 opt-in。

## 能力形态

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 工具使用 | 强 | 代码地图有六个 MCP 工具（找代码、文件 API、追调用、全量查找、仓库地图、新鲜度），外加一条完全不需要 MCP 的纯文件路径 |
| 代码执行 | 无 | Graft 不跑你的代码，只解析 |
| 记忆 | 强 | 有两种能跨会话保留：一是代码地图，从代码重新生成；二是用 `trail` 时写下的经验记录，由 hooks 带进之后的会话。它不会把对话全文当记忆存下来 |
| 编排 | 无 | 没有循环、没有回合；它是别人循环下面的一层 |
| 多 agent | 中 | 能接八个以上 agent，各自独立读地图。收件箱会汇总你的 Claude Code 会话在等你做什么，但不会替它们分工 |
| 人工审批 | — | 不是审批关卡。`/inbox` 汇总各会话向你提的问题；`--dry-run` 会列出设置时要写哪些文件 |
| 调度 | 无 | 重建由查询和编辑后的 hook 触发，不由时钟触发 |
| 交付面 | 中 | CLI（`grep`、`map`、`ask`、`viz`）、MCP server、Claude Code 里的收件箱面板、可在浏览器打开的会话分享链接，以及它写进每个 agent 的指令文件 |
| 部署控制 | 很强 | MIT。代码地图在本地生成，写摘要用你自己的 key；使用统计有文档，可以关。分享会话时，内容先在本机加密，再经 Trail 的中转服务器传出 |

## 值得了解的架构

这一节讲的是代码地图。其余一切都由**「图谱是文件而不是数据库」**这个决定推出来。节点一旦是工作区里的 markdown，检索就不再是一种特殊能力：agent 用读源码的同一套工具去 grep、去打开、去顺着 `[[wikilink]]` 走。这消掉了所有基于 embedding 的上下文层共有的失败形态——agent 不主动调就看不见索引；同时也意味着产物是人可以审的，而一张 embedding 表永远做不到。

第二个想法是**两档之间划了一条硬线**。第一档是 tree-sitter：每个函数、类、调用边，确定性、不调模型、不要 key。第二档（`--deep`）才是写大白话摘要、把文件归并成概念节点的那遍 LLM。把两者分开，是新鲜度那套说法能成立的原因——每次查询都敢重新核一遍工作区，正因为这次核对从不调模型。这也让项目在你还没决定用哪家 provider 之前就能用。

第三，节点格式在一个文件里装了**三层深度**：摘要说代码做什么；**crux**——真正的那个 guard、跳过条件或状态变更，按文本而不是按行号区间存，所以上面无关代码挪动时它不会漂——说它怎么做；带内容哈希的源引用指向其余部分。它的主张是把通常的两步（先找到地址、再读文件）压成一步，这也是整个设计里最直接解释基准里工具调用下降的那一环。

## 运行成本

钱上低，习惯上真实。结构图谱免费且即时；富化那遍是每个仓库一次性的 LLM 开销，按内容哈希缓存，重跑只碰改过的文件（项目自己给的 124 文件仓库数字：冷跑 0.74s，改一个文件后 0.18s）。真正要算的成本是组织上的：代码地图不进 git，所以每人一份，每个同事各自付自己的富化成本。要预算的是这条约定而不是算力——你得维持住的，是「大家都会各自建一次地图」这件事。经验记录正好相反：它们会提交进仓库，所以得有人审，过时的也得有人换掉。初次设置也可能用掉模型额度：`trail init` 会让你自己的 Claude Code 读一遍你在这个仓库里的历史会话，找出你反复说过的话。

## 结论

对 coding agent 路线一直绕着走的一个问题——**为什么每个任务都要从重新认识仓库开始？**——Graft 给了目前最清楚的答案：把理解写成 agent 本来就会读的文件。这个答案比一个索引更简单，而且难得地是用第三方评分的基准、而不是一个省钱百分比来论证的。围绕它的产品已经变宽：改叫 Trail-code 之后，主打的是决策收件箱和共享会话，代码地图和经验记录放在单独一页文档里。选之前要想到：它还在 `0.32.0`，改过两次名，核心只有两个作者，代码地图也是每人一份的缓存；团队真正共享的是经验记录。想要仓库里可读、且零基础设施，就选它而不是 [CodeGraph](codegraph.md)；想要 MCP 背后一个可查询的存储，就选 CodeGraph。路线层面的视角见[记忆方案对比](../comparisons/memory-approaches.md)与[主流格局表](../comparisons/mainstream-agent-landscape.md)。
