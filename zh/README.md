# AI Agent Map

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](README.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../README.md)
[![Website](https://img.shields.io/badge/%E7%BD%91%E7%AB%99-aiagentmap.dev-0891b2?style=for-the-badge&labelColor=0e7490)](https://aiagentmap.dev/zh/)
[![License](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](../LICENSE)
[![Agent](https://img.shields.io/badge/AGENT-MAP-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md)

<p align="center">
	<a href="https://aiagentmap.dev/zh/"><img src="../assets/banner-zh.svg" alt="画成地铁线路图的 AI Agent Map：五条彩色线路从中央标题向外发散，对应五类决策，每个站是一条路线，标有收录项目数和最多两个代表项目，旁边的发车牌是本周涨星最快的项目" width="100%" /></a>
</p>

AI Agent Map 帮你找到适合自己的 AI agent：横向对比各种 agent 和工具，看清每一个适合谁、不适合谁。

目标很简单：帮读者更快得到一个靠谱的 shortlist。

**想直接在网页上查？** [aiagentmap.dev](https://aiagentmap.dev/zh/) 由本仓库内容生成，手机上也能用，不用注册。

| 网站页面 | 可以做什么 |
| --- | --- |
| [找 agent](https://aiagentmap.dev/zh/agents/) | 按名称搜索，按路线或是否开源筛选 |
| [对比](https://aiagentmap.dev/zh/compare/) | 把两三个 agent 并排比较，并分享链接 |
| [开源](https://aiagentmap.dev/zh/open-source/) | 按用途查看开源项目和各自的许可证 |
| [热度](https://aiagentmap.dev/zh/heat/) | 查看本周涨星最多的项目 |

没找到想要的 agent，或者自己做了一个？[推荐给我们](CONTRIBUTING.md#推荐一个-agent)，收录免费。

## 这个仓库想解决什么

- agent 世界很热闹，但真正帮助选型的内容不多。
- 很多资料会讲理念，却不讲适合什么、不适合什么、代价是什么。
- 大多数人需要的是比较层，不是链接堆。

这个仓库只关注选型：它擅长什么、边界在哪、使用成本是什么。

## 从哪里开始

<p align="center">
  <img src="../assets/decision-zh.svg" alt="决策图：直接用还是自己搭、在哪里运行、想怎么工作，以及对应先看哪些编码 agent。图中项目在代码自动化指南里都有链接" width="100%" />
</p>

上图只管编码 agent，图里每个项目在[代码自动化指南](use-cases/coding-automation.md#先看结论)里都有链接。其他需求从你的问题出发：

| 你现在的问题更像什么 | 先看哪里 |
| --- | --- |
| 我要先得到一个候选 shortlist | [![进入 Agents](https://img.shields.io/badge/%E8%BF%9B%E5%85%A5-Agents-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md) |
| 我想知道哪个 agent 最适合我 | [![阅读 怎么选](https://img.shields.io/badge/%E9%98%85%E8%AF%BB-%E6%80%8E%E4%B9%88%E9%80%89-2563eb?style=for-the-badge&labelColor=1d4ed8)](use-cases/which-ai-agent-is-best.md) |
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

> **最后更新：** 2026-12-30 · **快照窗口：** 2026-12-23 → 2026-12-30（自上次更新以来的增量：**日历 7 天**，按抓取时间约 6.60 天，上个窗口 6.84 天，所以下面的比较都按实际时长）· **star 数：** 更新时点抓取

<p align="center">
  <img src="../assets/heat-gain-zh.svg" alt="本周 Top 10 新增 star，按层着色（横向条形图）" width="100%" />
</p>

项目名链接指向上游 GitHub 仓库。本仓库已写入的 profile，在"在本仓库中的状态"列单独给出链接。

| 排名 | 项目 | 当前 stars | 快照增量 | 在本仓库中的状态 | 应该怎么读 |
| --- | --- | --- | --- | --- | --- |
| #1&#8288;（=） | [Orca](https://github.com/stablyai/orca) | 223.3k | +16,535 | 已收录 · [profile](agents/orca.md) | **连续第七个窗口坐 #1**，按实际时长持平（降 8%），约 17,530/周，按周率领先 #2 约 9,150/周。只有 mattpocock/skills 的九连（06-24 → 08-27）更长。**越过 22 万**（223,295）。六个桌面版本（`v1.4.321`–`v1.4.327`，没有 `v1.4.325`），另有移动端预发布版 |
| #2&#8288;（=） | [T3 Code](https://github.com/pingdotgg/t3code) | 117.2k | +7,902 | 已收录 · [profile](agents/t3-code.md) | 按实际时长涨 **22%**（约 8,377/周），上期刚放缓过；领先 #3 约 2,990/周。**越过 11 万和 11.5 万**（117,234）。一个正式版（`v0.1.18`），把 Claude 默认换成 Opus 5.6，并内置 GitHub Copilot（默认关闭） |
| #3&#8288;（=） | [mattpocock/skills](https://github.com/mattpocock/skills) | 360.9k | +5,080 | 候补（Skills 浪潮） | 按实际时长降 **20%**（约 5,386/周），上期的涨幅还了回去。对 [Superpowers](agents/superpowers.md) 的领先仍在扩大，到 **15,308**（360,928 对 345,620）。**越过 36 万**。八个提交，没有发版 |
| #4&#8288;（↑） | [ECC](https://github.com/affaan-m/ECC) | 331.8k | +4,602 | 已收录 · [profile](agents/ecc.md) | 放缓两个窗口之后，按实际时长涨 **41%**（约 4,879/周）。48 个提交，`v2.2.3`（10 月 1 日）之后仍没有发版，所以找不到能对应这次加速的版本。**越过 33 万**（331,776） |
| #5&#8288;（↑） | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 302.4k | +3,339 | 已收录 · [profile](agents/deepseek-harness.md) | **越过 30 万**（302,421），按实际时长涨 **11%**（约 3,540/周），连续在榜 17 个窗口。六个预发布版（`v0.4.0-alpha.1` 到 `v0.4.1-alpha.1`），没有正式版 |
| #6&#8288;（↓） | [Superpowers](https://github.com/obra/superpowers) | 345.6k | +2,982 | 已收录 · [profile](agents/superpowers.md) | 按实际时长降 **14%**（约 3,161/周），被 ECC 和 DeepSeek Harness 超过。连续第二个窗口没有提交也没有发版。**越过 34.5 万**（345,620） |
| #7&#8288;（↑） | [anthropics/skills](https://github.com/anthropics/skills) | 213.5k | +2,414 | 候补（Skills 浪潮） | 按实际时长持平（涨 1%，约 2,559/周）。窗口内没有提交 |
| #8&#8288;（↓） | [Graphify](https://github.com/Graphify-Labs/graphify) | 166.6k | +2,335 | 已收录 · [profile](agents/graphify.md) | 按实际时长持平（降 6%，约 2,475/周）。六个版本（`v0.9.133`–`v0.9.138`）。**越过 16.5 万**（166,551） |
| #9&#8288;（↑） | [OpenCode](https://github.com/anomalyco/opencode) | 237.7k | +2,173 | 已收录 · [profile](agents/opencode.md) | 回榜第二个窗口，按实际时长涨 **14%**（约 2,304/周）。一个正式版（`v2.7.0`，12 月 29 日），把 `webfetch` 工具换成 Code Mode 里的 `fetch()` |
| #10&#8288;（新） | [Open Code Review](https://github.com/alibaba/open-code-review) | 62.3k | +2,138 | 已收录 · [profile](agents/open-code-review.md) | 11-25 之后**第一次回榜**，速度是上期的 **3.2 倍**（约 2,267/周）。五个版本（`v1.15.1`–`v1.15.5`），但解释不了这么大的跳涨，第二个窗口确认之前先按尖峰读。**越过 6.2 万**（62,346） |

- 热度适合发现项目，不能单独拿来做选型。
- **窗口长度。** 两次抓取相隔约 **6.60 天**（UTC 12 月 23 日 11:57 → 12 月 30 日 02:25），上个窗口 **6.84 天**，这个窗口正好是圣诞周。下面的比较全部按实际时长；表里放日历 7 天的原始增量，个位数的变化按持平看。
- **榜面速度没变。** 前十约 52,478/周，上期前十约 52,385（持平）；去掉 Orca，其余九席约 34,948/周，上期约 33,392（涨 5%）。#10 门槛涨 12%，到约 2,267/周。两期都可测的 79 个仓库里，**37 个加速、42 个放缓**（不算 OpenClaw）。
- **[Orca](agents/orca.md) 连续第七个窗口坐 #1**，持平（降 8%），约 17,530/周。只有 mattpocock/skills 的九连（06-24 → 08-27）更长。[T3 Code](agents/t3-code.md) 加速 22%，榜首的领先从约 12,117/周缩小到约 9,150/周。
- **[DeepSeek Harness](agents/deepseek-harness.md) 越过 30 万星**（302,421），涨 11%，升到 #5。
- **[Open Code Review](agents/open-code-review.md) 回到 #10**，速度是上期的 3.2 倍，11-25 之后第一次上榜。它顶掉的是 [Hermes Agent](agents/hermes-agent.md)：后者持平（降 7%），以 187 颗星之差排第 11，同一个窗口发布了 1.1。
- **skills 集合还是各走各的。** [ECC](agents/ecc.md) 涨 41%；mattpocock/skills（降 20%）和 [Superpowers](agents/superpowers.md)（降 14%）放缓；anthropics/skills 持平（涨 1%）。
- **席位：skills 四席、infra 三席、agent 三席**，和上期一样。skills 是 #3、#4、#6、#7，**连续第十个窗口**全是通用集合；infra 是 #1、#2、#8；agent 是 #5、#9、#10。
- **长连续在榜。** Superpowers 和 mattpocock/skills 各延长到连续 32 个窗口，DeepSeek Harness 17 个，anthropics/skills 10 个，Orca、ECC、Graphify 各 8 个（都从 11-11 起），T3 Code 4 个，OpenCode 2 个。Hermes Agent 的连续在榜停在 3 个。
- **模型层：三个发布，一起入侵事件。**（1）在能读到的页面上，本地图没看到新的旗舰语言模型；xAI 的新闻页和 Meta 的 AI 博客没能核对。另外有三个发布：OpenAI 给 ChatGPT 和 [Codex](agents/codex.md) 加了声音生成（12 月 23 日），智谱放出已有模型 GLM-5.4 的权重（12 月 23 日），腾讯放出 Hy4.1 flash 的权重（12 月 24 日）。（2）**Google 12 月 29 日披露**，攻击者利用一个涉及员工凭据的漏洞，在 12 月 24 日和 25 日从一个云端测试环境复制了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的"code from versions of"（部分版本的代码）。Google 说没有迹象表明模型被篡改或客户数据被访问，也没有要求用户做什么（[声明](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)）。（3）[T3 Code](agents/t3-code.md) `v0.1.18` 把 Claude 默认换成了 Opus 5.6。（4）上期漏记：**Kimi K3.2 Flash**（12 月 22 日）已在 [Kimi Code](agents/kimi-code.md) 和 [Kimi Work](agents/kimi-work.md) 里可用，权重承诺"in the coming weeks"（未来几周）公开。详见 [market-events](market-events.md)。
- **个人 agent：补记 12 月早些时候的三处变化。** [Claude Duet](agents/claude-duet.md) 结束预览，[ChatGPT dots](agents/chatgpt-dots.md) 向 Plus 和欧洲开放，[Skydive](agents/openai-skydive.md) 上了 Windows。[对比页](comparisons/personal-agents.md)本周重读并更正。
- **安全：五条公告，都是 [Hermes Agent](agents/hermes-agent.md) 的。** 三条 High：用 `--allow-partial` 恢复恶意构造的会话数据库会执行命令（[GHSA-2x44-5wj9-476c](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-2x44-5wj9-476c)，1.1.0 修复）；点一个 dashboard 链接就会执行命令（[GHSA-hg2m-hp4w-q3cf](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-hg2m-hp4w-q3cf)，0.23.4 修复）；Kanban worker 会运行所处理仓库里的 Python 代码（[GHSA-48fj-w457-wgp8](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-48fj-w457-wgp8)，1.0.0 修复）。另外两条是 Medium。1.1.0 及以后的版本包含全部五项修复。
- **四个仓库加入跟踪：**[Alma](agents/alma.md)（8.2k）、[OpenAI Agents SDK](agents/openai-agents-sdk.md)（31.7k）、[Google ADK](agents/google-adk.md)（22.9k）和 [Mastra](agents/mastra.md)（30.4k）。后三个的 profile 12 月 28 日已上线；增量都从下个窗口开始。
- **新增一个 profile：[Alma](agents/alma.md)**（MIT），把编码 agent 显示成聊天的应用，也自带一个 agent，仓库 12 月 24 日才公开。本次扫描新加两个候补：[lobehub/lobehub](https://github.com/lobehub/lobehub)（87.0k），能加入团队聊天的 agent；[vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)（57.1k，Apache-2.0），给 agent 用的浏览器 CLI。[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)（47.1k，MIT）12 月 15 日才建仓库，继续等更长的记录。仍未覆盖：[manaflow-ai/cmux](https://github.com/manaflow-ai/cmux)（29.3k）、[slopus/happy](https://github.com/slopus/happy)（25.2k）、[openbot-hub/openbot](https://github.com/openbot-hub/openbot)（20.4k）、[google/ax](https://github.com/google/ax)（15.4k）、[milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot)（33.6k）、[multica-ai/multica](https://github.com/multica-ai/multica)（62.3k）、[code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)（71.7k）、[nexu-io/open-design](https://github.com/nexu-io/open-design)（114.0k）、[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)（225.6k）、[langchain-ai/deepagents](https://github.com/langchain-ai/deepagents)（32.3k）、[janestreet/agent_skills](https://github.com/janestreet/agent_skills)（22.2k）、[HKUDS/DeepCode](https://github.com/HKUDS/DeepCode)（17.0k）、[OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)（16.3k）、[microsoft/FreeHand](https://github.com/microsoft/FreeHand)（15.2k）、[wangzan101/Mika](https://github.com/wangzan101/Mika)（12.3k）、[mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)（10.4k）、[mattpocock/sandcastle](https://github.com/mattpocock/sandcastle)（9.7k）、[Tencent/LoopForge](https://github.com/Tencent/LoopForge)（7.3k）、[simplexai-labs/linger](https://github.com/simplexai-labs/linger)（7.5k）。
- 里程碑，按原始数字而不是四舍五入后的列核对（10 万以上按 5 千一档，以下按 1 千一档）：[mattpocock/skills](https://github.com/mattpocock/skills) **36 万**、[Superpowers](agents/superpowers.md) **34.5 万**、[ECC](agents/ecc.md) **33 万**、[DeepSeek Harness](agents/deepseek-harness.md) **30 万**、[Orca](agents/orca.md) **21 万、21.5 万、22 万**、[Graphify](agents/graphify.md) **16.5 万**、[CC Switch](agents/cc-switch.md) **16.5 万**、[Codex CLI](agents/codex.md) **14 万**、[Pi](agents/pi.md) **13 万**、[Paperclip](agents/paperclip.md) **12.5 万**、[T3 Code](agents/t3-code.md) **11 万、11.5 万**；[Understand Anything](agents/understand-anything.md) **9.8 万**、[DeerFlow](agents/deer-flow.md) **8.7 万**、[CodeGraph](agents/codegraph.md) **8.1 万**、[CLI-Anything](agents/cli-anything.md) **7.6 万**、[LiteLLM](agents/litellm.md) **6.6 万**、[Open Code Review](agents/open-code-review.md) **6.1 万、6.2 万**、[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) **6.2 万**、[academic-research-skills](https://github.com/Imbad0202/academic-research-skills) **6.2 万**、[nanobot](agents/nanobot.md) **5.1 万**、[oh-my-pi](agents/oh-my-pi.md) **4.2 万**、[Langfuse](agents/langfuse.md) **3.9 万**、[Paseo](agents/paseo.md) **2.9 万**、[jcode](agents/jcode.md) **2.4 万**、[mini-swe-agent](agents/mini-swe-agent.md) **1.1 万**、[Nod](agents/nod.md) **8k**。差一点的：[LangGraph](agents/langgraph.md) **差 15** 到 4.7 万，[Omnigent](agents/omnigent.md) 差 15 到 1.2 万，[cc-haha](agents/cc-haha.md) 差 46 到 1.6 万，[ZeroClaw](agents/zeroclaw.md) 差 58 到 3.4 万。
- [OpenClaw](agents/openclaw.md) 仍是绝对 star 第一，397.1k（+401，按实际时长涨 18%）；已写 profile，但不进增量榜，因为这么大的项目逐周增量噪声太大。

<details>
<summary>更多窗口笔记：skills 浪潮占比、OpenClaw，以及前 10 之外仍在增长的项目</summary>

- `.claude/skills` 浪潮**占前十中的四席**：#3、#4、#6、#7，连续第十个窗口全是通用集合。政策不变：curated 集合作为 Skills Wave 条目跟踪，在 [Agent Skills](comparisons/agent-skills.md) 页比较；框架端通过 [Superpowers](agents/superpowers.md) 和 [ECC](agents/ecc.md) 写 profile。
- 刚好卡在榜外（按实际时长）：[Hermes Agent](agents/hermes-agent.md) 277.6k（+1,951）第 11，持平（降 7%）；[Pi](agents/pi.md) 130.5k（+1,754）第 12，涨 30%；[CC Switch](agents/cc-switch.md) 165.1k（+1,604）第 13，持平（涨 3%）；[Paperclip](agents/paperclip.md) 125.3k（+1,454）第 14，持平（降 1%）；[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 127.4k（+1,058）第 15，持平（降 5%）；[CLI-Anything](agents/cli-anything.md) 76.4k（+963）第 16，降 28%，9 月 22 日以来仍没有提交；[n8n](agents/n8n.md) 216.0k（+950）第 17，涨 41%；[gstack](agents/gstack.md) 146.4k（+929）第 18，降 19%；[Codex CLI](agents/codex.md) 140.6k（+846）第 19，降 11%；[Understand Anything](agents/understand-anything.md) 98.3k（+826）第 20，持平（涨 7%）。OpenClaw 不进榜，所以这些榜外名次也按同样口径数。
- **上期榜外的跳涨确认是尖峰。**[jcode](agents/jcode.md) 降 65%（+412）。这期又有两个查不到原因的跳涨：[DeerFlow](agents/deer-flow.md) 速度是上期的 3.9 倍（+761），[LiteLLM](agents/litellm.md) 涨 86%（+789），第二个窗口确认之前都按尖峰读。两个科研集合换了位置：scientific-agent-skills 领先 25（62,162 对 62,137）。[TrueForge](agents/trueforge.md) 上期增 400，这期少了 2，是唯一 star 变少的被跟踪仓库。
- 本窗口仍在涨但没进前 10（按增量，日历 7 天的原始口径）：[Hermes Agent](agents/hermes-agent.md) 277.6k（+1,951）、[Pi](agents/pi.md) 130.5k（+1,754）、[CC Switch](agents/cc-switch.md) 165.1k（+1,604）、[Paperclip](agents/paperclip.md) 125.3k（+1,454）、[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 127.4k（+1,058）、[CLI-Anything](agents/cli-anything.md) 76.4k（+963）、[n8n](agents/n8n.md) 216.0k（+950）、[gstack](agents/gstack.md) 146.4k（+929）、[Codex CLI](agents/codex.md) 140.6k（+846）、[Understand Anything](agents/understand-anything.md) 98.3k（+826）、[LiteLLM](agents/litellm.md) 66.4k（+789）、[DeerFlow](agents/deer-flow.md) 87.5k（+761）、[TradingAgents](https://github.com/TauricResearch/TradingAgents) 127.9k（+740）、[Claude Code](agents/claude-code.md) 160.9k（+731）、[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 62.2k（+686）、[claude-mem](agents/claude-mem.md) 124.6k（+652）、[Ruflo](agents/ruflo.md) 85.6k（+621）、[herdr](agents/herdr.md) 56.9k（+613）、[Paseo](agents/paseo.md) 29.3k（+574）、[academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 62.1k（+567）、[CodeGraph](agents/codegraph.md) 81.4k（+506）、[OpenHands](agents/openhands.md) 96.7k（+503）、[Browser Use](agents/browser-use.md) 124.7k（+486）、[jcode](agents/jcode.md) 24.3k（+412）、[Rakazo](agents/rakazo.md) 12.8k（+385）、[oh-my-pi](agents/oh-my-pi.md) 42.2k（+369）、[LangGraph](agents/langgraph.md) 47.0k（+294）、[Goose](agents/goose.md) 58.4k（+270）、[Nod](agents/nod.md) 8.2k（+239）、[CrewAI](agents/crewai.md) 62.4k（+230）、[Langfuse](agents/langfuse.md) 39.2k（+228）、[LangChain](agents/langchain.md) 151.3k（+208）、[Gemini CLI](agents/gemini-cli.md) 110.4k（+193）、[mini-swe-agent](agents/mini-swe-agent.md) 11.0k（+189）、[anthropics/financial-services](https://github.com/anthropics/financial-services) 42.4k（+175）、[Qwen Code](agents/qwen-code.md) 31.7k（+143）、[QwenPaw](agents/qwenpaw.md) 38.8k（+141）、[nanobot](agents/nanobot.md) 51.1k（+139）、[AutoGPT](agents/autogpt.md) 188.8k（+137）、[Cline](agents/cline.md) 72.4k（+125）、[agentmemory](https://github.com/rohitg00/agentmemory) 31.2k（+122）、[CowAgent](agents/cowagent.md) 48.6k（+117）、[Paradev](agents/paradev.md) 17.8k（+110）、[Grok Build](agents/grok-build.md) 28.5k（+93）、[OpenHuman](agents/openhuman.md) 43.4k（+91）、[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.5k（+84）、[Omnigent](agents/omnigent.md) 12.0k（+77）、[Aider](agents/aider.md) 50.6k（+76）、[Claude Code Router](agents/claude-code-router.md) 38.8k（+69）、[Letta (MemGPT)](agents/memgpt.md) 25.9k（+62）、[ZCode](agents/zcode.md) 9.3k（+62）、[12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.8k（+51）、[ZeroClaw](agents/zeroclaw.md) 33.9k（+47）、[LlamaIndex](agents/llamaindex.md) 53.4k（+42）、[Kimi Code](agents/kimi-code.md) 8.5k（+41）、[OpenHarness](agents/openharness.md) 16.4k（+41）、[QM](agents/qm.md) 16.7k（+41）、[Open Interpreter](agents/open-interpreter.md) 69.2k（+38）、[cc-haha](agents/cc-haha.md) 16.0k（+37）、[eve](agents/eve.md) 6.3k（+35）、[Continue](agents/continue.md) 36.8k（+30）、[SWE-agent](agents/swe-agent.md) 21.1k（+29）、[Trail Code (Graft)](agents/graft.md) 11.9k（+28）、[NanoClaw](agents/nanoclaw.md) 31.4k（+26）、[Flowise](agents/flowise.md) 55.6k（+7）、[CodeWhale](agents/codewhale.md) 41.3k（+5）、[CoStrict](agents/costrict.md) 4.5k（+4）、[MiMoCode](agents/mimocode.md) 13.8k（+3）

</details>

### 排名趋势

每周 Top 10 最近 12 个窗口的名次变化：一条折线一个项目，折线中断表示该周掉出榜单：

<p align="center">
  <img src="../assets/heat-trend-zh.svg" alt="每周热度排行趋势图（bump chart）" width="100%" />
</p>

再把自开始追踪以来的全部窗口按"每层占几席"来读——就是每周叙事里那条 skills 浪潮故事的量化版：

<p align="center">
  <img src="../assets/heat-composition-zh.svg" alt="每周 Top 10 按层构成（堆叠柱状图）" width="100%" />
</p>

按类别的完整存量排行——Agent 榜、Agent 基础设施榜、Skill 榜及各自的垂类榜，按 star 总量排序——见 [rankings/](rankings/README.md)。

## 榜单之外

每一组里有多少项目把某项能力当核心强项，直接从能力矩阵统计。最稀缺的是**记忆**：97 个打分项目里只有 13 个；其次是**人工审批**，14 个。[20 个 agent 的记忆到底怎么工作](capabilities/memory-records.md)，依据是它们的代码。

<p align="center">
  <img src="../assets/capability-heatmap-zh.svg" alt="各类 agent 在九个能力维度上的核心强项（热力图）" width="100%" />
</p>

热度告诉你该看什么。这六页告诉你该选什么：

- **[能力矩阵](capabilities/matrix.md)** —— 每个项目在九个统一[能力维度](capabilities/README.md)上并排打分（●/◐/○/—），按路线分组。回答"就这项能力而言，谁把它当核心强项"。
- **[基准与计费](comparisons/benchmarks-and-billing.md)** —— 前沿模型能力，加上每个编码 agent 怎么计费。模型层分档按量之后，"这个任务用哪一档"就是选型决策本身。本图不列价格，也不比较价格。
- **[记忆方案对比](comparisons/memory-approaches.md)** —— "有记忆"这句话背后的七种不同含义，从自编辑存储到被动语义召回，以及你要持久化什么就该选哪种。
- **[消费级个人 agent](comparisons/personal-agents.md)** —— 你把日常交出去的那类 agent——ChatGPT dots、Skydive、Gemini Task、Claude、Muse、Grok Bot、Cue、豆包、千问、AutoGLM、元宝、Today——按事实和控制力比较，而不是按热度，因为闭源产品没有可供排名的公开数字。
- **[Agent Skills](comparisons/agent-skills.md)** —— skill 是什么、哪些 agent 能加载它，以及最大的五个集合和框架（mattpocock/skills、Superpowers、ECC、anthropics/skills、addyosmani/agent-skills）在类型、体量、维护者和许可证上的对比，外加装别人的 skill 前要查什么。集合在这里比较，不单独写 profile。
- **[观测与评估](comparisons/observability-and-evals.md)** —— 上面这一切之下的那一层：agent 一旦无人值守地跑起来，故障就不再长得像崩溃，而是长得像静默的质量漂移。对比 [Langfuse](agents/langfuse.md)、Opik、Phoenix、Helicone、LangSmith 等——并理清这个领域里"开源"的四种不同含义。

## 市场脉搏

当下影响选型的三条结构性主线——完整的日期与来源档案见[市场事件](market-events.md)：

- **`.claude/skills` 浪潮占四席，mattpocock/skills 仍领先 Superpowers**（2026-05 起）：curated skill 合集与 skills 框架七个多月来一直占据每周热度前 10 的 2 到 6 席，席位数一直在轮换而不是不动：6/10，然后 2/10、3/10、4/10、5/10、3/10，连续四个窗口 4/10，连续两个窗口 5/10（2026-11-11 与 11-18，第一次五席全是通用集合），2026-11-25 是 4/10，2026-12-03 是 5/10，2026-12-09、12-16、12-23 与本期（2026-12-30）都是 **4/10**：[mattpocock/skills](https://github.com/mattpocock/skills)、[ECC](agents/ecc.md)、[Superpowers](agents/superpowers.md) 和 [anthropics/skills](https://github.com/anthropics/skills)，全是通用集合。mattpocock（360,928）领先 Superpowers（345,620）15,308，所以本图跟踪的最大集合是一个个人目录，正是本图自 6 月以来提示的单人风险；本窗口领先继续扩大（5,080 对 2,982）。ECC（331,776）排第三。本图通过 Superpowers 和 ECC 写框架端的 profile，集合放在 [Agent Skills](comparisons/agent-skills.md) 页比较。
- **两家的模型阶梯每一级都有人了，Google 也有了新的顶端**：[Claude Fable 5.2](agents/claude-fable-5.md)（11 月 9 日）、OpenAI 的 **GPT-6.3 Astra**（12 月 11 日，9 月 3 日开始的 [GPT-6 Astra](agents/gpt-6-astra.md) 系列的最新一版）和 Google 的 **Gemini 4 Carbon**（10 月 28 日发布，11 月 10 日进入 Gemini API）在顶端；往下是 **Opus 5.6** 和中间档 **Sonnet 5.6**（都是 12 月 21 日，接替 5.5 那一对，现在是 Claude Code 多数方案的默认 Opus 和 Sonnet）、OpenAI 的 **GPT-6.2 Sol**（11 月 17 日，11 月 20 日起是 Codex 的默认，直到 12 月 11 日发布的 **GPT-6.3 Astra** 当天把它替掉），再往下是最低档 **GPT-6 Luna**（9 月 22 日）与 **Claude Haiku 5.5**（10 月 7 日）。**10 月 26 日** OpenAI 又加了 **GPT-6.1 Terra**，可在 Codex 里选用，但没有设为默认。Google 的 **Gemini 4 Argon** 于 **10 月 13 日**开放付费 API，**12 月 1 日**被弃用（12 月 15 日起已有项目路由到 Carbon，新项目不能再调用），**Gemini 4 Neon**（11 月 18 日）位于 Carbon 与 **Gemini Helium**（12 月 18 日，接替 11 月的 Gemini 4 Hydrogen）之间；Meta 于 10 月 12 日发布 **Muse Wonder**。开放权重一侧，**Kimi K3.1 Pro** 的权重最晚 11 月 5 日已公开，DeepSeek 又更新了 **V4.1-Flash**（`-1214`，12 月 12 日），Mistral 发布了 **Mistral 5 Flash Preview**（12 月 16 日）。见[基准与计费](comparisons/benchmarks-and-billing.md)。
- **产品边界在向上坍缩**：OpenAI 把 Codex 并入 ChatGPT 应用（7 月 9 日），又在 DevDay（9 月 29 日）用可在任何设备上使用的可复用云端环境，把它进一步搬离笔记本——OpenAI 侧的"选哪个 coding agent"继续在变成"你怎么用 ChatGPT"。打包默认模型一个月里换了两次：`rust-v0.153.4`（9 月 4 日）起是 [GPT-6 Astra](agents/gpt-6-astra.md)，`rust-v0.159.1`（9 月 29 日）起是 **GPT-6.1 Sol**，`rust-v0.161.0`（10 月 7 日）把它带到主发布线。`0.162.0`（10 月 8 日）起 TUI 还会跟随服务端的模型默认，所以实际生效的默认不发版也能变；**10 月 14 日** OpenAI 又让 GPT-5.5 从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）。"没有被跟踪的编码 agent 在发版里换默认"的连续纪录在 11 月 9 日停在五个窗口，但不是 Codex 换的：[Claude Code](agents/claude-code.md) 把 Fable 默认换成 5.2，[Pi](agents/pi.md) 把 `anthropic` provider 的默认换成 Opus 5.5；Codex 的主默认自 9 月 29 日起一直是 GPT-6.1 Sol，直到 **`rust-v0.171.0`（11 月 20 日）换成 GPT-6.2 Sol**；同一天 [Pi](agents/pi.md) `v1.6.0` 也把它的 OpenAI 系 provider 换了过去；**`rust-v0.177.3`（12 月 11 日）又换成 GPT-6.3 Astra**，就在这个模型上 API 的当天。**12 月 21 日** Claude Code（`v2.1.354`）也这样做，发布当天就把 Opus 和 Sonnet 的默认换成 5.6。东家也会变：12 月 16 日 Replit 收购了 [Cline](agents/cline.md)。如果你按默认值跑 Codex，仍然请钉死模型 id——同时要知道钉死的模型也可能被下线；这两样产品都不会替你固定住。审批默认两周里变了三次：`rust-v0.175.0`（12 月 9 日）把符合条件的工作区写权限会话的审批提示交给自动审查，`rust-v0.176.0`（12 月 10 日）改回由你审批，**`rust-v0.180.0`**（12 月 23 日）又默认自动审查；想自己定，就设置 `approvals_reviewer`。详见 [Codex](agents/codex.md)。

## 先把地图摊开

<p align="center">
  <img src="../assets/route-map-zh.svg" alt="AI Agent 选型地图——16 条路线按五类决策分组" width="100%" />
</p>

| 路线 | 代表项目 | 常见使用者 |
| --- | --- | --- |
| 直接执行型 | [Claude Code](agents/claude-code.md), [Aider](agents/aider.md), [Codex](agents/codex.md), [Kimi Code](agents/kimi-code.md), [MiMoCode](agents/mimocode.md), [CodeWhale](agents/codewhale.md), [ZCode](agents/zcode.md), [CodeBuddy](agents/codebuddy.md), [OpenCode](agents/opencode.md), [Gemini CLI](agents/gemini-cli.md), [Qwen Code](agents/qwen-code.md), [Grok Build 终端版](agents/grok-build.md), [Devin](agents/devin.md), [Jules](agents/jules.md), [oh-my-pi](agents/oh-my-pi.md), [cc-haha](agents/cc-haha.md) | 想把明确 coding 任务交给 agent 的人（见[终端编码 CLI 对比](comparisons/coding-cli-agents.md)） |
| Agent harness 框架 | [DeepSeek Harness](agents/deepseek-harness.md), [Pi](agents/pi.md), [jcode](agents/jcode.md), [OpenHands](agents/openhands.md), [SWE-agent](agents/swe-agent.md), [mini-swe-agent](agents/mini-swe-agent.md), [OpenHarness](agents/openharness.md), [QM](agents/qm.md), [Omnigent](agents/omnigent.md), [TrueForge](agents/trueforge.md) | 想自己掌控 agent loop、工具表面和权限，而不是直接接受厂商成品的人——Omnigent 能在一层之下同时跑*多个* harness，QM 则让整个公司共用一个 agent（见 [harness 框架对比](comparisons/agent-harness-frameworks.md)） |
| 前沿 agentic 模型 | [Claude Fable 5.2](agents/claude-fable-5.md), [Claude Opus 5](agents/claude-opus-5.md), [GPT-6 Astra](agents/gpt-6-astra.md), [GPT-5.5](agents/gpt-5.5.md) | 在选要接入自己 agent 系统的模型，或在评估 Anthropic / OpenAI 系 agent 能力上限的人——天花板（Fable 5.2、Astra）和你实际会跑的下一档是两个独立决策（Opus 5 曾是 Claude Code 的默认 Opus，9 月 22 日由 Opus 5.5 接替；12 月 21 日起多数方案的默认是 Opus 5.6 和 Sonnet 5.6） |
| 开放权重 agentic 模型 | [Kimi K3](agents/kimi-k3.md), [GLM-5.3](agents/glm-5.md), [DeepSeek V4](agents/deepseek-v4.md), [Qwen3-Coder](agents/qwen3-coder.md) | 想在自己托管、自己承担许可的权重上拿到前沿级能力的人——这和在几个闭源天花板之间做选择是两个不同的决策 |
| Agentic skills 框架 | [Superpowers](agents/superpowers.md), [ECC](agents/ecc.md), [gstack](agents/gstack.md) | 想要一套方法论 + 可组合 skills 层、能接到 Claude Code、Codex、Cursor 等 agent 之上的人 |
| 工作流 / orchestration layer | [oh-my-claudecode](agents/oh-my-claudecode.md), [oh-my-codex](agents/oh-my-codex.md), [Ruflo](agents/ruflo.md), [Orca](agents/orca.md), [Paperclip](agents/paperclip.md), [T3 Code](agents/t3-code.md), [Paseo](agents/paseo.md), [herdr](agents/herdr.md), [Paradev](agents/paradev.md), [Alma](agents/alma.md) | 已经认可 Claude Code 或 Codex，只想在上面补强 orchestration 的人（Ruflo 把这条进一步推到跨机器联邦和 100+ 专用 agent）；Orca 和 Paperclip 同时调度多个不同的 agent |
| 编辑器中心工作流 | [Grok Build 桌面版（原 Cursor）](agents/cursor.md), [Devin Desktop](agents/windsurf.md), [Google Antigravity](agents/antigravity.md), [TRAE](agents/trae.md), [Continue](agents/continue.md)（已停止维护） | 想让编辑器本身保持在工作流核心的人 |
| review-first 自动化 | [Cline](agents/cline.md), [GitHub Copilot](agents/github-copilot.md), [Automagik Genie](agents/froge-code.md), [CoStrict](agents/costrict.md), [Open Code Review](agents/open-code-review.md) | 想把 review 和人工控制留在核心的人（CoStrict 加了企业严格流程 + 私有化部署；Open Code Review 只做评审，为 CI 里的准确率调优） |
| 管理式后台路径 | [Claude Managed Agents](agents/claude-managed-agents.md) | 需要 Anthropic 的定时、云端或后台工作流的人 |
| 消费级个人 agent | [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md), [Claude（Cowork）](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse（Meta）](agents/meta-muse.md), [Instinct](agents/instinct.md), [Grok Bot](agents/grok-bot.md), [Cue（Manus）](agents/manus-cue.md), [豆包](agents/doubao.md), [千问 App](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [元宝](agents/yuanbao.md), [Today](agents/today-ai.md) | 想把跑腿、收件箱、预订或手机交给一个以产品形式出售、而不是自己运行的 agent 的人（见[个人 agent 对比](comparisons/personal-agents.md)） |
| 通用自主 agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | 想要通用自主任务执行的人（ml-intern 是 ML 工程取向的特化版本；WorkBuddy 和 Kimi Work 把同一套循环对准桌面知识工作，而不是代码仓库） |
| 自建系统 | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md), [OpenAI Agents SDK](agents/openai-agents-sdk.md), [Google ADK](agents/google-adk.md), [Mastra](agents/mastra.md) | 想自己搭 agent 平台的团队 |
| 运行时 & 工具 | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [RocketRide](agents/rocketride.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | 需要工作流自动化、代码执行、LLM 网关、agent 上下文基础设施、agent 驱动 CLI 或可视化构建器的团队 |
| 观测与评估 | [Langfuse](agents/langfuse.md) | agent 已经跑在生产上，需要知道它做了什么、花了多少、质量有没有漂移的人（见[观测与评估](comparisons/observability-and-evals.md)） |
| 浏览器 agent | [Browser Use](agents/browser-use.md) | 任务活在一个没有 API 的网站上的人——这和"agent 怎么改文件"是两个问题，因为它决定的是允许一个 agent 以你的身份在开放互联网上做什么 |
| 自托管 / 本地 runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | 需要端侧隐私、长期运行、本地控制、渠道、设备或个人数据生活集成能力的人 |

## 当前已覆盖的主流项目

已收录 123 个项目，按形态分组。展开任意一组，或到 [agents/](agents/README.md) 浏览完整的路线表与覆盖表。

<details>
<summary><strong>编码 agent、编辑器与编排</strong>（43 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [Aider](agents/aider.md) | 直接执行 | 终端优先、贴近 git 的 AI 结对编程；2026 年 5 月起没有新提交 |
| [Claude Code](agents/claude-code.md) | 直接执行 | 本地和 IDE 优先的 coding agent |
| [Claude Managed Agents](agents/claude-managed-agents.md) | 管理式后台路径 | Anthropic 管理式 / 云端执行工作流映射 |
| [Codex](agents/codex.md) | 直接执行 | ChatGPT 应用内的 coding agent，支持异步云端委派 |
| [oh-my-claudecode](agents/oh-my-claudecode.md) | 工作流层 | Claude Code 之上的 teams-first orchestration layer |
| [oh-my-codex](agents/oh-my-codex.md) | 工作流层 | 为 Codex CLI 增强工作流、teams 和持久状态 |
| [Orca](agents/orca.md) | 工作流 / orchestration layer | 开源桌面应用：把任意 CLI coding agent 放进各自的 git worktree 并排跑，带评审、浏览器、远程服务器和手机端，还有能从聊天、Slack 或 GitHub 接活的 bot |
| [T3 Code](agents/t3-code.md) | 工作流 / orchestration layer | 开源控制面：一个 server 驱动 Claude Code、Codex 等十个 agent（外加任何 ACP agent），桌面、网页、手机三端共用 thread；新 thread 默认 Full access |
| [Paseo](agents/paseo.md) | 工作流 / orchestration layer | "agentic development environment"：一个 daemon 把你已有的编程 agent 放进各自的 worktree 并行跑，桌面、手机、网页、CLI 四端接入，agent 之间可跨 provider 互相委派 |
| [herdr](agents/herdr.md) | 工作流 / orchestration layer | 一个 Rust 单文件的类 tmux 终端工作区，追踪每个 pane 里的 agent 是在工作、被卡住还是空闲，并提供 CLI 和 socket API 来启动、发 prompt、等待 agent |
| [Paradev](agents/paradev.md) | 工作流 / orchestration layer | 开源桌面工作区（原名 Superset），在并行 worktree 里跑 Claude Code、Codex 等 22 个 CLI agent，带 diff 审查和 PR 合并；内置的 Claude Code 与 Codex 预设会跳过权限确认，自动化和云端工作区要付费套餐 |
| [Alma](agents/alma.md) | 工作流 / orchestration layer | 开源的电脑和手机应用，把 Claude Code、Codex、Pi 等 agent 显示成聊天，告诉你哪个在等你；也自带 agent。自带的 agent 在桌面端执行有风险的命令前会问，在服务器版默认直接执行 |
| [Grok Build 桌面版（原 Cursor）](agents/cursor.md) | 编辑器中心平台 | 覆盖本地编码、云端 agent 和集成的 AI 编辑器 |
| [GitHub Copilot](agents/github-copilot.md) | 平台 | VS Code + GitHub 里的多表面 agent 平台 |
| [Cline](agents/cline.md) | 可设置批准的执行 | 编辑器内 coding agent，可设置哪些操作要批准 |
| [Devin Desktop](agents/windsurf.md) | AI 原生 IDE | 原 Windsurf：带本地 agent、能连接云端 Devin 的编辑器 |
| [Google Antigravity](agents/antigravity.md) | 编辑器中心工作流 | 谷歌的 agent 优先平台：agent 桌面应用、`agy` CLI、独立 IDE 和编辑器扩展共用一套为 Gemini 调优的 harness；免费档按周封顶，闭源 |
| [TRAE](agents/trae.md) | 编辑器中心工作流 | 字节跳动的 AI IDE：VS Code 风格的 IDE 加 AI 主导的 SOLO 模式，另有跑并行、云端和定时任务的 Agent 窗口；国际版与国内版分开；不开隐私模式，对话可能被用于训练 |
| [OpenHands](agents/openhands.md) | 自托管控制台 | 一个界面运行和自动化多个 coding agent |
| [Devin](agents/devin.md) | 托管执行 | 端到端软件工程执行 |
| [Jules](agents/jules.md) | 托管云端执行 | 2026 年 12 月 31 日关闭。谷歌的云端 coding agent |
| [Continue](agents/continue.md) | 编辑器中心 | 已停止维护。支持自选模型的开源 IDE 扩展，已被 Cursor 收购 |
| [Automagik Genie](agents/froge-code.md) | review-first 自动化 | 在 Claude Code 或 Codex 里完成规划、编写和独立评审，由人合并 |
| [Pi](agents/pi.md) | Agent harness 框架 | 极简终端 coding agent harness，多 LLM provider 支持 |
| [jcode](agents/jcode.md) | Agent harness 框架 | 用自己的模型账号并行跑很多会话的 Rust coding agent |
| [CodeWhale](agents/codewhale.md) | 直接执行 | provider 中立的 Rust 终端 coding agent，40 多条 provider 路线，默认仍是 DeepSeek（原 DeepSeek-TUI） |
| [Kimi Code](agents/kimi-code.md) | 直接执行 | Moonshot AI 官方、Kimi 原生的终端 coding CLI（kimi-cli 继任者） |
| [MiMoCode](agents/mimocode.md) | 直接执行 | 小米官方的 MiMo 终端 coding agent，可开启存在本地文件里的跨会话记忆 |
| [Grok Build 终端版](agents/grok-build.md) | 直接执行 | SpaceX 的终端编码 agent（`grok`）——Grok 和其他厂商的模型、headless，可交给云端 |
| [CoStrict](agents/costrict.md) | review-first 自动化 | 基于 Roo Code 的企业 coding agent，含严格流程和 AI 代码评审 |
| [SWE-agent](agents/swe-agent.md) | Agent harness 框架 | SWE-bench 团队的研究型 agent，已被 mini-swe-agent 取代 |
| [mini-swe-agent](agents/mini-swe-agent.md) | Agent harness 框架 | 非常小的 Python agent，SWE-agent 团队现在推荐用它 |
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
| [Agent Zero](agents/agent-zero.md) | 自主 agent | 自托管 agent，自带一台 Linux 工作环境：终端、浏览器和桌面应用 |
| [BabyAGI](agents/babyagi.md) | 实验性 | 开创性自主 agent 实验——教学用，非生产 |
| [Open Interpreter](agents/open-interpreter.md) | 终端编码 agent | 从 Codex 分出来的编码 agent，面向低成本模型和开放模型 |
| [Mercury Agent](agents/mercury-agent.md) | 自托管多通道 | 覆盖桌面、终端和聊天应用的个人 agent，带权限模式和 token 预算 |
| [ml-intern](agents/ml-intern.md) | 垂直领域自主 agent | 仓库已归档，已并入 HuggingChat。Hugging Face 的自主 ML 工程师——基于 HF 生态做研究、写代码、发布 ML 成果 |
| [GenericAgent](agents/generic-agent.md) | 自演进自主 agent | 从小种子起步、每完成任务长出 skill tree 的自主 agent |
| [OpenHuman](agents/openhuman.md) | 自托管 / 本地 runtime | 早期 beta 助手，连接 100 多个应用；记忆默认托管 |
| [Julep](agents/julep.md) | 持久化框架 | 带强制审批的 Python agent 流程；候选版本，2026 年 7 月起没有新提交 |
| [QM](agents/qm.md) | Agent harness 框架 | Y Combinator 的多人协作 agent，跑在 Slack 和 web——按人和按房间分作用域、自托管，用 Pi 运行 |
| [WorkBuddy](agents/workbuddy.md) | 通用自主 agent | 腾讯的桌面办公 agent——同一套循环，指向文档、幻灯片与表格 |
| [Kimi Work](agents/kimi-work.md) | 通用自主 agent | 月之暗面的桌面知识工作 agent：挂载文件夹、浏览器自动化、内置 cron |
| [TrueForge](agents/trueforge.md) | Agent harness 框架 | harness 即服务端——一个循环挂在 HTTP API 后面，带聊天 UI、TypeScript SDK 与可嵌入 UI |
| [DeerFlow](agents/deer-flow.md) | 通用自主 agent | 字节跳动的自托管"super agent harness"：主 agent 带 sub-agent、长期记忆、沙箱执行、聊天应用渠道和定时任务 |
| [nanobot](agents/nanobot.md) | 自托管 / 本地 runtime | 自托管个人 agent：一个 gateway 接 WebUI、TUI 和 18 个聊天渠道，带 Dream 记忆与 cron 自动化 |
| [CowAgent](agents/cowagent.md) | 自托管 / 本地 runtime | 自托管个人 agent（前身 chatgpt-on-wechat）：Web 控制台、桌面、手机和包括微信、飞书、钉钉在内的十一个 IM 渠道，带文件记忆、Deep Dream 与 Self-Evolution |
| [QwenPaw](agents/qwenpaw.md) | 自托管 / 本地 runtime | AgentScope 团队的自托管个人助手：Console、TUI 与桌面应用，从钉钉到 Slack 的聊天渠道，基于 ReMe 的三层记忆，一个实例多个 agent |
| [ZeroClaw](agents/zeroclaw.md) | 自托管 / 本地 runtime | 单个 Rust 二进制的自托管 agent runtime：一个 agent 覆盖聊天应用、邮件、语音和 webhook，默认 `supervised` autonomy，中风险操作要等批准 |
| [NanoClaw](agents/nanoclaw.md) | 自托管 / 本地 runtime | 常驻助手：一个小型 Node 宿主把每个 agent 会话放进独立 Docker 容器，默认跑 Claude Agent SDK，从聊天应用接入 |
| [Rakazo](agents/rakazo.md) | 自托管 / 本地 runtime | 自托管的 bot 团队，每个 bot 有自己的 Linux 电脑、记忆和 routine，能拉群、接聊天应用；用你自己模型的开源 Grok Bot 替代品 |
| [Nod](agents/nod.md) | 自托管 / 本地 runtime | n8n 团队出的单主人个人 agent（研究预览），自带沙箱电脑和浏览器；服务端信任检查会在你原话没覆盖的操作前先问你 |

</details>

<details>
<summary><strong>框架与基础设施</strong>（30 个）</summary>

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
| [Semantic Kernel](agents/semantic-kernel.md) | 框架 | 微软上一代 AI SDK，已由 Microsoft Agent Framework 接替；有 Java 版但很少更新 |
| [DSPy](agents/dspy.md) | 框架 | 程序化 prompt 优化——编程而非手调 LM |
| [LiteLLM](agents/litellm.md) | 基础设施 | 100+ LLM provider 的统一 API 网关 |
| [Claude Code Router](agents/claude-code-router.md) | 运行时 & 工具 | 带桌面控制面板的本地模型网关：让 Claude Code、Codex、OpenCode、Pi 等编码 agent 都指向一个本机端点，再把每个请求在你的服务商、key 和降级模型之间路由 |
| [CC Switch](agents/cc-switch.md) | 运行时 & 工具 | 给 Claude Code、Codex、Gemini CLI、OpenCode 等编码 CLI 切换模型供应商的桌面应用，可选本地代理做格式转换和故障转移，并统一管理 MCP、skill 和提示词；它不是 agent |
| [Langfuse](agents/langfuse.md) | 基础设施 | 开源的 agent 观测、评估与 prompt 管理（观察 agent，不运行 agent） |
| [Pydantic AI](agents/pydantic-ai.md) | 框架 | 类型安全 Python agent 框架，结构化输出 |
| [Flowise](agents/flowise.md) | 可视化构建器 | 2026 年 8 月已停止维护。基于 LangChain 的拖拽式 LLM 应用和 agent 构建器 |
| [RocketRide](agents/rocketride.md) | 运行时 & 工具 | 开源的 AI 流水线和 agent 引擎，在 VS Code 里可视化搭建；可自托管，也有付费云。运行中不能暂停等人，引擎停止后也不能接着跑 |
| [Ruflo](agents/ruflo.md) | 工作流 / orchestration layer | 面向 Claude 的多 agent 编排平台，支持跨机器联邦、神经记忆和 100+ 专用 agent |
| [Paperclip](agents/paperclip.md) | 工作流 / orchestration layer | 自托管控制平面，像管公司一样管 agent 团队：关联目标的工单、组织架构、预算、审批和定时 routine |
| [CodeGraph](agents/codegraph.md) | 运行时 & 工具 | 为 Claude Code、Cursor、Codex CLI、opencode、Hermes Agent 提供预索引的代码知识图谱 + MCP server |
| [Trail Code (Graft)](agents/graft.md) | 运行时 & 工具 | 写成互链 markdown 的代码地图，另有给 Claude Code 用的待决事项收件箱、会话共享和经验记录 |
| [claude-mem](agents/claude-mem.md) | 运行时 & 工具 | 外挂式跨会话记忆：hooks 采集 agent 活动、模型压缩、下次会话开始时显示近期工作的索引；可选付费托管 observer |
| [Graphify](agents/graphify.md) | 运行时 & 工具 | 把代码库连同文档、PDF 和媒体变成带来源标签的知识图谱，agent 通过 skill、CLI 或本地 MCP server 查询 |
| [Understand Anything](agents/understand-anything.md) | 运行时 & 工具 | 让你的编码 agent 给代码库建一张知识图谱（摘要、架构分层、导览），人在本地 dashboard 里浏览，agent 通过 skill 或 MCP server 查询 |
| [Browser Use](agents/browser-use.md) | 浏览器 agent | 把一个真浏览器交给 agent——打开页面、点击、输入、填表单 |
| [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | 自建系统 | AutoGen 和 Semantic Kernel 的继任者；生产级多 agent 工作流，支持 Python 和 .NET，Go 为预览版 |
| [OpenAI Agents SDK](agents/openai-agents-sdk.md) | 自建系统 | OpenAI 的轻量 agent 开发库，支持 Python 和 TypeScript，带交接、审批和沙箱；运行记录默认发给 OpenAI |
| [Google ADK](agents/google-adk.md) | 自建系统 | 谷歌的 agent 开发框架，支持五种语言，有图形工作流；对 Gemini 和 Google Cloud 支持最好 |
| [Mastra](agents/mastra.md) | 自建系统 | 把 agent 放进网页产品的 TypeScript 框架：工作流、记忆、聊天渠道和本地测试界面 |
| [CLI-Anything](agents/cli-anything.md) | 运行时 & 工具 | 现成的和自动生成的命令行工具，让 agent 能驱动桌面软件 |

</details>

<details>
<summary><strong>模型与技能</strong>（11 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [Claude Fable 5.2](agents/claude-fable-5.md) | 前沿 agentic 模型 | Anthropic 的 Mythos 级天花板——你花额度去买的那个模型，2026-11-09 刷新 |
| [Claude Opus 5](agents/claude-opus-5.md) | 前沿 agentic 模型 | Fable 之下的 Opus 档；9 月 22 日之前是 Claude Code 的默认 Opus，此后由 Opus 5.5 接替（12 月 21 日起多数方案的默认是 Opus 5.6 和 Sonnet 5.6） |
| [GPT-6 Astra](agents/gpt-6-astra.md) | 前沿 agentic 模型 | OpenAI 当前的天花板（2026-09-03），面向公众发布的是受限版本 |
| [GPT-5.5](agents/gpt-5.5.md) | 前沿 agentic 模型 | OpenAI 2026 春季的模型，作为 GPT-5.6 到 Astra 的血统参照保留 |
| [Kimi K3](agents/kimi-k3.md) | 开放权重 agentic 模型 | 首个开放的 3T 级模型——2.8T 参数、原生视觉、100 万上下文、自定义许可 |
| [GLM-5.3](agents/glm-5.md) | 开放权重 agentic 模型 | 按厂商数字最强的开放权重编码模型，自定义许可——且网安能力不设闸 |
| [DeepSeek V4](agents/deepseek-v4.md) | 开放权重 agentic 模型 | 1.6T 参数下的 MIT；SWE-bench Verified 80.6，且因权重开放而可复现 |
| [Qwen3-Coder](agents/qwen3-coder.md) | 开放权重 agentic 模型 | 塞得进去的那个——80B 里激活约 3B，256K→100 万上下文，跑在你所在的地方 |
| [Superpowers](agents/superpowers.md) | Agentic skills 框架 | 一整套方法论 + 可组合 skills 层，可接到 Claude Code、Codex、Cursor 等 agent 之上 |
| [ECC](agents/ecc.md) | Agentic skills 框架 | 跨 harness 插件：327 个 skill、72 个 subagent、强制 hooks、记忆库和 AgentShield 配置扫描，Claude Code 优先 |
| [gstack](agents/gstack.md) | Agentic skills 框架 | 给 Claude Code 和 Codex CLI 用的审查、QA、破坏性命令拦截和自带检查记录的 PR（另有九个宿主是 experimental），skill 加 hook 形态，公开 A/B 测评并删掉输掉的 skill |

</details>
<details>
<summary><strong>消费级个人 agent</strong>（14 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | 消费级个人 agent | OpenAI 放在 ChatGPT 里的常驻 agent——GPT-6 Astra、自己的云电脑，可在 Slack、邮件和电话里找到；Plus、Pro、Business 可用，含欧洲 |
| [Skydive](agents/openai-skydive.md) | 消费级个人 agent | OpenAI 在 macOS 和 Windows 版 ChatGPT 桌面应用里的实时电脑操作——当着你的面操作你自己的电脑，可用语音或文字随时纠正；欧洲经济区、英国、瑞士以外的 Pro，以及 Business Premium |
| [Gemini Task](agents/gemini-task.md) | 消费级个人 agent | Gemini 应用的 agent 模式（原 Spark）——在 Google Workspace 与 Chrome 里定时干活，公开列出确认清单 |
| [Claude（Cowork）](agents/claude-cowork.md) | 消费级个人 agent | Cowork 已并入 Claude 应用——任务可定时、在隔离的云端会话里持续运行，三种命名清楚的审批模式 |
| [Claude Duet](agents/claude-duet.md) | 消费级个人 agent | Anthropic 独立的主动型 agent 应用：早间简报、每隔几小时查一次你的账号、自己的虚拟机，设计上会在重要操作前先问你，但不保证每次都问；欧洲经济区、英国、瑞士不可用 |
| [Muse（Meta）](agents/meta-muse.md) | 消费级个人 agent | Meta 在自家应用和 WhatsApp 里的跑腿 agent——专属云端虚拟机、一次性卡号付款，已在美国、欧盟、英国、印度、日本等地开放 |
| [Instinct](agents/instinct.md) | 消费级个人 agent | 独立公司做的个人 agent，在 iMessage、RCS、Telegram、Signal 或自家应用里发消息、打电话就能用——预订、下单、付账单，并称购买前会先问你；默认用于训练，可退出 |
| [Grok Bot](agents/grok-bot.md) | 消费级个人 agent | SpaceX 的一组常驻 Bot，共用 Grok Build（原 Cursor）云上的一台电脑，可按计划重跑保存的技能 |
| [Cue（Manus）](agents/manus-cue.md) | 消费级个人 agent | Manus 的个人 agent 应用，每个 agent 都有自己的邮箱、电话、钱包和电脑；邀请制抢先体验 |
| [豆包](agents/doubao.md) | 消费级个人 agent | 字节跳动的助手，工作任务模式能交付办公文件、运行定时任务；操作手机应用的服务已于 2026 年 12 月下线（据媒体报道） |
| [千问 App](agents/qwen-app.md) | 消费级个人 agent | 阿里的消费级应用变成了跑腿 agent——成品交付、定时任务、外卖、酒店和政务 |
| [AutoGLM](agents/autoglm.md) | 消费级个人 agent | 智谱的手机操作 agent：一个在云手机上干活的免费应用，加上能操作你自己手机的 Apache-2.0 框架 Open-AutoGLM |
| [元宝](agents/yuanbao.md) | 消费级个人 agent | 腾讯的免费助手，Hy3 Agent 功能交付办公文件——WorkBuddy 同一模型家族的消费级那一端 |
| [Today](agents/today-ai.md) | 消费级个人 agent | 主打记忆与主动帮助的个人 AI 助理：早晚间简报、定时任务、云端电脑和 Chrome 插件；中国版数据原则上留在中国大陆，另有国际版 |

</details>

## 可以这样开始

如果还不确定从哪里切入，可以先按这些示意路径读一轮，再按自己的场景分支出去。

| 如果你更像这样 | 推荐阅读路径 | 这条路径会帮你回答什么 |
| --- | --- | --- |
| 我想找一个日常 coding agent，但还没想清楚终端还是编辑器 | [Claude Code](agents/claude-code.md) → [终端编码 CLI 对比](comparisons/coding-cli-agents.md) → [Grok Build 桌面版（原 Cursor）](agents/cursor.md) → [Cline](agents/cline.md) → [use-cases/coding-automation.md](use-cases/coding-automation.md) | 哪个厂商 CLI 配你的模型、终端优先 vs 编辑器中心 vs 自己设置批准怎么取舍 |
| 我已经喜欢 Claude Code 或 Codex，但想补强 orchestration | [Claude Code](agents/claude-code.md) → [oh-my-claudecode](agents/oh-my-claudecode.md) → [Codex](agents/codex.md) → [oh-my-codex](agents/oh-my-codex.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | 底层 agent 够不够用，什么时候值得再加一层工作流 |
| 我想搞清楚 2026 模型竞赛怎么改变 agent 选型 | [Claude Fable 5.2](agents/claude-fable-5.md) → [Claude Opus 5](agents/claude-opus-5.md) → [GPT-6 Astra](agents/gpt-6-astra.md) → [Codex](agents/codex.md) → [Claude Code](agents/claude-code.md) → [市场事件](market-events.md) | 前沿档与其下的默认档怎样抬高能力天花板，又怎样影响产品选型 |
| 我想要专用 AI IDE，而不是继续拼装工具 | [Grok Build 桌面版（原 Cursor）](agents/cursor.md) → [Devin Desktop](agents/windsurf.md) → [GitHub Copilot](agents/github-copilot.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | AI 原生编辑器和生态型平台怎么区分 |
| 我想把 ticket 交出去，过一会儿再回来验收 | [Codex](agents/codex.md) → [Devin](agents/devin.md) → [Claude Managed Agents](agents/claude-managed-agents.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | 异步云端委派和管理式后台自动化有什么差别 |
| 我需要开源、自托管或者更强本地控制面 | [OpenCode](agents/opencode.md) → [OpenHands](agents/openhands.md) → [Goose](agents/goose.md) → [Hermes Agent](agents/hermes-agent.md) → [capabilities](capabilities/README.md) | 终端控制、开源执行和本地运行控制面的取舍 |
| 我不是买产品，而是要搭自己的 agent 体系 | [LangChain](agents/langchain.md) → [LangGraph](agents/langgraph.md) → [capabilities](capabilities/README.md) → [comparisons/mainstream-agent-landscape.md](comparisons/mainstream-agent-landscape.md) | framework、runtime、product 三者边界怎么分 |

## 免责声明

表格里的 star 数和 7 天增量，都是仓库更新时点抓取的 GitHub 快照；不同周次之间会出现波动，少量取整误差也是正常的。每个项目的描述、厂商和能力总结，反映的是写作时点的公开信息，可能因项目演进、被收购、转型而过时。本仓库提供的是**选型参考**，不是背书、不是投资建议、也不是生产可用性保证。最终决策前请以各项目自己的官方文档为准。

## 第三方内容与商标

[MIT 许可证](../LICENSE)适用于本仓库自己的内容，包括文字、图片、数据文件和脚本，不包括第三方的产品名称、商标和 logo，也不包括从别处引用的原文。这些归各自的权利人所有。

产品名称只用来指明所介绍的产品。除非另有说明，本仓库与文中的公司和项目没有隶属、合作或背书关系。

每个项目都有自己的许可证，使用或复制之前，请到该项目的仓库查看。部分引文是译文：除非来源自己提供了该语言的版本，否则由本仓库翻译，以原文为准。

如果你认为内容侵犯了你的权利，或不同意我们对你或你的项目的描述，请用[联系表单](https://aiagentmap.dev/zh/contact/)。GitHub issue 是公开的。
