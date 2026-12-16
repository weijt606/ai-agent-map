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

> **最后更新：** 2026-12-16 · **快照窗口：** 2026-12-09 → 2026-12-16（自上次更新以来的增量：**日历 7 天**，按抓取时间约 7.31 天，上个窗口 5.70 天，所以下面的比较都按实际时长）· **star 数：** 更新时点抓取

项目名链接指向上游 GitHub 仓库。本仓库已写入的 profile，在"在本仓库中的状态"列单独给出链接。

| 排名 | 项目 | 当前 stars | 快照增量 | 在本仓库中的状态 | 应该怎么读 |
| --- | --- | --- | --- | --- | --- |
| #1&#8288;（=） | [Orca](https://github.com/stablyai/orca) | 188.2k | +20,407 | 已收录 · [profile](agents/orca.md) | **连续第五个窗口坐 #1**，按实际时长涨 **13%** 到约 19,551/周，是它迄今最快的速度，按周率领先 #2 约 11,235/周。连坐五期超过 Hermes Agent 的四连（04-11 → 05-02），只有 mattpocock/skills 的九连（06-24 → 08-27）更长；比它跑得更快的只有 Hermes Agent 4 月的两个窗口。**越过 18.5 万**（188,201）。十一个桌面版本（`v1.4.301`–`v1.4.312`）和两个 Android 预发布版 |
| #2&#8288;（=） | [T3 Code](https://github.com/pingdotgg/t3code) | 102.6k | +8,680 | 已收录 · [profile](agents/t3-code.md) | 守住 #2；这是它**第二个可测窗口**，按实际时长涨 **18%**（约 8,316/周）。**越过 10 万**（102,612）。一个版本（`v0.1.16`），另有 28 个 nightly 构建和两个 Android beta |
| #3&#8288;（=） | [mattpocock/skills](https://github.com/mattpocock/skills) | 349.2k | +6,060 | 候补（Skills 浪潮） | 按实际时长持平（降 1%）。对 [Superpowers](agents/superpowers.md) 的领先从 8,000 扩大到 **10,195**（349,236 对 339,041）。**越过 34.5 万**。十八个提交，没有发版 |
| #4&#8288;（=） | [ECC](https://github.com/affaan-m/ECC) | 323.8k | +4,027 | 已收录 · [profile](agents/ecc.md) | 按实际时长降 **23%**（约 3,858/周），尽管主分支又有了动静：12 月 14–15 日合进 100 多个提交，是 11 月 20 日以来第一次，没有发版。**越过 32 万**（323,803） |
| #5&#8288;（↑） | [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 273.4k | +3,968 | 已收录 · [profile](agents/hermes-agent.md) | 按实际时长涨 **109%**（约 3,802/周），从 #10 升到 #5，是 09-30（也是 #5）以来最好的名次。1.0 之后发了五个补丁版（`v1.0.1`–`v1.0.5`），另有 canary 构建。**越过 27 万**（273,435） |
| #6&#8288;（↓） | [Superpowers](https://github.com/obra/superpowers) | 339.0k | +3,865 | 已收录 · [profile](agents/superpowers.md) | 连降两期后按实际时长持平（降 4%）。12 月 12 日发布 **`v7.1.0`**，是 `v7.0.2`（11 月 3 日）之后第一个版本：brainstorming 开头问题更少，小修改有更短的路径，删除有未提交文件的 worktree 前会先问 |
| #7&#8288;（↑） | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 296.0k | +3,436 | 已收录 · [profile](agents/deepseek-harness.md) | 按实际时长涨 **34%**，是 10 月以来第一次加速，也是它 11-04 最后一次坐 #1 之后第一次升位；连续在榜 15 个窗口。四个通往 `dsh-v0.3.0` 的预发布版（`alpha.1`、`rc.1`–`rc.3`）。**越过 29.5 万**（295,963） |
| #8&#8288;（↓） | [Graphify](https://github.com/Graphify-Labs/graphify) | 161.7k | +2,846 | 已收录 · [profile](agents/graphify.md) | 第六个可测窗口，按实际时长持平（降 1%）。一个版本 `v0.9.130`。**越过 16 万**（161,653） |
| #9&#8288;（↓） | [anthropics/skills](https://github.com/anthropics/skills) | 208.6k | +2,546 | 候补（Skills 浪潮） | 按实际时长持平（降 8%），窗口内没有提交 |
| #10&#8288;（↓） | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 74.1k | +2,000 | 已收录 · [profile](agents/cli-anything.md) | 按实际时长降 **10%**；#10 是它最低的名次。9 月 22 日以来仍没有提交，`v0.4.0`（6 月 25 日）之后没有发版。**越过 7.4 万**（74,085） |

