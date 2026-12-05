# AI Agent Map

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](README.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../README.md)
[![License](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](../LICENSE)
[![Agent](https://img.shields.io/badge/AGENT-MAP-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md)

<p align="center">
	<img src="../assets/ai-agent-map-pixel-zh.png" alt="像素风格的 AI Agent Map 主视觉，展示四大区域——日常编程 Agent、通用自主任务 Agent、框架与平台、运行时与工具——agent 图标分布在宝藏地图风格的插画场景中" width="100%" />
</p>

AI Agent Map 是一个更偏实用、偏可视化的仓库，用来横向比较主流 AI agent、agent 平台、runtime 和 orchestration 工具。

目标很简单：帮读者更快得到一个靠谱的 shortlist。

## 这个仓库想解决什么

- agent 世界很热闹，但真正帮助选型的内容不多。
- 很多资料会讲理念，却不讲适合什么、不适合什么、代价是什么。
- 大多数人需要的是比较层，不是链接堆。

这个仓库只关注选型：它擅长什么、边界在哪、使用成本是什么。

## 从哪里开始

| 你现在的问题更像什么 | 先看哪里 |
| --- | --- |
| 我要先得到一个候选 shortlist | [![进入 Agents](https://img.shields.io/badge/%E8%BF%9B%E5%85%A5-Agents-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md) |
| 我的问题是"代码自动化怎么选" | [![阅读 代码自动化](https://img.shields.io/badge/%E9%98%85%E8%AF%BB-%E4%BB%A3%E7%A0%81%E8%87%AA%E5%8A%A8%E5%8C%96-2563eb?style=for-the-badge&labelColor=1d4ed8)](use-cases/coding-automation.md) |
| 我已经有候选，想做横向对比 | [![查看 主流矩阵](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E4%B8%BB%E6%B5%81%E7%9F%A9%E9%98%B5-dc2626?style=for-the-badge&labelColor=991b1b)](comparisons/mainstream-agent-landscape.md) |
| 我在意审批、记忆、调度、部署这类能力维度 | [![浏览 能力维度](https://img.shields.io/badge/%E6%B5%8F%E8%A7%88-%E8%83%BD%E5%8A%9B%E7%BB%B4%E5%BA%A6-16a34a?style=for-the-badge&labelColor=166534)](capabilities/README.md) |
| 我想看每个项目在这些维度上并排打分 | [![查看 能力矩阵](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E8%83%BD%E5%8A%9B%E7%9F%A9%E9%98%B5-059669?style=for-the-badge&labelColor=047857)](capabilities/matrix.md) |
| 我想知道每档模型多能打、agent 怎么计费 | [![查看 基准与计费](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E5%9F%BA%E5%87%86%E4%B8%8E%E8%AE%A1%E8%B4%B9-0891b2?style=for-the-badge&labelColor=0e7490)](comparisons/benchmarks-and-billing.md) [![查看 记忆方案](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E8%AE%B0%E5%BF%86%E6%96%B9%E6%A1%88-0d9488?style=for-the-badge&labelColor=0f766e)](comparisons/memory-approaches.md) |
| agent 已经在跑了——我需要知道它是不是还正常 | [![查看 观测与评估](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E8%A7%82%E6%B5%8B%E4%B8%8E%E8%AF%84%E4%BC%B0-4f46e5?style=for-the-badge&labelColor=3730a3)](comparisons/observability-and-evals.md) |
| 我想看存量排行和每周趋势图 | [![查看 排行](https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B-%E6%8E%92%E8%A1%8C-7c3aed?style=for-the-badge&labelColor=5b21b6)](rankings/README.md) |
| 我想看问题导向的指南或全部对比页 | [![浏览 用例](https://img.shields.io/badge/%E6%B5%8F%E8%A7%88-%E7%94%A8%E4%BE%8B-ea580c?style=for-the-badge&labelColor=9a3412)](use-cases/README.md) [![浏览 对比](https://img.shields.io/badge/%E6%B5%8F%E8%A7%88-%E5%AF%B9%E6%AF%94-475569?style=for-the-badge&labelColor=334155)](comparisons/README.md) |

## 近期热门榜

热度不等于适合度。

这张表记录的是最近一周 GitHub 快照里特别热的 agent 项目。排名按 7 天增量。下面的总 star 数是这次更新仓库时重新核对过的当前值。

> **最后更新：** 2026-12-03 · **快照窗口：** 2026-11-25 → 2026-12-03（自上次更新以来的增量：**日历 8 天**，按抓取时间约 7.71 天，上个窗口约 7.28 天，所以下面的比较都按实际时长）· **star 数：** 更新时点抓取

项目名链接指向上游 GitHub 仓库。本仓库已写入的 profile，在"在本仓库中的状态"列单独给出链接。

| 排名 | 项目 | 当前 stars | 快照增量 | 在本仓库中的状态 | 应该怎么读 |
| --- | --- | --- | --- | --- | --- |
| #1&#8288;（=） | [Orca](https://github.com/stablyai/orca) | 153.7k | +16,155 | 已收录 · [profile](agents/orca.md) | **连续第三个窗口坐 #1**，按实际时长涨 **65%** 到约 14,669/周，是它迄今最大的增量，按周率领先 #2 约 9,478/周。它是继 mattpocock/skills（10-07 → 10-21）之后第一个连续三个窗口坐 #1 的仓库，也是第一个做到的 infra 仓库。**越过 15 万**（153,696）。十一个桌面版本 `v1.4.277`–`v1.4.287`，和上期数量相同，另有三个 Android 预发布版 |
| #2&#8288;（↑） | [mattpocock/skills](https://github.com/mattpocock/skills) | 338.4k | +5,716 | 候补（Skills 浪潮） | 按实际时长持平（降 4%，约 5,190/周），从上期的最低名次 #4 回到 #2。对 [Superpowers](agents/superpowers.md) 的领先是 **6,376**（338,397 对 332,021），上期 6,314。**越过 33.5 万**。九个提交，没有发版 |
| #3&#8288;（↓） | [Superpowers](https://github.com/obra/superpowers) | 332.0k | +5,654 | 已收录 · [profile](agents/superpowers.md) | 涨 76% 之后的这个窗口按实际时长降 **21%**，保住了约一半的涨幅，也保住了席位。11 月 3 日（`v7.0.2`）以来仍没有提交也没有发版，仓库本身解释不了这些增量。**越过 33 万**（332,021） |
| #4&#8288;（↑） | [ECC](https://github.com/affaan-m/ECC) | 315.7k | +5,141 | 已收录 · [profile](agents/ecc.md) | 第四个可测窗口，按实际时长持平（涨 5%，约 4,668/周），从 #5 升上来。**越过 31.5 万**（315,687）。窗口内没有提交（最后一次在 11 月 20 日），`v2.2.3`（10 月 1 日）之后没有发版 |
| #5&#8288;（↓） | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 70.3k | +4,883 | 已收录 · [profile](agents/cli-anything.md) | 涨 763% 之后的这个窗口按实际时长降 **26%**，但保住了席位。9 月 22 日以来仍没有提交，`v0.4.0`（6 月 25 日）之后没有发版。**越过 7 万**（70,348） |
| #6&#8288;（↑） | [anthropics/skills](https://github.com/anthropics/skills) | 203.9k | +3,596 | 候补（Skills 浪潮） | 连续两次放缓之后按实际时长持平（降 0.1%），从 #7 升上来。差 69 到 20.4 万（203,931）。一个提交，把 `claude-api` skill 更新到 Claude Fable 5.2；没有发版 |
| #7&#8288;（↓） | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 290.5k | +3,591 | 已收录 · [profile](agents/deepseek-harness.md) | 按实际时长持平（降 6%），但 **#7 是它连续在榜 13 个窗口里最低的名次**，上期的 #6 是此前最低。它是**前十里唯一的 agent**。**越过 29 万**（290,521）。一个预发布版 `dsh-v0.2.3-alpha.3` |
| #8&#8288;（=） | [Graphify](https://github.com/Graphify-Labs/graphify) | 156.6k | +3,325 | 已收录 · [profile](agents/graphify.md) | 第四个可测窗口，按实际时长持平（降 7%）。**越过 15.5 万**（156,558）。五个版本 `v0.9.121`–`v0.9.125` |
| #9&#8288;（=） | [Paperclip](https://github.com/paperclipai/paperclip) | 119.2k | +2,193 | 已收录 · [profile](agents/paperclip.md) | 第四个可测窗口，按实际时长持平（降 9.7%），守住 #9。差 846 到 12 万（119,154）。一个版本 `v2026.1202.0` |
| #10&#8288;（新） | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 122.4k | +1,982 | 候补（Skills 浪潮） | **离榜一个窗口后回来**，按实际时长涨 **17%**，领先 [Hermes Agent](agents/hermes-agent.md) 33。一个版本 `0.6.19` |

- 热度适合拿来发现新项目，不适合直接当选型顺序。
- **窗口长度。** 这一期晚了一天，周四才跑。两次抓取相隔约 **7.71 天**（北京时间 11 月 25 日 23:42 → 12 月 3 日 16:43），上个窗口约 **7.28 天**。6% 的差距超过了本榜换口径的 5%，所以下面的比较全部按实际时长。表里放日历 8 天的原始增量；个位数的变化按持平看。
- **Orca 甩开了全榜，其余前十在降温。** 两期都有增量的 59 个仓库里，按实际时长 **28 个加速、31 个放缓**（按原始增量是 36 与 21，另有两个持平；原始增量因为窗口更长而偏高；CoStrict 从 −1 到 0、OpenClaw 不计入）。前十席约 47,432/周，上期约 45,646（涨 4%），但这全是 Orca 一家：其余九席约 32,763/周，上期其余九席约 36,730（降 11%）；#10 的门槛降约 17%（约 2,176 → 约 1,800/周）。这九个里，六个持平（mattpocock/skills、[ECC](agents/ecc.md)、anthropics/skills、[DeepSeek Harness](agents/deepseek-harness.md)、[Graphify](agents/graphify.md)、[Paperclip](agents/paperclip.md)），两个放缓（[Superpowers](agents/superpowers.md)、[CLI-Anything](agents/cli-anything.md)），一个提速（addyosmani/agent-skills）。
- **[Orca](agents/orca.md) 连续第三个窗口坐 #1**，涨 65% 到约 14,669/周，按周率领先 #2 约 9,478/周。自 mattpocock/skills（10-07 → 10-21）之后还没有仓库连坐三个窗口的 #1，infra 仓库则从来没有过。它发了十一个桌面版本，和上期一样多，所以发版节奏解释不了这次跳涨。
- **上期的两个尖峰都保住了一部分涨幅。** Superpowers 还回 21%，守在 #3，保住约一半的涨幅；CLI-Anything 还回 26%，守在 #5，保住约 70%。它们上一次查不到原因的跳增，下一期还回得更多（Superpowers 11-04 之后还回 29%，CLI-Anything 10-21 之后还回 56%）。两个仓库在窗口里都没有变化：Superpowers 11 月 3 日以来没有提交，CLI-Anything 9 月 22 日以来没有提交，所以本图仍找不到原因。
- **agent 跌到只剩一席，是 33 个记录窗口里最少的。** DeepSeek Harness（#7）是唯一留下的 agent；此前最少是两席。[Open Code Review](agents/open-code-review.md) 降 28% 到第 13，连续在榜停在两个窗口；[Hermes Agent](agents/hermes-agent.md) 第 11，持平（涨 8%），差 #10 共 33。skills 占**五席**（#2、#3、#4、#6、#10），连续**第六个**窗口全是通用集合（上一期写成第三个，是数错了：10-28 以来 skills 的每一席都是通用集合）。infra 占**四席**（#1、#5、#8、#9），追平上期创下的纪录。
- **长连续。** Superpowers 与 mattpocock/skills 各自延长到连续在榜 28 个窗口，DeepSeek Harness 13 个，anthropics/skills 6 个。mattpocock/skills 从上期的 #4 回到 #2；DeepSeek Harness 滑到 #7，是它最低的名次。addyosmani/agent-skills 离榜一个窗口后回到 #10。
- **上期收录的两个项目有了第一个增量。** [DeerFlow](agents/deer-flow.md) +306（约 278/周，第 32），[nanobot](agents/nanobot.md) +207（约 188/周，第 38）。
- **模型层：没有新的编码模型，也没有换默认，老模型在下线。** (1) **Google 发布 Gemini 4 Live**（12 月 2 日，`gemini-4-live`），上 Gemini Live API，是实时语音模型，不是编码模型。12 月 1 日 Google 弃用 **Gemini 4 Argon**：12 月 15 日起 AI Studio 里不能再选它，发往 `gemini-4-argon` 的 API 请求会路由到 `gemini-4-carbon`。同一份 changelog 把 `gemini-2.5-pro` 路由到 `gemini-3.8-flash`（以及 `gemini-2.5-flash` 路由到 `gemini-3.5-flash-lite`）的生效日期定在 12 月 1 日。[Gemini CLI](agents/gemini-cli.md) 源码里的默认仍是 `gemini-2.5-pro`（该文件最后一次改动在 11 月 5 日），所以按 Google 的公告，用 Gemini API key 走这个默认的用户现在应该会落到 `gemini-3.8-flash`；公告说的是 API 请求，本图没法从客户端确认路由。它的正式版 `v0.72.0`（12 月 2 日）没有模型相关条目。(2) **Anthropic 在 API 上下线了 Claude Sonnet 4.5**（11 月 30 日，请求现在会报错），并移除了 Opus 4.8 的 fast 模式；GitHub Copilot 同日弃用 Claude Opus 4.8 (fast)。Claude Managed Agents 在 Amazon Bedrock 上线 beta（12 月 1 日）。OpenAI 的 API changelog 本窗口没有模型条目。(3) **被跟踪的编码 agent 没有一个在正式版里换主默认：**[Codex CLI](agents/codex.md) `rust-v0.173.0`（12 月 2 日）、[Claude Code](agents/claude-code.md) `v2.1.333`–`v2.1.335`、[OpenCode](agents/opencode.md) `v2.4.2`–`v2.4.4` 都没有换默认；[Pi](agents/pi.md) `v1.7.0`（11 月 27 日）只是因为上游下线，换了两个 provider 的默认（Cloudflare 换成 `@cf/zai-org/glm-5.3`，`ant-ling` 换成 `Ling-3.1-flash`）。详见[市场事件](market-events.md)。
- **安全：Goose 三条公告，Hermes Agent 补发一条。** [Goose](agents/goose.md) 11 月 26 日发布三条 High 级公告，都在同日发布的 `1.61.1` 修复：在 ACP 会话加载时，recipe 参数模板注入会执行 shell 命令（`1.55.0`–`1.61.0`）；导入的会话里伪造的工具审批会在打开时执行 shell 命令（`1.61.1` 之前）；Goose Desktop 会从当前工作目录加载 `.env`，所以克隆下来的仓库可以在启动时执行代码（`1.0.0`–`1.61.0`）。用 Goose 的请升级到 `1.61.1`。[Hermes Agent](agents/hermes-agent.md) 发布 GHSA-8hwc-9vw4-p6q9（High，12 月 2 日）：消息网关上任何被允许的聊天用户都能通过 `/goal gate add` 在宿主机执行 shell 命令。影响 `0.20.1` 起、`0.21.1` 之前的版本，`0.21.1` 早在这次披露之前就已修复。
- **[Flowise](agents/flowise.md) 的仓库已归档。** 本次抓取时 `FlowiseAI/Flowise` 是只读状态。它最后一次推送在 8 月 13 日，GitHub 不显示归档日期；本图没找到公告，此前也没有记录。profile 已加带日期的说明。
- **Microsoft Agent Framework 的仓库重新公开，但 star 清零了。** `microsoft/agent-framework` 在 11 月 18 日和 11 月 25 日两次抓取时返回 404。本次抓取时它又能打开，创建日期不变（2025-04-28），12 月 3 日还有提交进来，但只有 **137 个 star**，11 月 11 日抓取时是 14,627。本图没找到相关公告。它从本期起恢复跟踪，下一期才有第一个增量，旧的 star 历史接不上。
- **本次抓取起有九个仓库进入 star 跟踪：**11 月 27 日写好 profile 的八个，[T3 Code](agents/t3-code.md)（88.2k）、[herdr](agents/herdr.md)（54.1k）、[CowAgent](agents/cowagent.md)（48.2k）、[oh-my-pi](agents/oh-my-pi.md)（40.4k）、[QwenPaw](agents/qwenpaw.md)（38.5k）、[ZeroClaw](agents/zeroclaw.md)（33.7k）、[NanoClaw](agents/nanoclaw.md)（31.2k）、[Paseo](agents/paseo.md)（26.9k），再加上 [Microsoft Agent Framework](agents/microsoft-agent-framework.md)。它们下一期才有第一个增量。
- **本周没有新 profile，但扫描又找到了覆盖缺口。** 按产品形态搜，找到八个本图从未提过的仓库，已在 2026-12-03 单独做了一轮 profile（见[更新记录](CHANGELOG.md)）：[garrytan/gstack](https://github.com/garrytan/gstack)（143.3k，MIT），自述是给 Claude Code 和其他编码 agent 用的审查、QA、破坏性命令拦截和自带证据的 PR；[farion1231/cc-switch](https://github.com/farion1231/cc-switch)（159.0k，MIT），给 Claude Code、Codex、OpenCode、DeepSeek Harness 等用的桌面 "All-in-One assistant"；[Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything)（95.3k，MIT），把代码变成可以查询的知识图谱；[musistudio/claude-code-router](https://github.com/musistudio/claude-code-router)（38.5k，MIT），在多个模型之间路由的本地控制面；[ParadevAI/Paradev](https://github.com/ParadevAI/Paradev)（17.1k，MIT），自称 "an open-source Codex App and Conductor alternative"，用来并行跑编码 agent；[NanmiCoder/cc-haha](https://github.com/NanmiCoder/cc-haha)（15.7k），本地优先的 Claude Code 桌面工作台；以及两个开源个人 agent，[elie222/rakazo](https://github.com/elie222/rakazo)（10.9k，Apache-2.0），自称 "an open-source Grok Bot alternative"，模型和沙箱自己选；[n8n-io/nod](https://github.com/n8n-io/nod)（6.4k，Apache-2.0），本地优先、自带一台电脑的个人 agent。[wangzan101/Mika](https://github.com/wangzan101/Mika)（10.7k）、[mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)（9.8k）和 [janestreet/agent_skills](https://github.com/janestreet/agent_skills)（15.0k）仍在候补。其他高 star 结果是单个 skill 或不在范围内。
- 里程碑（按原始整数核过，不是表里四舍五入的数）：**mattpocock/skills 33.5 万**、**Superpowers 33 万**、**ECC 31.5 万**、DeepSeek Harness **29 万**、[OpenCode](agents/opencode.md) **23 万**、**Graphify 15.5 万**、**Orca 15 万**、[LangChain](agents/langchain.md) **15 万**、[Pi](agents/pi.md) **12.5 万**、[claude-mem](agents/claude-mem.md) **12 万**、**CLI-Anything 7 万**、[LiteLLM](agents/litellm.md) **6.4 万**、[Goose](agents/goose.md) **5.7 万**、[OpenHuman](agents/openhuman.md) **4.3 万**、[Langfuse](agents/langfuse.md) **3.8 万**，以及按千位算的 [DeerFlow](agents/deer-flow.md) **8.6 万**、CodeGraph **7.9 万**、[Cline](agents/cline.md) **7.2 万**、[Open Interpreter](agents/open-interpreter.md) **6.9 万**、两个科研集合 **5.9 万**、[Open Code Review](agents/open-code-review.md) **5.8 万**、[Qwen Code](agents/qwen-code.md) **3.1 万**、[Grok Build](agents/grok-build.md) **2.8 万**、[QM](agents/qm.md) **1.6 万**、[ZCode](agents/zcode.md) **9k**。差一点：Hermes Agent **差 11** 到 26.8 万，[Claude Code](agents/claude-code.md) 差 22 到 15.8 万，anthropics/skills 差 69 到 20.4 万，[SWE-agent](agents/swe-agent.md) 差 86 到 2.1 万。
- [OpenClaw](agents/openclaw.md) 仍是绝对第一，395.6k star（+422，按实际时长降 18%）；已写 profile，但不进增量榜，因为这么大的项目周度增量噪声太大。

<details>
<summary>更多窗口笔记：skills 浪潮占比、OpenClaw，以及前 10 之外还在涨的项目</summary>

- `.claude/skills` 浪潮**占前十中的五席**：#2、#3、#4、#6、#10，连续第六个窗口全是通用集合；addyosmani/agent-skills 回榜，把上期少掉的一席补了回来。政策不变：curated 集合作为 Skills Wave 条目跟踪，在 [Agent Skills](comparisons/agent-skills.md) 页比较；框架端通过 [Superpowers](agents/superpowers.md) 和 [ECC](agents/ecc.md) 写 profile。
- 刚好卡在榜外（按实际时长）：[Hermes Agent](agents/hermes-agent.md) 268.0k（+1,949）第 11，持平（涨 8%），发了 `v0.23.5`、`v0.23.6` 和每日 canary 构建；[claude-mem](agents/claude-mem.md) 121.5k（+1,830）第 12，持平（涨 7%）；[Open Code Review](agents/open-code-review.md) 58.0k（+1,725）第 13，降 28%，五个版本（`v1.14.4`–`v1.14.8`）；[OpenCode](agents/opencode.md) 230.8k（+1,709）第 14，涨 13%；[Pi](agents/pi.md) 125.4k（+1,590）第 15，涨 24%，发了 `v1.7.0`；academic-research-skills 59.5k（+991）第 16，降 18%；scientific-agent-skills 59.4k（+989）第 17，涨 15%；[Claude Code](agents/claude-code.md) 158.0k（+947）第 18，持平（降 5%），三个版本（`v2.1.333`–`v2.1.335`）；[n8n](agents/n8n.md) 213.0k（+900）第 19，降 35%；[CodeGraph](agents/codegraph.md) 79.5k（+812）第 20，持平（涨 2%）。OpenClaw 不进榜，所以这些榜外名次也按同样口径算。
- **两个科研集合并驾齐驱。** academic-research-skills 放缓 18%，scientific-agent-skills 提速 15%，两者原始增量只差 2（+991 对 +989）；academic-research-skills 现在领先 92（59,531 对 59,439），上期是 90。[Gemini CLI](agents/gemini-cli.md) 涨 126%（+452，第 26），有一个正式版（`v0.72.0`）。[QM](agents/qm.md) 涨 609%（+413，第 28），发了三个桌面版本（`desktop-v0.1.8`–`v0.1.10`）。[Grok Build](agents/grok-build.md) 涨 320%（+240，第 35），9 月 29 日以来没有提交。[LangChain](agents/langchain.md) 涨 141%（+367，第 29），越过 15 万。[mini-swe-agent](agents/mini-swe-agent.md) 上期涨 63% 之后还回 39%（+217）。
- 本窗口仍在涨但没进前 10（按增量，日历 8 天的原始口径）：[Hermes Agent](agents/hermes-agent.md) 268.0k（+1,949）、[claude-mem](agents/claude-mem.md) 121.5k（+1,830）、[Open Code Review](agents/open-code-review.md) 58.0k（+1,725）、[OpenCode](agents/opencode.md) 230.8k（+1,709）、[Pi](agents/pi.md) 125.4k（+1,590）、[academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 59.5k（+991）、[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 59.4k（+989）、[Claude Code](agents/claude-code.md) 158.0k（+947）、[n8n](agents/n8n.md) 213.0k（+900）、[CodeGraph](agents/codegraph.md) 79.5k（+812）、[TradingAgents](https://github.com/TauricResearch/TradingAgents) 124.6k（+807）、[Codex CLI](agents/codex.md) 137.2k（+804）、[Browser Use](agents/browser-use.md) 122.7k（+638）、[LiteLLM](agents/litellm.md) 64.4k（+523）、[OpenHands](agents/openhands.md) 94.8k（+499）、[Gemini CLI](agents/gemini-cli.md) 109.6k（+452）、[Ruflo](agents/ruflo.md) 82.8k（+414）、[QM](agents/qm.md) 16.2k（+413）、[LangChain](agents/langchain.md) 150.3k（+367）、[LangGraph](agents/langgraph.md) 45.8k（+360）、[Langfuse](agents/langfuse.md) 38.2k（+332）、[DeerFlow](agents/deer-flow.md) 86.1k（+306）、[Goose](agents/goose.md) 57.3k（+290）、[jcode](agents/jcode.md) 22.3k（+241）、[Grok Build](agents/grok-build.md) 28.1k（+240）、[mini-swe-agent](agents/mini-swe-agent.md) 10.3k（+217）、[CrewAI](agents/crewai.md) 61.5k（+217）、[nanobot](agents/nanobot.md) 50.5k（+207）、[OpenHuman](agents/openhuman.md) 43.0k（+171）、[Qwen Code](agents/qwen-code.md) 31.1k（+170）、[agentmemory](https://github.com/rohitg00/agentmemory) 30.8k（+168）、[Cline](agents/cline.md) 72.0k（+156）、[anthropics/financial-services](https://github.com/anthropics/financial-services) 41.7k（+146）、[ZCode](agents/zcode.md) 9.0k（+129）、[eve](agents/eve.md) 6.2k（+122）、[LlamaIndex](agents/llamaindex.md) 53.1k（+121）、[12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.5k（+119）、[Omnigent](agents/omnigent.md) 11.7k（+112）、[Trail Code (Graft)](agents/graft.md) 11.6k（+101）、[Aider](agents/aider.md) 50.3k（+91）、[Letta (MemGPT)](agents/memgpt.md) 25.6k（+91）、[AutoGPT](agents/autogpt.md) 188.3k（+78）、[Open Interpreter](agents/open-interpreter.md) 69.0k（+58）、[Kimi Code](agents/kimi-code.md) 8.4k（+56）、[Continue](agents/continue.md) 36.6k（+53）、[SWE-agent](agents/swe-agent.md) 20.9k（+44）、[TrueForge](agents/trueforge.md) 6.7k（+41）、[OpenHarness](agents/openharness.md) 16.3k（+33）、[Flowise](agents/flowise.md) 55.6k（+15）、[MiMoCode](agents/mimocode.md) 13.8k（+7）、[CodeWhale](agents/codewhale.md) 41.2k（+3）

</details>

### 排名趋势

每周 Top 10 自开始追踪以来的名次变化——一条折线一个项目，折线中断表示该周掉出榜单：

<p align="center">
  <img src="../assets/heat-trend-zh.svg" alt="每周热度排行趋势图（bump chart）" width="100%" />
</p>

同样的窗口按"每层占几席"来读——就是每周叙事里那条 skills 浪潮故事的量化版：

<p align="center">
  <img src="../assets/heat-composition-zh.svg" alt="每周 Top 10 按层构成（堆叠柱状图）" width="100%" />
</p>

按类别的完整存量排行——Agent 榜、Agent 基础设施榜、Skill 榜及各自的垂类榜，按 star 总量排序——见 [rankings/](rankings/README.md)。

## 榜单之外

热度告诉你该看什么。这六页告诉你该选什么：

- **[能力矩阵](capabilities/matrix.md)** —— 每个项目在九个统一[能力维度](capabilities/README.md)上并排打分（●/◐/○/—），按路线分组。回答"就这项能力而言，谁把它当核心强项"。
- **[基准与计费](comparisons/benchmarks-and-billing.md)** —— 前沿模型能力，加上每个编码 agent 怎么计费。模型层分档按量之后，"这个任务用哪一档"就是选型决策本身。本图不列价格，也不比较价格。
- **[记忆方案对比](comparisons/memory-approaches.md)** —— "有记忆"这句话背后的七种不同含义，从自编辑存储到被动语义召回，以及你要持久化什么就该选哪种。
- **[消费级个人 agent](comparisons/personal-agents.md)** —— 你把日常交出去的那类 agent——ChatGPT dots、Gemini Task、Claude、Muse、Grok Bot、Cue、豆包、千问、AutoGLM、元宝、Today——按事实和控制力比较，而不是按热度，因为闭源产品没有可供排名的公开数字。
- **[Agent Skills](comparisons/agent-skills.md)** —— skill 是什么、哪些 agent 能加载它，以及最大的五个集合和框架（mattpocock/skills、Superpowers、ECC、anthropics/skills、addyosmani/agent-skills）在类型、体量、维护者和许可证上的对比，外加装别人的 skill 前要查什么。集合在这里比较，不单独写 profile。
- **[观测与评估](comparisons/observability-and-evals.md)** —— 上面这一切之下的那一层：agent 一旦无人值守地跑起来，故障就不再长得像崩溃，而是长得像静默的质量漂移。对比 [Langfuse](agents/langfuse.md)、Opik、Phoenix、Helicone、LangSmith 等——并理清这个领域里"开源"的四种不同含义。

## 市场脉搏

当下影响选型的三条结构性主线——完整的日期与来源档案见[市场事件](market-events.md)：

- **`.claude/skills` 浪潮占五席，mattpocock/skills 仍领先 Superpowers**（2026-05 起）：curated skill 合集与 skills 框架六个月来一直占据每周热度前 10 的 2 到 6 席，席位数一直在轮换而不是不动：6/10，然后 2/10、3/10、4/10、5/10、3/10，连续四个窗口 4/10，连续两个窗口 5/10（2026-11-11 与 11-18，第一次五席全是通用集合），2026-11-25 是 4/10，[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 回榜后现在又是 **5/10**（2026-12-03）：[mattpocock/skills](https://github.com/mattpocock/skills)、[Superpowers](agents/superpowers.md)、[ECC](agents/ecc.md)、[anthropics/skills](https://github.com/anthropics/skills) 和 addyosmani/agent-skills，全是通用集合。mattpocock（338,397）领先 Superpowers（332,021）6,376，所以本图跟踪的最大集合是一个个人目录，正是本图自 6 月以来提示的单人风险；本窗口领先略有扩大（5,716 对 5,654）。ECC（315,687）排第三。本图通过 Superpowers 和 ECC 写框架端的 profile，集合放在 [Agent Skills](comparisons/agent-skills.md) 页比较。
- **两家的模型阶梯每一级都有人了，Google 也有了新的顶端**：[Claude Fable 5.2](agents/claude-fable-5.md)（11 月 9 日）、[GPT-6 Astra](agents/gpt-6-astra.md)（9 月 3 日）和 Google 的 **Gemini 4 Carbon**（10 月 28 日发布，11 月 10 日进入 Gemini API）在顶端；往下是 **Opus 5.5**（9 月 22 日）、中间档 **Sonnet 5.5**（9 月 28 日，Claude Code 的默认）与 **GPT-6.2 Sol**（11 月 17 日，11 月 20 日起是 Codex 的默认，接替 GPT-6.1 Sol），再往下是最低档 **GPT-6 Luna**（9 月 22 日）与 **Claude Haiku 5.5**（10 月 7 日）。**10 月 26 日** OpenAI 又加了 **GPT-6.1 Terra**，可在 Codex 里选用，但没有设为默认。Google 的 **Gemini 4 Argon** 于 **10 月 13 日**开放付费 API，**12 月 1 日**被弃用（12 月 15 日起 API 请求路由到 Carbon），**Gemini 4 Neon**（11 月 18 日）位于 Carbon 与 **Gemini 4 Hydrogen**（11 月 12 日）之间；Meta 于 10 月 12 日发布 **Muse Wonder**。开放权重一侧，**Kimi K3.1 Pro** 的权重最晚 11 月 5 日已公开。见[基准与计费](comparisons/benchmarks-and-billing.md)。
- **产品边界在向上坍缩**：OpenAI 把 Codex 并入 ChatGPT 应用（7 月 9 日），又在 DevDay（9 月 29 日）用可在任何设备上使用的可复用云端环境，把它进一步搬离笔记本——OpenAI 侧的"选哪个 coding agent"继续在变成"你怎么用 ChatGPT"。打包默认模型一个月里换了两次：`rust-v0.153.4`（9 月 4 日）起是 [GPT-6 Astra](agents/gpt-6-astra.md)，`rust-v0.159.1`（9 月 29 日）起是 **GPT-6.1 Sol**，`rust-v0.161.0`（10 月 7 日）把它带到主发布线。`0.162.0`（10 月 8 日）起 TUI 还会跟随服务端的模型默认，所以实际生效的默认不发版也能变；**10 月 14 日** OpenAI 又让 GPT-5.5 从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）。"没有被跟踪的编码 agent 在发版里换默认"的连续纪录在 11 月 9 日停在五个窗口，但不是 Codex 换的：[Claude Code](agents/claude-code.md) 把 Fable 默认换成 5.2，[Pi](agents/pi.md) 把 `anthropic` provider 的默认换成 Opus 5.5；Codex 的主默认自 9 月 29 日起一直是 GPT-6.1 Sol，直到 **`rust-v0.171.0`（11 月 20 日）换成 GPT-6.2 Sol**；同一天 [Pi](agents/pi.md) `v1.6.0` 也把它的 OpenAI 系 provider 换了过去。如果你按默认值跑 Codex，仍然请钉死模型 id——同时要知道钉死的模型也可能被下线；这两样产品都不会替你固定住。详见 [Codex](agents/codex.md)。

## 先把地图摊开

<p align="center">
  <img src="../assets/route-map-zh.svg" alt="AI Agent 选型地图——16 条路线按五类决策分组" width="100%" />
</p>

| 路线 | 代表项目 | 常见使用者 |
| --- | --- | --- |
| 直接执行型 | [Claude Code](agents/claude-code.md), [Aider](agents/aider.md), [Codex](agents/codex.md), [Kimi Code](agents/kimi-code.md), [MiMoCode](agents/mimocode.md), [CodeWhale](agents/codewhale.md), [ZCode](agents/zcode.md), [CodeBuddy](agents/codebuddy.md), [OpenCode](agents/opencode.md), [Gemini CLI](agents/gemini-cli.md), [Qwen Code](agents/qwen-code.md), [Grok Build](agents/grok-build.md), [Devin](agents/devin.md), [Jules](agents/jules.md), [oh-my-pi](agents/oh-my-pi.md), [cc-haha](agents/cc-haha.md) | 想把明确 coding 任务交给 agent 的人（见[终端编码 CLI 对比](comparisons/coding-cli-agents.md)） |
| Agent harness 框架 | [DeepSeek Harness](agents/deepseek-harness.md), [Pi](agents/pi.md), [jcode](agents/jcode.md), [OpenHands](agents/openhands.md), [SWE-agent](agents/swe-agent.md), [mini-swe-agent](agents/mini-swe-agent.md), [OpenHarness](agents/openharness.md), [QM](agents/qm.md), [Omnigent](agents/omnigent.md), [TrueForge](agents/trueforge.md) | 想自己掌控 agent loop、工具表面和权限，而不是直接接受厂商成品的人——QM 和 Omnigent 把这条推到"在一层之下同时跑*多个* harness"（见 [harness 框架对比](comparisons/agent-harness-frameworks.md)） |
| 前沿 agentic 模型 | [Claude Fable 5.2](agents/claude-fable-5.md), [Claude Opus 5](agents/claude-opus-5.md), [GPT-6 Astra](agents/gpt-6-astra.md), [GPT-5.5](agents/gpt-5.5.md) | 在选要接入自己 agent 系统的模型，或在评估 Anthropic / OpenAI 系 agent 能力上限的人——天花板（Fable 5.2、Astra）和你实际会跑的下一档是两个独立决策（Opus 5 曾是 Claude Code 的默认 Opus，9 月 22 日由 Opus 5.5 接替；9 月 28 日默认 Sonnet 也换成了 Sonnet 5.5） |
| 开放权重 agentic 模型 | [Kimi K3](agents/kimi-k3.md), [GLM-5.3](agents/glm-5.md), [DeepSeek V4](agents/deepseek-v4.md), [Qwen3-Coder](agents/qwen3-coder.md) | 想在自己托管、自己承担许可的权重上拿到前沿级能力的人——这和在几个闭源天花板之间做选择是两个不同的决策 |
| Agentic skills 框架 | [Superpowers](agents/superpowers.md), [ECC](agents/ecc.md), [gstack](agents/gstack.md) | 想要一套方法论 + 可组合 skills 层、能接到 Claude Code、Codex、Cursor 等 agent 之上的人 |
| 工作流 / orchestration layer | [oh-my-claudecode](agents/oh-my-claudecode.md), [oh-my-codex](agents/oh-my-codex.md), [Ruflo](agents/ruflo.md), [Orca](agents/orca.md), [Paperclip](agents/paperclip.md), [T3 Code](agents/t3-code.md), [Paseo](agents/paseo.md), [herdr](agents/herdr.md), [Paradev](agents/paradev.md) | 已经认可 Claude Code 或 Codex，只想在上面补强 orchestration 的人（Ruflo 把这条进一步推到跨机器联邦和 100+ 专用 agent）；Orca 和 Paperclip 同时调度多个不同的 agent |
| 编辑器中心工作流 | [Cursor](agents/cursor.md), [Windsurf](agents/windsurf.md), [Google Antigravity](agents/antigravity.md), [TRAE](agents/trae.md), [Continue](agents/continue.md) | 想让编辑器本身保持在工作流核心的人 |
| review-first 自动化 | [Cline](agents/cline.md), [GitHub Copilot](agents/github-copilot.md), [Froge Code](agents/froge-code.md), [CoStrict](agents/costrict.md), [Open Code Review](agents/open-code-review.md) | 想把 review 和人工控制留在核心的人（CoStrict 加了企业严格流程 + 私有化部署；Open Code Review 只做评审，为 CI 里的准确率调优） |
| 管理式后台路径 | [Claude Managed Agents](agents/claude-managed-agents.md) | 需要 Anthropic 的定时、云端或后台工作流的人 |
| 消费级个人 agent | [ChatGPT dots](agents/chatgpt-dots.md), [Gemini Task](agents/gemini-task.md), [Claude（Cowork）](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse（Meta）](agents/meta-muse.md), [Grok Bot](agents/grok-bot.md), [Cue（Manus）](agents/manus-cue.md), [豆包](agents/doubao.md), [千问 App](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [元宝](agents/yuanbao.md), [Today](agents/today-ai.md) | 想把跑腿、收件箱、预订或手机交给一个以产品形式出售、而不是自己运行的 agent 的人（见[个人 agent 对比](comparisons/personal-agents.md)） |
| 通用自主 agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | 想要通用自主任务执行的人（ml-intern 是 ML 工程取向的特化版本；WorkBuddy 和 Kimi Work 把同一套循环对准桌面知识工作，而不是代码仓库） |
| 自建系统 | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | 想自己搭 agent 平台的团队 |
| 运行时 & 工具 | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | 需要工作流自动化、代码执行、LLM 网关、agent 上下文基础设施、agent 驱动 CLI 或可视化构建器的团队 |
| 观测与评估 | [Langfuse](agents/langfuse.md) | agent 已经跑在生产上，需要知道它做了什么、花了多少、质量有没有漂移的人（见[观测与评估](comparisons/observability-and-evals.md)） |
| 浏览器 agent | [Browser Use](agents/browser-use.md) | 任务活在一个没有 API 的网站上的人——这和"agent 怎么改文件"是两个问题，因为它决定的是允许一个 agent 以你的身份在开放互联网上做什么 |
| 自托管 / 本地 runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | 需要端侧隐私、长期运行、本地控制、渠道、设备或个人数据生活集成能力的人 |

## 当前已覆盖的主流项目

已收录 116 个项目，按形态分组。展开任意一组，或到 [agents/](agents/README.md) 浏览完整的路线表与覆盖表。

<details>
<summary><strong>编码 agent、编辑器与编排</strong>（42 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [Aider](agents/aider.md) | 直接执行 | 终端优先、贴近 git 的 AI 结对编程 |
| [Claude Code](agents/claude-code.md) | 直接执行 | 本地和 IDE 优先的 coding agent |
| [Claude Managed Agents](agents/claude-managed-agents.md) | 管理式后台路径 | Anthropic 管理式 / 云端执行工作流映射 |
| [Codex](agents/codex.md) | 直接执行 | ChatGPT 应用内的 coding agent，支持异步云端委派 |
| [oh-my-claudecode](agents/oh-my-claudecode.md) | 工作流层 | Claude Code 之上的 teams-first orchestration layer |
| [oh-my-codex](agents/oh-my-codex.md) | 工作流层 | 为 Codex CLI 增强工作流、teams 和持久状态 |
| [Orca](agents/orca.md) | 工作流 / orchestration layer | 开源桌面应用：把任意 CLI coding agent 放进各自的 git worktree 并排跑，带评审、浏览器、远程服务器和手机端 |
| [T3 Code](agents/t3-code.md) | 工作流 / orchestration layer | 开源控制面：一个 server 驱动 Claude Code、Codex 等十个 agent（外加任何 ACP agent），桌面、网页、手机三端共用 thread；新 thread 默认 Full access |
| [Paseo](agents/paseo.md) | 工作流 / orchestration layer | "agentic development environment"：一个 daemon 把你已有的编程 agent 放进各自的 worktree 并行跑，桌面、手机、网页、CLI 四端接入，agent 之间可跨 provider 互相委派 |
| [herdr](agents/herdr.md) | 工作流 / orchestration layer | 一个 Rust 单文件的类 tmux 终端工作区，追踪每个 pane 里的 agent 是在工作、被卡住还是空闲，并提供 CLI 和 socket API 来启动、发 prompt、等待 agent |
| [Paradev](agents/paradev.md) | 工作流 / orchestration layer | 开源桌面工作区（原名 Superset），在并行 worktree 里跑 Claude Code、Codex 等 22 个 CLI agent，带 diff 审查和 PR 合并；内置的 Claude Code 与 Codex 预设会跳过权限确认，自动化和云端工作区要付费套餐 |
| [Cursor](agents/cursor.md) | 编辑器中心平台 | 覆盖本地编码、云端 agent 和集成的 AI 编辑器 |
| [GitHub Copilot](agents/github-copilot.md) | 平台 | VS Code + GitHub 里的多表面 agent 平台 |
| [Cline](agents/cline.md) | review-first 执行 | 编辑器内 approval-first coding agent |
| [Windsurf](agents/windsurf.md) | AI 原生 IDE | 以 Cascade 为中心的 AI IDE |
| [Google Antigravity](agents/antigravity.md) | 编辑器中心工作流 | 谷歌的 agent 优先平台：agent 桌面应用、`agy` CLI、独立 IDE 和编辑器扩展共用一套为 Gemini 调优的 harness；免费档按周封顶，闭源 |
| [TRAE](agents/trae.md) | 编辑器中心工作流 | 字节跳动的 AI IDE：VS Code 风格的 IDE 加 AI 主导的 SOLO 模式，另有跑并行、云端和定时任务的 Agent 窗口；国际版与国内版分开；不开隐私模式，对话可能被用于训练 |
| [OpenHands](agents/openhands.md) | 开源执行 | 开源 AI 软件工程 agent |
| [Devin](agents/devin.md) | 托管执行 | 端到端软件工程执行 |
| [Jules](agents/jules.md) | 托管云端执行 | GitHub 连接、PR 回收的 coding delegation |
| [Continue](agents/continue.md) | 编辑器中心 | 支持自选模型的开源 IDE 扩展 |
| [Froge Code](agents/froge-code.md) | review-first 自动化 | 当前按 Automagik Genie 暂定映射 |
| [Pi](agents/pi.md) | Agent harness 框架 | 极简终端 coding agent harness，多 LLM provider 支持 |
| [jcode](agents/jcode.md) | Agent harness 框架 | Rust 多会话 coding harness——启动最快、provider 中立 OAuth、被动语义记忆 |
| [CodeWhale](agents/codewhale.md) | 直接执行 | provider 中立的 Rust 终端 coding agent，40 多条 provider 路线，默认仍是 DeepSeek（原 DeepSeek-TUI） |
| [Kimi Code](agents/kimi-code.md) | 直接执行 | Moonshot AI 官方、Kimi 原生的终端 coding CLI（kimi-cli 继任者） |
| [MiMoCode](agents/mimocode.md) | 直接执行 | 小米官方的 MiMo 终端 coding agent，内置跨会话记忆 |
| [Grok Build](agents/grok-build.md) | 直接执行 | SpaceXAI 官方的 Rust 终端 coding agent——全屏 TUI、headless CI 模式、ACP 编辑器服务 |
| [CoStrict](agents/costrict.md) | review-first 自动化 | Cline 血统的企业 coding agent，含严格标准化流程、AI 代码评审、私有化部署 |
| [SWE-agent](agents/swe-agent.md) | Agent harness 框架 | Princeton + Stanford 的 SWE-bench 原始 harness，single-YAML 配置 |
| [mini-swe-agent](agents/mini-swe-agent.md) | Agent harness 框架 | SWE-agent 的 ~100 行 Python 接班版，SWE-bench Verified 仍 >74% |
| [OpenHarness](agents/openharness.md) | Agent harness 框架 | HKUDS 的 10 子系统开源 agent harness，43+ 工具、兼容 anthropics/skills、支持 MCP |
| [Omnigent](agents/omnigent.md) | Agent harness 框架 | 元 harness——在一个会话里混用 Claude Code、Codex、Cursor、OpenCode、Hermes、Pi，带策略与云沙箱 |
| [OpenCode](agents/opencode.md) | 直接执行型 | 体量最大的厂商中立开源编码 agent，22.2 万 star（2026-10-28），MIT |
| [oh-my-pi](agents/oh-my-pi.md) | 直接执行型 | Stencil Labs 基于 [Pi](agents/pi.md) 的 fork：内置 LSP、调试器、subagent、60+ provider 和 ACP 的终端编码 agent；审批默认 `yolo` |
| [cc-haha](agents/cc-haha.md) | 直接执行型 | 引擎由 Claude Code 泄露源码改出来的桌面加手机端编码 agent，模型随便换，可在手机和 IM 里审批；自定义的非商用源码可用许可——先读它的来源一节 |
| [Gemini CLI](agents/gemini-cli.md) | 直接执行型 | 谷歌的开源终端 agent，内置搜索接地；2026-06-18 起只服务 Code Assist 标准版/企业版与付费 API key，个人用户已转到 Antigravity CLI |
| [Qwen Code](agents/qwen-code.md) | 直接执行型 | 客户端与权重都开放，可在 OpenAI/Anthropic/Gemini/本地之间运行时切换 |
| [DeepSeek Harness](agents/deepseek-harness.md) | Agent harness 框架 | 一切皆插件的 harness——连 agent 循环本身都能从配置里换掉 |
| [ZCode](agents/zcode.md) | 直接执行型 | 智谱的桌面 agentic 开发环境：长周期 "Goal" 任务，可从微信/飞书/Telegram 远程操控 |
| [CodeBuddy](agents/codebuddy.md) | 直接执行型 | 腾讯云的编程产品线（编辑器插件、CodeBuddy IDE、CodeBuddy Code CLI）：Claude Code 式循环，跨厂商模型目录，带私有云版本 |
| [Open Code Review](agents/open-code-review.md) | review-first 自动化 | 阿里的准确率优先代码评审 CLI——模型外面包确定性流水线，带 CI 与 agent 插件表面 |

</details>

<details>
<summary><strong>自主与自托管 agent</strong>（25 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [AI Edge Gallery](agents/ai-edge-gallery.md) | 端侧本地 runtime | 带 agent skills 的移动端本地 assistant 沙盒 |
| [Goose](agents/goose.md) | 开源本地平台 | 跨 desktop、CLI、API 的可扩展本地 agent |
| [Hermes Agent](agents/hermes-agent.md) | 多 agent / 自托管 | 带 memory、skills、gateway 的长期工作环境 |
| [OpenClaw](agents/openclaw.md) | runtime | 多渠道、多设备、本地优先运行层 |
| [AutoGPT](agents/autogpt.md) | 自主 agent 平台 | 可视化 agent 构建器，带工作流、市场和多模型支持 |
| [Agent Zero](agents/agent-zero.md) | 自主 agent | 自构建自主 agent，动态创建工具 |
| [BabyAGI](agents/babyagi.md) | 实验性 | 开创性自主 agent 实验——教学用，非生产 |
| [Open Interpreter](agents/open-interpreter.md) | 运行时 | 自然语言到本地代码执行，无沙盒 |
| [Mercury Agent](agents/mercury-agent.md) | 自托管多通道 | 主打 CLI + Telegram 的权限硬化 agent，带 token 预算 |
| [ml-intern](agents/ml-intern.md) | 垂直领域自主 agent | Hugging Face 的自主 ML 工程师——基于 HF 生态做研究、写代码、发布 ML 成果 |
| [GenericAgent](agents/generic-agent.md) | 自演进自主 agent | 从小种子起步、每完成任务长出 skill tree 的自主 agent |
| [OpenHuman](agents/openhuman.md) | 自托管 / 本地 runtime | 桌面生活集成 agent，118+ 连接器、本地 Memory Tree、支持 Ollama |
| [Julep](agents/julep.md) | 工作流引擎 | Temporal 支撑的持久化有状态 AI agent 工作流引擎 |
| [QM](agents/qm.md) | Agent harness 框架 | Y Combinator 的多人协作 agent，跑在 Slack 和 web——按人和按房间分作用域、自托管、harness 无关 |
| [WorkBuddy](agents/workbuddy.md) | 通用自主 agent | 腾讯的桌面办公 agent——同一套循环，指向文档、幻灯片与表格 |
| [Kimi Work](agents/kimi-work.md) | 通用自主 agent | 月之暗面的桌面知识工作 agent：挂载文件夹、浏览器自动化、内置 cron |
| [TrueForge](agents/trueforge.md) | Agent harness 框架 | harness 即服务端——一个循环挂在 HTTP API 后面，带聊天 UI、TypeScript SDK 与可嵌入 UI |
| [DeerFlow](agents/deer-flow.md) | 通用自主 agent | 字节跳动的自托管"super agent harness"：主 agent 带 sub-agent、长期记忆、沙箱执行、聊天应用渠道和定时任务 |
| [nanobot](agents/nanobot.md) | 自托管 / 本地 runtime | 小内核自托管个人 agent：一个 gateway 接 WebUI、TUI 和 18 个聊天渠道，带 Dream 记忆与 cron 自动化 |
| [CowAgent](agents/cowagent.md) | 自托管 / 本地 runtime | 自托管个人 agent（前身 chatgpt-on-wechat）：Web 控制台、桌面、手机和包括微信、飞书、钉钉在内的十一个 IM 渠道，带文件记忆、Deep Dream 与 Self-Evolution |
| [QwenPaw](agents/qwenpaw.md) | 自托管 / 本地 runtime | AgentScope 团队的自托管个人助手：Console、TUI 与桌面应用，从钉钉到 Slack 的聊天渠道，基于 ReMe 的三层记忆，一个实例多个 agent |
| [ZeroClaw](agents/zeroclaw.md) | 自托管 / 本地 runtime | 单个 Rust 二进制的自托管 agent runtime：一个 agent 覆盖聊天应用、邮件、语音和 webhook，默认 `supervised` autonomy，中风险操作要等批准 |
| [NanoClaw](agents/nanoclaw.md) | 自托管 / 本地 runtime | 常驻助手：一个小型 Node 宿主把每个 agent 会话放进独立 Docker 容器，默认跑 Claude Agent SDK，从聊天应用接入 |
| [Rakazo](agents/rakazo.md) | 自托管 / 本地 runtime | 自托管的 bot 团队，每个 bot 有自己的 Linux 电脑、记忆和 routine，能拉群、接聊天应用；用你自己模型的开源 Grok Bot 替代品 |
| [Nod](agents/nod.md) | 自托管 / 本地 runtime | n8n 团队出的单主人个人 agent（研究预览），自带沙箱电脑和浏览器；服务端信任检查会在你原话没覆盖的操作前先问你 |

</details>

<details>
<summary><strong>框架与基础设施</strong>（26 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [eve](agents/eve.md) | 自建平台 | Vercel 的文件系统优先 agent 框架——持久化执行、沙箱、审批、渠道、evals |
| [LangChain](agents/langchain.md) | 平台 | 快速搭自定义 agent 的高层框架 |
| [LangGraph](agents/langgraph.md) | 平台 | 搭持久化、有状态 agent workflow 的底层框架 |
| [CrewAI](agents/crewai.md) | 多 agent 框架 | 角色型 agent 协作，快速搭原型 |
| [LlamaIndex](agents/llamaindex.md) | 数据优先框架 | 基于文档和数据的 RAG 与 agentic 应用 |
| [n8n](agents/n8n.md) | 工作流自动化 | 带原生 AI agent 节点和 400+ 集成的可视化工作流平台 |
| [MemGPT](agents/memgpt.md) | 有状态 agent 平台 | 跨会话学习的持久记忆 agent（现名 Letta） |
| [Haystack](agents/haystack.md) | 框架 | deepset 的生产导向 RAG 和 agent 框架 |
| [Semantic Kernel](agents/semantic-kernel.md) | 框架 | 微软的 AI 编排 SDK，支持 .NET、Python、Java |
| [DSPy](agents/dspy.md) | 框架 | 程序化 prompt 优化——编程而非手调 LM |
| [LiteLLM](agents/litellm.md) | 基础设施 | 100+ LLM provider 的统一 API 网关 |
| [Claude Code Router](agents/claude-code-router.md) | 运行时 & 工具 | 带桌面控制面板的本地模型网关：让 Claude Code、Codex、OpenCode、Pi 等编码 agent 都指向一个本机端点，再把每个请求在你的服务商、key 和降级模型之间路由 |
| [CC Switch](agents/cc-switch.md) | 运行时 & 工具 | 给 Claude Code、Codex、Gemini CLI、OpenCode 等编码 CLI 切换模型供应商的桌面应用，可选本地代理做格式转换和故障转移，并统一管理 MCP、skill 和提示词；它不是 agent |
| [Langfuse](agents/langfuse.md) | 基础设施 | 开源的 agent 观测、评估与 prompt 管理（观察 agent，不运行 agent） |
| [Pydantic AI](agents/pydantic-ai.md) | 框架 | 类型安全 Python agent 框架，结构化输出 |
| [Flowise](agents/flowise.md) | 可视化构建器 | 基于 LangChain 的拖拽式 LLM 应用和 agent 构建器 |
| [Ruflo](agents/ruflo.md) | 工作流 / orchestration layer | 面向 Claude 的多 agent 编排平台，支持跨机器联邦、神经记忆和 100+ 专用 agent |
| [Paperclip](agents/paperclip.md) | 工作流 / orchestration layer | 自托管控制平面，像管公司一样管 agent 团队：关联目标的工单、组织架构、预算、审批和定时 routine |
| [CodeGraph](agents/codegraph.md) | 运行时 & 工具 | 为 Claude Code、Cursor、Codex CLI、opencode、Hermes Agent 提供预索引的代码知识图谱 + MCP server |
| [Trail Code (Graft)](agents/graft.md) | 运行时 & 工具 | 把代码上下文写成仓库里互相链接的 markdown，一条命令接进八个以上的 agent |
| [claude-mem](agents/claude-mem.md) | 运行时 & 工具 | 外挂式跨会话记忆：hooks 采集 agent 活动、模型压缩、下次会话注入相关上下文；可选付费托管 observer |
| [Graphify](agents/graphify.md) | 运行时 & 工具 | 把代码库连同文档、PDF 和媒体变成带来源标签的知识图谱，agent 通过 skill、CLI 或本地 MCP server 查询 |
| [Understand Anything](agents/understand-anything.md) | 运行时 & 工具 | 让你的编码 agent 给代码库建一张知识图谱（摘要、架构分层、导览），人在本地 dashboard 里浏览，agent 通过 skill 或 MCP server 查询 |
| [Browser Use](agents/browser-use.md) | 浏览器 agent | 把一个真浏览器交给 agent——打开页面、点击、输入、填表单 |
| [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | 自建系统 | AutoGen 的继任者；跨 Python、.NET、Go 的生产级多 agent 工作流 |
| [CLI-Anything](agents/cli-anything.md) | 运行时 & 工具 | 为任意软件自动生成 Click CLI，让 agent 能驱动没有 API 的应用 |

</details>

<details>
<summary><strong>模型与技能</strong>（11 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [Claude Fable 5.2](agents/claude-fable-5.md) | 前沿 agentic 模型 | Anthropic 的 Mythos 级天花板——你花额度去买的那个模型，2026-11-09 刷新 |
| [Claude Opus 5](agents/claude-opus-5.md) | 前沿 agentic 模型 | Fable 之下的 Opus 档；9 月 22 日之前是 Claude Code 的默认 Opus，此后由 Opus 5.5 接替（9 月 28 日默认 Sonnet 也换成了 Sonnet 5.5） |
| [GPT-6 Astra](agents/gpt-6-astra.md) | 前沿 agentic 模型 | OpenAI 当前的天花板（2026-09-03），面向公众发布的是受限版本 |
| [GPT-5.5](agents/gpt-5.5.md) | 前沿 agentic 模型 | OpenAI 2026 春季的模型，作为 GPT-5.6 到 Astra 的血统参照保留 |
| [Kimi K3](agents/kimi-k3.md) | 开放权重 agentic 模型 | 首个开放的 3T 级模型——2.8T 参数、原生视觉、100 万上下文、自定义许可 |
| [GLM-5.3](agents/glm-5.md) | 开放权重 agentic 模型 | 按厂商数字最强的开放权重编码模型，Apache-2.0——且网安能力不设闸 |
| [DeepSeek V4](agents/deepseek-v4.md) | 开放权重 agentic 模型 | 1.6T 参数下的 MIT；SWE-bench Verified 80.6，且因权重开放而可复现 |
| [Qwen3-Coder](agents/qwen3-coder.md) | 开放权重 agentic 模型 | 塞得进去的那个——80B 里激活约 3B，256K→100 万上下文，跑在你所在的地方 |
| [Superpowers](agents/superpowers.md) | Agentic skills 框架 | 一整套方法论 + 可组合 skills 层，可接到 Claude Code、Codex、Cursor 等 agent 之上 |
| [ECC](agents/ecc.md) | Agentic skills 框架 | 跨 harness 插件：327 个 skill、72 个 subagent、强制 hooks、记忆库和 AgentShield 配置扫描，Claude Code 优先 |
| [gstack](agents/gstack.md) | Agentic skills 框架 | 给 Claude Code 和 Codex CLI 用的审查、QA、破坏性命令拦截和自带检查记录的 PR（另有九个宿主是 experimental），skill 加 hook 形态，公开 A/B 测评并删掉输掉的 skill |

</details>
<details>
<summary><strong>消费级个人 agent</strong>（12 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | 消费级个人 agent | OpenAI 放在 ChatGPT 里的常驻 agent——GPT-6 Astra、自己的云电脑，可在 Slack、Teams 和电话里找到；仅限 Pro，欧洲不可用 |
| [Gemini Task](agents/gemini-task.md) | 消费级个人 agent | Gemini 应用的 agent 模式（原 Spark）——在 Google Workspace 与 Chrome 里定时干活，公开列出确认清单 |
| [Claude（Cowork）](agents/claude-cowork.md) | 消费级个人 agent | Cowork 已并入 Claude 应用——任务可定时、在隔离的云端会话里持续运行，三种命名清楚的审批模式 |
| [Claude Duet](agents/claude-duet.md) | 消费级个人 agent | Anthropic 独立的主动型 agent 应用：早间简报、每隔几小时查一次你的账号、自己的虚拟机，发送、付款、签字、删除前都要你批准；美国候补名单 |
| [Muse（Meta）](agents/meta-muse.md) | 消费级个人 agent | Meta 在自家应用和 WhatsApp 里的跑腿 agent——专属云端虚拟机、一次性卡号付款，美国小范围测试，新加坡已开放 |
| [Grok Bot](agents/grok-bot.md) | 消费级个人 agent | xAI 的一组常驻 Bot，共用 Cursor 云上的一台电脑，可按计划重跑保存的技能 |
| [Cue（Manus）](agents/manus-cue.md) | 消费级个人 agent | Manus 的个人 agent 应用，每个 agent 都有自己的邮箱、电话、钱包和电脑；邀请制抢先体验 |
| [豆包](agents/doubao.md) | 消费级个人 agent | 字节跳动的助手，带工作任务模式，以及在合作手机上操作其他应用的系统级手机助手（Beta） |
| [千问 App](agents/qwen-app.md) | 消费级个人 agent | 阿里的消费级应用变成了跑腿 agent——成品交付、定时任务、外卖、酒店和政务 |
| [AutoGLM](agents/autoglm.md) | 消费级个人 agent | 智谱的手机操作 agent：一个在云手机上干活的免费应用，加上能操作你自己手机的 Apache-2.0 框架 Open-AutoGLM |
| [元宝](agents/yuanbao.md) | 消费级个人 agent | 腾讯的免费助手，Hy3 Agent 功能交付办公文件——WorkBuddy 同一模型家族的消费级那一端 |
| [Today](agents/today-ai.md) | 消费级个人 agent | 主打记忆与主动帮助的个人 AI 助理：早晚间简报、定时任务、云端电脑和 Chrome 插件；中国版数据原则上留在中国大陆，另有国际版 |

</details>

## 可以这样开始

如果还不确定从哪里切入，可以先按这些示意路径读一轮，再按自己的场景分支出去。

| 如果你更像这样 | 推荐阅读路径 | 这条路径会帮你回答什么 |
| --- | --- | --- |
| 我想找一个日常 coding agent，但还没想清楚终端还是编辑器 | [Aider](agents/aider.md) → [Claude Code](agents/claude-code.md) → [终端编码 CLI 对比](comparisons/coding-cli-agents.md) → [Cursor](agents/cursor.md) → [Cline](agents/cline.md) → [use-cases/coding-automation.md](use-cases/coding-automation.md) | 哪个厂商 CLI 配你的模型、终端优先 vs 编辑器中心 vs 强审批控制怎么取舍 |
| 我已经喜欢 Claude Code 或 Codex，但想补强 orchestration | [Claude Code](agents/claude-code.md) → [oh-my-claudecode](agents/oh-my-claudecode.md) → [Codex](agents/codex.md) → [oh-my-codex](agents/oh-my-codex.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | 底层 agent 够不够用，什么时候值得再加一层工作流 |
| 我想搞清楚 2026 模型竞赛怎么改变 agent 选型 | [Claude Fable 5.2](agents/claude-fable-5.md) → [Claude Opus 5](agents/claude-opus-5.md) → [GPT-6 Astra](agents/gpt-6-astra.md) → [Codex](agents/codex.md) → [Claude Code](agents/claude-code.md) → [市场事件](market-events.md) | 前沿档与其下的默认档怎样抬高能力天花板，又怎样影响产品选型 |
| 我想要专用 AI IDE，而不是继续拼装工具 | [Cursor](agents/cursor.md) → [Windsurf](agents/windsurf.md) → [GitHub Copilot](agents/github-copilot.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | AI 原生编辑器和生态型平台怎么区分 |
| 我想把 ticket 交出去，过一会儿再回来验收 | [Codex](agents/codex.md) → [Jules](agents/jules.md) → [Devin](agents/devin.md) → [Claude Managed Agents](agents/claude-managed-agents.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | 异步云端委派和管理式后台自动化有什么差别 |
| 我需要开源、自托管或者更强本地控制面 | [Aider](agents/aider.md) → [OpenHands](agents/openhands.md) → [Goose](agents/goose.md) → [Hermes Agent](agents/hermes-agent.md) → [capabilities](capabilities/README.md) | 终端控制、开源执行和本地运行控制面的取舍 |
| 我不是买产品，而是要搭自己的 agent 体系 | [LangChain](agents/langchain.md) → [LangGraph](agents/langgraph.md) → [capabilities](capabilities/README.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | framework、runtime、product 三者边界怎么分 |

## 免责声明

表格里的 star 数和 7 天增量，都是仓库更新时点抓取的 GitHub 快照；不同周次之间会出现波动，少量取整误差也是正常的。每个项目的描述、厂商和能力总结，反映的是写作时点的公开信息，可能因项目演进、被收购、转型而过时。本仓库提供的是**选型参考**，不是背书、不是投资建议、也不是生产可用性保证。最终决策前请以各项目自己的官方文档为准。