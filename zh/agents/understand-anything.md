# Understand Anything

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](understand-anything.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/understand-anything.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Understand Anything 是装进你现有编码 agent 里的插件和 skill 包。运行 `/understand`，宿主 agent 就会为项目建一张知识图谱（文件、函数、类、import、架构分层、导览路线），存成 `.ua/knowledge-graph.json`。之后你可以在本地网页 dashboard 里浏览它，也可以让 agent 通过 skill 或一个 stdio MCP server 查询它。它既服务干活的 agent，也同样服务正在读懂代码库的人。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Egonex（仓库已从 GitHub 组织 `Egonex-AI` 移到 `KnowifyLab`，该组织 2026-12-15 创建，自称 Understand Anything 的作者；旧地址会跳转；官网 [understand-anything.com](https://understand-anything.com)）。LICENSE 里的版权方是 Yuxiang Lin 和 Infinite Universe, Inc.。README 里还在推团队的另一款产品 Ego |
| 路线 | 运行时与工具：代码知识图谱 / agent 上下文层，外加一个给人看的 dashboard |
| 仓库 | [`KnowifyLab/Understand-Anything`](https://github.com/KnowifyLab/Understand-Anything)：MIT，TypeScript，截至 2026-12-03 共 95,304 star（仓库创建于 2026-03-15） |
| 是否开源 | 是（MIT）。一个账号（`Lum1104`）贡献了 622 个 commit，第二名是 52 个 |
| 形态 | Claude Code 插件（`/plugin install understand-anything`），外加一个安装脚本，把同一批 skill 软链接进其他 agent；监听 `127.0.0.1` 的 dashboard；用 `npx` 运行的独立 viewer；需要从仓库自己构建的 stdio MCP server |
| 接入的 agent | Claude Code（原生插件）、Cursor 和 VS Code + GitHub Copilot（自动发现）、Copilot CLI、Devin（插件或 skill），以及通过 `install.sh` 接入的 Codex、OpenCode、OpenClaw、Antigravity、Gemini CLI、Pi、Mistral Vibe CLI、Hermes、Cline、Kimi CLI、Trae、Nanobot 和 Kiro |
| 图谱怎么建 | Tree-sitter 确定性地抽取 import、定义、调用点和继承关系；然后由宿主 agent 的 LLM 写摘要、标签、分层归属、业务领域映射和导览。`/understand` 跑一条五个 agent 的流水线，文件分析阶段"up to **5 subagents concurrently**" |
| 模型与计费 | 自己不带模型。分析用的是宿主 agent 当前的模型和套餐；README 建议首次运行用"token plan / subscription"或本地模型（比如通过 Ollama） |
| 默认安全姿态 | SECURITY.md：它是"a **local-only** static-analysis tool"，"does not phone home"。dashboard 绑定 `127.0.0.1`，打印一个带 token 的 URL；它的文件内容接口只放行从图谱推出的白名单路径。源码里没找到遥测。有一处联网要知道：它每天最多向 GitHub 查一次有没有新版本，README 说不会发送项目数据，设 `UA_NO_UPDATE_CHECK=1` 可以关掉。另外，你的代码仍会发给宿主 agent 配置的那家模型服务商 |
| 最适合 | 人或 agent 要上手一个大型或陌生的代码库，目标是一张能浏览、带白话摘要的地图 |
| 主要代价 | 大仓库的首次完整运行很费 token（README 自己提醒了）；图谱是快照，要自己保持新鲜；发版节奏不均（7 月 v2.9.0，11 月 v2.9.8，12 月又在三天内连发三版） |
| 文档 | [README](https://github.com/KnowifyLab/Understand-Anything#readme) · [MCP server README](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/mcp/README.md) · [在线 demo](https://understand-anything.com/demo/) |

## 它是什么

README 的说法是："a Claude Code Plugin that analyzes your project with a multi-agent pipeline, builds a knowledge graph of every file, function, class, and dependency, then gives you an interactive dashboard to explore it all visually." 它想要的是一张"that quietly teaches you how every piece fits together"的图。

由这几部分组成：

- **`/understand`**：扫描项目，写出 `.ua/knowledge-graph.json`（老项目沿用 `.understand-anything/`）。流水线里的 agent 是 `project-scanner`、`file-analyzer`、`architecture-analyzer`、`tour-builder` 和 `graph-reviewer`。之后的运行是增量的：靠结构指纹只重新分析改过的文件。`--exclude`、`.understandignore` 文件和子目录参数可以给大 monorepo 缩小范围。`--language zh`（以及 ja、ko、ru、vi、zh-TW）会用对应语言写摘要和 dashboard 界面。
- **Dashboard**（`/understand-dashboard`）：按层（API、Service、Data、UI、Utility）着色的图，带导览、逐文件的"code lessons"（v2.9.8 新增）、业务流程的领域视图，以及初级开发、PM、资深用户三档的视角切换。
- **提问类 skill**：`/understand-chat`、`/understand-explain`、`/understand-diff`（一次改动会碰到哪些组件）、`/understand-onboard`、`/understand-domain`。`/understand-knowledge` 能给 Karpathy 式的 Markdown wiki 建图，`/understand-figma` 建设计图谱。
- **MCP server**（v2.9.8 新增），六个只读工具：`understand_status`、`understand_search`、`understand_explain`、`understand_diff`、`understand_onboard` 和 `understand_dashboard`。每个工具都会报告图谱相对 git 的新鲜度（`fresh`、`dirty`、`stale` 或 `unknown`）。它只服务已经存在的图谱，不负责建图。

## 什么时候选它

- **要读懂代码库的是人，不只是 agent。** dashboard、导览、逐文件讲解和视角分档是它的主打。本图里大多数上下文层根本没有界面。
- **你想把图谱分享给团队。** "The graph is just JSON — **commit it once, and teammates skip the pipeline**." README 列了该提交哪些文件，超过 10 MB 建议用 git-lfs。队友用 `npx` viewer 就能打开，"no Claude Code, no LLM, no API key"，内容从本地磁盘只读提供。
- **你想在提交前看改动的影响面。** `/understand-diff` 和 MCP 的 `understand_diff` 会把工作区改动映射到图上，列出受影响的组件和分层。
- **团队在用好几个 agent。** 同一种图谱格式，列出的平台有 18 个，其他客户端还可以走 MCP server。
- **你想要中文、日文或韩文的摘要。** `--language` 覆盖图谱文字和 dashboard，选择会存进 `.ua/config.json`。

## 什么时候不选它

- **仓库不大，或者你只想让 agent 找路更快。** 首次建图要让 LLM 过一遍每个文件。像 [CodeGraph](codegraph.md) 这样纯确定性的索引，或 [Graphify](graphify.md) 的代码解析阶段，不花 token。
- **你的代码不能发给模型服务商。** 结构解析在本地，但语义阶段要在宿主 agent 的模型上读"the parsed structure alongside the original source"。想留在内网，就把宿主 agent 指向本地模型。
- **你需要语义搜索。** 它的搜索是在名称、摘要和标签里匹配字词，能容忍小的拼写错误，但不会按意思去找。README 以前宣传"Fuzzy & Semantic Search"，到 2026 年 12 月已改成"Fuzzy Search"。
- **你希望图谱不用操心就保持最新。** 自动更新默认关闭，要先跑 `/understand --auto-update`。它靠的是 agent hook（一个 PostToolUse hook 捕捉 agent 执行的 `git commit`、`merge`、`cherry-pick` 和 `rebase`，外加会话开始时的过期检查），不是 git hook，而且只有插件安装方式（Claude Code、Devin）才会注册这些 hook。你自己在终端里提交的 commit，要等下一次会话的过期检查提醒 agent，或者你重新跑 `/understand`，才会被补上。
- **你想要一个装上就能用的 MCP server。** 它没有发成独立包；要 clone 仓库、跑 `pnpm install && pnpm -r build`（Node.js 22+、pnpm 10+），再把客户端指向一个绝对路径。
- **你在意治理是否中立。** 大部分 commit 出自一位维护者，README 开头就在推团队的商业 agent。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 代码上下文（记忆） | 中 | 图谱连同摘要、分层、领域和导览存成可以提交的 JSON，以后的会话还能用。但只有调用 skill 或 MCP server 时才会读到它，会话开始时没有 hook 自动载入。它记的是代码库，不是对话 |
| 面向人的界面 | 很强 | 交互式 dashboard、独立的 `npx` viewer、导览、code lessons、视角分档、列出的七种输出语言 |
| 跨 agent 集成 | 强 | Claude Code 原生插件，另外列出 17 个平台，外加 stdio MCP server |
| 新鲜度 | 中 | 增量重跑和新鲜度报告；自动更新要手动打开，且只在 agent 自己执行提交时触发 |
| 纯本地运行 | 中 | 解析、dashboard 和 viewer 都在本地；图谱摘要需要在宿主 agent 的模型上跑一遍 LLM |
| 搜索 | 中 | dashboard、提问类 skill 和 MCP 里都是带模糊匹配的关键词搜索，不能按意思搜 |
| 治理 | 中 | MIT，接受 PR；大部分 commit 来自一位维护者 |

## 使用代价

安装在 Claude Code 里是一条插件命令，其他平台是 `curl -fsSL .../install.sh | bash -s <platform>`；安装脚本把仓库 clone 到 `~/.understand-anything/repo`，再把 skill 软链接到对应平台的目录。真正的成本在第一次 `/understand`：README 提醒它"can consume a significant number of tokens on large projects"，建议首次运行用订阅套餐或本地模型。之后只重新分析改过的文件。图谱和中间文件都在项目的 `.ua/` 目录里，其中 `intermediate/` 和 `diff-overlay.json` 是本地临时文件，其余都可以提交。dashboard 和 viewer 监听 `127.0.0.1`，访问需要每次会话生成的 token。

## 和本地图其他条目的关系

它和 [CodeGraph](codegraph.md)、[Graphify](graphify.md)、[Graft](graft.md) 同属"预索引代码知识图谱"这条线，区别在力气花在哪。CodeGraph 用 MCP 提供一个确定性的 SQLite 索引，全程不用模型。Graft 写出互相链接的 Markdown，agent 当普通文件读。Graphify 写出一个边上带来源标签的 `graph.json`，通过可选的语义阶段把文档和多媒体也纳进来。Understand Anything 对代码一定会跑 LLM 阶段，所以每个节点都有白话摘要、所属分层和在导览里的位置，力气主要花在给人看的 dashboard 上。这让它成了四者里最像入职教程的一个，也是建图最费 token 的一个。路线层面的对比见 [记忆路线](../comparisons/memory-approaches.md)。

## 结论

如果目的是"读懂"，Understand Anything 就是该选的那个：新人、评审者或 PM 需要一张大型代码库的地图，有白话摘要，有阅读顺序，agent 也能用同一张图。首次建图要准备花不少 token；想让图谱跟着提交走，就打开 `--auto-update`；别指望它能按意思搜索。如果你只想让 agent 少调几次工具就找到路，确定性索引更省。

## 来源

- [KnowifyLab/Understand-Anything README](https://github.com/KnowifyLab/Understand-Anything) · [LICENSE](https://github.com/KnowifyLab/Understand-Anything/blob/main/LICENSE) · [SECURITY.md](https://github.com/KnowifyLab/Understand-Anything/blob/main/SECURITY.md) · [Releases（v2.10.6，2026-12-17）](https://github.com/KnowifyLab/Understand-Anything/releases/tag/v2.10.6) · [understand-anything.com](https://understand-anything.com)
- 仓库内文档与源码：[MCP server README](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/mcp/README.md) · [`/understand` skill](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand/SKILL.md) · [`/understand-dashboard` skill](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand-dashboard/SKILL.md) · [`hooks/hooks.json`](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/hooks/hooks.json) · [dashboard `store.ts`](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/dashboard/src/store.ts) · [`install.sh`](https://github.com/KnowifyLab/Understand-Anything/blob/main/install.sh)
- 仓库元数据（star、许可证、创建日期、贡献者）：GitHub API，2026-12-03 读取