- 热度适合发现项目，不能单独拿来做选型。
- **窗口长度。** 两次抓取相隔约 **7.31 天**（UTC 12 月 9 日 08:27 → 12 月 16 日 15:48），上个窗口 **5.70 天**。下面的比较全部按实际时长；表里放日历 7 天的原始增量，个位数的变化按持平看。
- **同口径看，榜面涨了 9%。** 这十席上期都可测。前十约 55,409/周，上期约 50,937（涨 9%）；去掉 Orca，其余九席约 35,858/周，上期约 33,623（涨 7%）。#10 门槛持平（约 1,815 → 约 1,916/周，涨 6%）。两期都有增量的 71 个仓库里，**30 个加速、41 个放缓**（不算 OpenClaw；41 个里包括 star 变少的 QwenPaw 和 CoStrict）。
- **[Orca](agents/orca.md) 连续第五个窗口坐 #1**，涨 13% 到约 19,551/周。连坐五期超过 Hermes Agent 4 月的四连；只有 mattpocock/skills 的九连（06-24 → 08-27）更长。它发了十一个桌面版本，上期十二个，发版节奏仍解释不了这次增长。
- **[T3 Code](agents/t3-code.md) 守住 #2，越过 10 万。** 有了第二个可测窗口，它终于有速度可比：涨 18% 到约 8,316/周。
- **[Hermes Agent](agents/hermes-agent.md) 发 1.0 之后速度翻倍**（涨 109%），从 #10 升到 #5；**[DeepSeek Harness](agents/deepseek-harness.md) 10 月以来第一次加速**（涨 34%，#8 → #7）。榜上的两个 agent 都在加速，skills 集合则持平或放缓。
- **skills 集合各走各的。**[ECC](agents/ecc.md) 在维护者重新开始合并的这个窗口降了 23%；[Superpowers](agents/superpowers.md) 在发布 `v7.1.0` 的窗口持平（降 4%）；mattpocock/skills（降 1%）和 anthropics/skills（降 8%）持平。[CLI-Anything](agents/cli-anything.md) 没有提交，又放缓 10%，现在比 11-25 的速度低约 68%。
- **席位：infra 四席、skills 四席、agent 两席。** infra **连续第四个窗口**占**四席**（#1、#2、#8、#10）。skills 占**四席**（#3、#4、#6、#9），**连续第八个窗口**全是通用集合。agent 占**两席**：[Hermes Agent](agents/hermes-agent.md) #5，[DeepSeek Harness](agents/deepseek-harness.md) #7。这十个名字和上期完全一样。
- **长连续在榜。** Superpowers 和 mattpocock/skills 各延长到连续 30 个窗口，DeepSeek Harness 15 个，anthropics/skills 8 个，Orca、ECC、Graphify 各 6 个（都从 11-11 起），CLI-Anything 4 个。
- **12 月 9 日进入跟踪的八个仓库出了第一个增量。**[CC Switch](agents/cc-switch.md) +1,760（约 1,686/周，第 11，紧贴榜外），[gstack](agents/gstack.md) +1,334（第 15），[Understand Anything](agents/understand-anything.md) +695（第 24），[Rakazo](agents/rakazo.md) +514（第 29），[Nod](agents/nod.md) +380（第 34），[Paradev](agents/paradev.md) +157（第 49），[cc-haha](agents/cc-haha.md) +74（第 63），[Claude Code Router](agents/claude-code-router.md) +68（第 66）。这些按"覆盖"读，不算加速；下期起才有速度可比。Understand Anything 在窗口内搬到了 `KnowifyLab/Understand-Anything`，跟踪也一并迁了过去。
- **模型层：Codex CLI 在 GPT-6.3 Astra 发布当天就把它设为默认。**（1）OpenAI 12 月 11 日把 **GPT-6.3 Astra** 放上 API，模型页没给基准分。[Codex CLI](agents/codex.md) `rust-v0.177.3`（12 月 11 日）把它设为打包目录的默认模型（PR 67276），GPT-6.2 Sol 当了三周默认就被替掉；`rust-v0.178.0`（12 月 15 日）又让没配置模型的合格账号新建对话默认用它。它同日上了 [Copilot](agents/github-copilot.md)；[Pi](agents/pi.md) `v1.10.0` 加了它，但没设为默认。（2）[Goose](agents/goose.md) `v1.63.0`（12 月 10 日）把 Anthropic provider 的默认换成 Sonnet 5.5。[Claude Code](agents/claude-code.md) `v2.1.341`–`v2.1.348` 没换默认模型，但收紧了权限：沙箱里的命令默认不再读取保存的 SSH 和云服务登录凭据，auto 模式下 `sandbox.autoAllowBashIfSandboxed` 也不再替沙箱里的 Bash 命令放行（前一项在 Claude Desktop 里暂缓）。[Gemini CLI](agents/gemini-cli.md) `v0.74.0` 的源码默认仍是 `gemini-2.5-pro`。（3）DeepSeek 发布 **DeepSeek-V4.1-Flash-1214** 开放权重（12 月 12 日，MIT），自报 Terminal-Bench 4.1 为 61.1，1017 版是 39.2。（4）Copilot 12 月 14 日按公告下线了五个模型；**Kimi K3 改到 12 月 18 日**，也就是 GitHub 早先给 MAI-Code-1.1-Flash 云端模型定的日子。12 月 15 日起 `gemini-4-argon` 弃用：已有项目路由到 `gemini-4-carbon`，新项目不能再调用。详见 [market-events](market-events.md)。
- **安全：四个被跟踪项目发了公告。**[OpenCode](agents/opencode.md) GHSA-6rrh-crf8-pfvx（High，12 月 12 日）：网页可以通过本地 Web UI 的 `/api/fs/read` 实现远程代码执行，2.2.6 已修复。[Paseo](agents/paseo.md) 发了八条（四条 High），server 0.21.0 与 Desktop 0.21.2 已修复。[ZeroClaw](agents/zeroclaw.md) GHSA-cmrm-r89p-x8pf（High）：在命令前加 `PATH=` 这类赋值就能绕过 shell 白名单，0.8.6 已修复。[n8n](agents/n8n.md) 发了八条（两条 High：存储型跨站脚本，以及能让成员在主机上执行代码的原型污染）。
- **新增一个 profile：[Skydive](agents/openai-skydive.md)**，OpenAI 在 macOS 版 ChatGPT 桌面应用里的实时电脑操作（12 月 14 日），收进[个人 agent](comparisons/personal-agents.md) 页；和页上的云端 agent 不同，它当着你的面操作你自己的 Mac。Google 新的 Gemini agent（12 月 14 日），即 Gemini 应用里的"Agent"标签页，记在 [Gemini Task](agents/gemini-task.md) profile 里，因为它是同一个应用的 agent 入口。[SakanaAI/SakanaCode](https://github.com/SakanaAI/SakanaCode)（2026 年 12 月，核心与 CLI 为 Apache-2.0，抢先体验，为 Sakana Fugu Max 打造）和 [simplexai-labs/linger](https://github.com/simplexai-labs/linger)（7.1k，本地优先的个人 agent）列入候补。仍未覆盖：[multica-ai/multica](https://github.com/multica-ai/multica)（60.7k）、[code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)（71.5k，源码可见）、[OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)（15.9k）、[HKUDS/DeepCode](https://github.com/HKUDS/DeepCode)（16.9k）、[microsoft/FreeHand](https://github.com/microsoft/FreeHand)（12.5k，上期 8.8k）、[ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)（58.7k，上期 41.2k）、[nexu-io/open-design](https://github.com/nexu-io/open-design)（112.4k）和 [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)（221.0k）。本次扫描新加：[langchain-ai/deepagents](https://github.com/langchain-ai/deepagents)（32.0k，MIT），LangChain 的 agent harness；[openai/openai-agents-python](https://github.com/openai/openai-agents-python)（31.3k，MIT），OpenAI 的多 agent 框架，两者体量都不小，本图还没有 profile；[mattpocock/sandcastle](https://github.com/mattpocock/sandcastle)（9.6k，MIT），编排沙箱里的编码 agent；[Tencent/LoopForge](https://github.com/Tencent/LoopForge)（6.7k），用自托管工作流驱动 CodeBuddy、Codex 和 Claude Code。[wangzan101/Mika](https://github.com/wangzan101/Mika)（11.5k）、[mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)（10.5k）和 [janestreet/agent_skills](https://github.com/janestreet/agent_skills)（19.3k）继续观察。其余大体量结果是单个 skill、代理或不在范围内。
- 里程碑，按原始数字而不是四舍五入后的列核对：**mattpocock/skills 34.5 万**、**ECC 32 万**、**DeepSeek Harness 29.5 万**、**Hermes Agent 27 万**、**Orca 17 万、17.5 万、18 万、18.5 万**、**Graphify 16 万**、[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) **12.5 万**、[Gemini CLI](agents/gemini-cli.md) **11 万**、**T3 Code 10 万**；按千位：[Understand Anything](agents/understand-anything.md) **9.6 万**、[Ruflo](agents/ruflo.md) **8.4 万**、[CodeGraph](agents/codegraph.md) **8 万**、**CLI-Anything 7.3 万和 7.4 万**、[LiteLLM](agents/litellm.md) **6.5 万**、[herdr](agents/herdr.md) **5.5 万**、[oh-my-pi](agents/oh-my-pi.md) **4.1 万**、[Paseo](agents/paseo.md) **2.8 万**。差一点的：[SWE-agent](agents/swe-agent.md) **差 3** 到 2.1 万，[TrueForge](agents/trueforge.md) 差 34 到 7k，[Rakazo](agents/rakazo.md) 差 40 到 1.2 万，[agentmemory](https://github.com/rohitg00/agentmemory) 差 45 到 3.1 万，[CrewAI](agents/crewai.md) 差 54 到 6.2 万。
- [OpenClaw](agents/openclaw.md) 仍是绝对 star 第一，396.3k（+407，按实际时长涨 12%）；已写 profile，但不进增量榜，因为这么大的项目逐周增量噪声太大。

<details>
<summary>更多窗口笔记：skills 浪潮占比、OpenClaw，以及前 10 之外仍在增长的项目</summary>

- `.claude/skills` 浪潮**占前十中的四席**：#3、#4、#6、#9，连续第八个窗口全是通用集合。政策不变：curated 集合作为 Skills Wave 条目跟踪，在 [Agent Skills](comparisons/agent-skills.md) 页比较；框架端通过 [Superpowers](agents/superpowers.md) 和 [ECC](agents/ecc.md) 写 profile。
- 刚好卡在榜外（按实际时长）：[CC Switch](agents/cc-switch.md) 161.8k（+1,760）第 11，第一个可测增量；[Paperclip](agents/paperclip.md) 122.3k（+1,745）第 12，持平（降 6%）；[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 125.2k（+1,593）第 13，持平（降 4%）；[OpenCode](agents/opencode.md) 233.5k（+1,589）第 14，涨 13%；[gstack](agents/gstack.md) 144.3k（+1,334）第 15，第一个可测增量；[Codex CLI](agents/codex.md) 138.8k（+1,058）第 16，涨 69%；[Pi](agents/pi.md) 127.4k（+1,049）第 17，持平（降 9%）；[Ruflo](agents/ruflo.md) 84.5k（+902）第 18，持平（降 5%）；[Claude Code](agents/claude-code.md) 159.5k（+881）第 19，涨 14%；[claude-mem](agents/claude-mem.md) 123.1k（+812）第 20，降 17%。OpenClaw 不进榜，所以这些榜外名次也按同样口径数。
- **上期榜外的跳涨都还了回去。**[TradingAgents](https://github.com/TauricResearch/TradingAgents) 在 +128% 之后降 64%（+604，第 27），[Open Code Review](agents/open-code-review.md) 降 61%（+503，第 30）。academic-research-skills（降 4%）和 scientific-agent-skills（降 10%）都在 6.1 万上下；academic-research-skills 现在领先 211（60,937 对 60,726）。**两个被跟踪仓库 star 变少：**[QwenPaw](agents/qwenpaw.md) 少了 196，到 38,420；[CoStrict](agents/costrict.md) 少了 1；本图找不到原因。
- 本窗口仍在涨但没进前 10（按增量，日历 7 天的原始口径）：[CC Switch](agents/cc-switch.md) 161.8k（+1,760）、[Paperclip](agents/paperclip.md) 122.3k（+1,745）、[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 125.2k（+1,593）、[OpenCode](agents/opencode.md) 233.5k（+1,589）、[gstack](agents/gstack.md) 144.3k（+1,334）、[Codex CLI](agents/codex.md) 138.8k（+1,058）、[Pi](agents/pi.md) 127.4k（+1,049）、[Ruflo](agents/ruflo.md) 84.5k（+902）、[Claude Code](agents/claude-code.md) 159.5k（+881）、[claude-mem](agents/claude-mem.md) 123.1k（+812）、[academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 60.9k（+776）、[n8n](agents/n8n.md) 214.3k（+742）、[herdr](agents/herdr.md) 55.6k（+730）、[Understand Anything](agents/understand-anything.md) 96.6k（+695）、[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 60.7k（+690）、[Paseo](agents/paseo.md) 28.2k（+642）、[TradingAgents](https://github.com/TauricResearch/TradingAgents) 126.5k（+604）、[Browser Use](agents/browser-use.md) 123.7k（+573）、[Rakazo](agents/rakazo.md) 12.0k（+514）、[Open Code Review](agents/open-code-review.md) 59.5k（+503）、[OpenHands](agents/openhands.md) 95.7k（+484）、[oh-my-pi](agents/oh-my-pi.md) 41.3k（+456）、[CodeGraph](agents/codegraph.md) 80.3k（+405）、[Nod](agents/nod.md) 7.6k（+380）、[LangGraph](agents/langgraph.md) 46.4k（+356）、[LiteLLM](agents/litellm.md) 65.1k（+350）、[Langfuse](agents/langfuse.md) 38.7k（+316）、[CrewAI](agents/crewai.md) 61.9k（+299）、[LangChain](agents/langchain.md) 150.9k（+292）、[Goose](agents/goose.md) 57.7k（+282）、[TrueForge](agents/trueforge.md) 7.0k（+254）、[DeerFlow](agents/deer-flow.md) 86.5k（+237）、[jcode](agents/jcode.md) 22.6k（+226）、[Gemini CLI](agents/gemini-cli.md) 110.0k（+225）、[mini-swe-agent](agents/mini-swe-agent.md) 10.6k（+182）、[Qwen Code](agents/qwen-code.md) 31.4k（+178）、[anthropics/financial-services](https://github.com/anthropics/financial-services) 41.9k（+159）、[AutoGPT](agents/autogpt.md) 188.5k（+157）、[Paradev](agents/paradev.md) 17.5k（+157）、[nanobot](agents/nanobot.md) 50.8k（+142）、[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.4k（+134）、[agentmemory](https://github.com/rohitg00/agentmemory) 31.0k（+116）、[12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.7k（+102）、[OpenHuman](agents/openhuman.md) 43.2k（+97）、[QM](agents/qm.md) 16.6k（+91）、[ZCode](agents/zcode.md) 9.2k（+88）、[Omnigent](agents/omnigent.md) 11.8k（+88）、[Grok Build](agents/grok-build.md) 28.3k（+87）、[Trail Code (Graft)](agents/graft.md) 11.8k（+86）、[CowAgent](agents/cowagent.md) 48.4k（+81）、[Aider](agents/aider.md) 50.5k（+80）、[ZeroClaw](agents/zeroclaw.md) 33.8k（+77）、[cc-haha](agents/cc-haha.md) 15.9k（+74）、[LlamaIndex](agents/llamaindex.md) 53.3k（+69）、[Cline](agents/cline.md) 72.2k（+69）、[Claude Code Router](agents/claude-code-router.md) 38.6k（+68）、[Kimi Code](agents/kimi-code.md) 8.5k（+62）、[NanoClaw](agents/nanoclaw.md) 31.3k（+59）、[Letta (MemGPT)](agents/memgpt.md) 25.7k（+59）、[Continue](agents/continue.md) 36.7k（+50）、[SWE-agent](agents/swe-agent.md) 21.0k（+46）、[eve](agents/eve.md) 6.3k（+45）、[Open Interpreter](agents/open-interpreter.md) 69.1k（+42）、[CodeWhale](agents/codewhale.md) 41.3k（+41）、[OpenHarness](agents/openharness.md) 16.3k（+26）、[Flowise](agents/flowise.md) 55.6k（+9）、[MiMoCode](agents/mimocode.md) 13.8k（+4）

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
- **[消费级个人 agent](comparisons/personal-agents.md)** —— 你把日常交出去的那类 agent——ChatGPT dots、Skydive、Gemini Task、Claude、Muse、Grok Bot、Cue、豆包、千问、AutoGLM、元宝、Today——按事实和控制力比较，而不是按热度，因为闭源产品没有可供排名的公开数字。
- **[Agent Skills](comparisons/agent-skills.md)** —— skill 是什么、哪些 agent 能加载它，以及最大的五个集合和框架（mattpocock/skills、Superpowers、ECC、anthropics/skills、addyosmani/agent-skills）在类型、体量、维护者和许可证上的对比，外加装别人的 skill 前要查什么。集合在这里比较，不单独写 profile。
- **[观测与评估](comparisons/observability-and-evals.md)** —— 上面这一切之下的那一层：agent 一旦无人值守地跑起来，故障就不再长得像崩溃，而是长得像静默的质量漂移。对比 [Langfuse](agents/langfuse.md)、Opik、Phoenix、Helicone、LangSmith 等——并理清这个领域里"开源"的四种不同含义。

## 市场脉搏

当下影响选型的三条结构性主线——完整的日期与来源档案见[市场事件](market-events.md)：

- **`.claude/skills` 浪潮占四席，mattpocock/skills 仍领先 Superpowers**（2026-05 起）：curated skill 合集与 skills 框架六个月来一直占据每周热度前 10 的 2 到 6 席，席位数一直在轮换而不是不动：6/10，然后 2/10、3/10、4/10、5/10、3/10，连续四个窗口 4/10，连续两个窗口 5/10（2026-11-11 与 11-18，第一次五席全是通用集合），2026-11-25 是 4/10，2026-12-03 是 5/10，2026-12-09 与本期（2026-12-16）都是 **4/10**：[mattpocock/skills](https://github.com/mattpocock/skills)、[ECC](agents/ecc.md)、[Superpowers](agents/superpowers.md) 和 [anthropics/skills](https://github.com/anthropics/skills)，全是通用集合。mattpocock（349,236）领先 Superpowers（339,041）10,195，所以本图跟踪的最大集合是一个个人目录，正是本图自 6 月以来提示的单人风险；本窗口领先继续扩大（6,060 对 3,865）。ECC（323,803）排第三。本图通过 Superpowers 和 ECC 写框架端的 profile，集合放在 [Agent Skills](comparisons/agent-skills.md) 页比较。
- **两家的模型阶梯每一级都有人了，Google 也有了新的顶端**：[Claude Fable 5.2](agents/claude-fable-5.md)（11 月 9 日）、OpenAI 的 **GPT-6.3 Astra**（12 月 11 日，9 月 3 日开始的 [GPT-6 Astra](agents/gpt-6-astra.md) 系列的最新一版）和 Google 的 **Gemini 4 Carbon**（10 月 28 日发布，11 月 10 日进入 Gemini API）在顶端；往下是 **Opus 5.5**（9 月 22 日）、中间档 **Sonnet 5.5**（9 月 28 日，Claude Code 的默认）与 **GPT-6.2 Sol**（11 月 17 日，11 月 20 日起是 Codex 的默认，直到 12 月 11 日发布的 **GPT-6.3 Astra** 当天把它替掉），再往下是最低档 **GPT-6 Luna**（9 月 22 日）与 **Claude Haiku 5.5**（10 月 7 日）。**10 月 26 日** OpenAI 又加了 **GPT-6.1 Terra**，可在 Codex 里选用，但没有设为默认。Google 的 **Gemini 4 Argon** 于 **10 月 13 日**开放付费 API，**12 月 1 日**被弃用（12 月 15 日起已有项目路由到 Carbon，新项目不能再调用），**Gemini 4 Neon**（11 月 18 日）位于 Carbon 与 **Gemini 4 Hydrogen**（11 月 12 日）之间；Meta 于 10 月 12 日发布 **Muse Wonder**。开放权重一侧，**Kimi K3.1 Pro** 的权重最晚 11 月 5 日已公开，DeepSeek 又更新了 **V4.1-Flash**（`-1214`，12 月 12 日）。见[基准与计费](comparisons/benchmarks-and-billing.md)。
- **产品边界在向上坍缩**：OpenAI 把 Codex 并入 ChatGPT 应用（7 月 9 日），又在 DevDay（9 月 29 日）用可在任何设备上使用的可复用云端环境，把它进一步搬离笔记本——OpenAI 侧的"选哪个 coding agent"继续在变成"你怎么用 ChatGPT"。打包默认模型一个月里换了两次：`rust-v0.153.4`（9 月 4 日）起是 [GPT-6 Astra](agents/gpt-6-astra.md)，`rust-v0.159.1`（9 月 29 日）起是 **GPT-6.1 Sol**，`rust-v0.161.0`（10 月 7 日）把它带到主发布线。`0.162.0`（10 月 8 日）起 TUI 还会跟随服务端的模型默认，所以实际生效的默认不发版也能变；**10 月 14 日** OpenAI 又让 GPT-5.5 从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）。"没有被跟踪的编码 agent 在发版里换默认"的连续纪录在 11 月 9 日停在五个窗口，但不是 Codex 换的：[Claude Code](agents/claude-code.md) 把 Fable 默认换成 5.2，[Pi](agents/pi.md) 把 `anthropic` provider 的默认换成 Opus 5.5；Codex 的主默认自 9 月 29 日起一直是 GPT-6.1 Sol，直到 **`rust-v0.171.0`（11 月 20 日）换成 GPT-6.2 Sol**；同一天 [Pi](agents/pi.md) `v1.6.0` 也把它的 OpenAI 系 provider 换了过去；**`rust-v0.177.3`（12 月 11 日）又换成 GPT-6.3 Astra**，就在这个模型上 API 的当天。如果你按默认值跑 Codex，仍然请钉死模型 id——同时要知道钉死的模型也可能被下线；这两样产品都不会替你固定住。审批也变了：**`rust-v0.175.0`（12 月 9 日）**起，使用 OpenAI 提供方、有工作区写权限、审批策略是 `on-request` 或 granular 的会话，除非你设置了 `approvals_reviewer`，审批提示会交给自动审查。详见 [Codex](agents/codex.md)。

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
| 消费级个人 agent | [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md), [Claude（Cowork）](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse（Meta）](agents/meta-muse.md), [Grok Bot](agents/grok-bot.md), [Cue（Manus）](agents/manus-cue.md), [豆包](agents/doubao.md), [千问 App](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [元宝](agents/yuanbao.md), [Today](agents/today-ai.md) | 想把跑腿、收件箱、预订或手机交给一个以产品形式出售、而不是自己运行的 agent 的人（见[个人 agent 对比](comparisons/personal-agents.md)） |
| 通用自主 agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | 想要通用自主任务执行的人（ml-intern 是 ML 工程取向的特化版本；WorkBuddy 和 Kimi Work 把同一套循环对准桌面知识工作，而不是代码仓库） |
| 自建系统 | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | 想自己搭 agent 平台的团队 |
| 运行时 & 工具 | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | 需要工作流自动化、代码执行、LLM 网关、agent 上下文基础设施、agent 驱动 CLI 或可视化构建器的团队 |
| 观测与评估 | [Langfuse](agents/langfuse.md) | agent 已经跑在生产上，需要知道它做了什么、花了多少、质量有没有漂移的人（见[观测与评估](comparisons/observability-and-evals.md)） |
| 浏览器 agent | [Browser Use](agents/browser-use.md) | 任务活在一个没有 API 的网站上的人——这和"agent 怎么改文件"是两个问题，因为它决定的是允许一个 agent 以你的身份在开放互联网上做什么 |
| 自托管 / 本地 runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | 需要端侧隐私、长期运行、本地控制、渠道、设备或个人数据生活集成能力的人 |

## 当前已覆盖的主流项目

已收录 117 个项目，按形态分组。展开任意一组，或到 [agents/](agents/README.md) 浏览完整的路线表与覆盖表。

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
<summary><strong>消费级个人 agent</strong>（13 个）</summary>

| 项目 | 路线 | 一句话定位 |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | 消费级个人 agent | OpenAI 放在 ChatGPT 里的常驻 agent——GPT-6 Astra、自己的云电脑，可在 Slack、Teams 和电话里找到；仅限 Pro，欧洲不可用 |
| [Skydive](agents/openai-skydive.md) | 消费级个人 agent | OpenAI 在 macOS 版 ChatGPT 桌面应用里的实时电脑操作——当着你的面操作你自己的 Mac，可用语音或文字随时纠正；欧洲经济区、英国、瑞士以外的 Pro，以及 Business Premium |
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