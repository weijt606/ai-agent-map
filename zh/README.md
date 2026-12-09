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

> **最后更新：** 2026-12-09 · **快照窗口：** 2026-12-03 → 2026-12-09（自上次更新以来的增量：**日历 6 天**，按抓取时间约 5.70 天，上个窗口 8.00 天，所以下面的比较都按实际时长）· **star 数：** 更新时点抓取

项目名链接指向上游 GitHub 仓库。本仓库已写入的 profile，在"在本仓库中的状态"列单独给出链接。

| 排名 | 项目 | 当前 stars | 快照增量 | 在本仓库中的状态 | 应该怎么读 |
| --- | --- | --- | --- | --- | --- |
| #1&#8288;（=） | [Orca](https://github.com/stablyai/orca) | 167.8k | +14,098 | 已收录 · [profile](agents/orca.md) | **连续第四个窗口坐 #1**，按实际时长涨 **23%** 到约 17,322/周，是 4 月 Hermes Agent 之后本榜最快的速度，按周率领先 #2 约 10,290/周。连坐四期追平 Hermes Agent（04-11 → 05-02），只有 mattpocock/skills 的九连（06-24 → 08-27）更长。**越过 16.5 万**（167,794）。十二个桌面版本（`v1.4.288`–`v1.4.300`），另有三个 Android 预发布版 |
| #2&#8288;（新） | [T3 Code](https://github.com/pingdotgg/t3code) | 93.9k | +5,723 | 已收录 · [profile](agents/t3-code.md) | 12 月 3 日进入跟踪后的**第一个可测增量**，约 7,032/周，没有更早的速度可比，按"覆盖缺口补上"读，和 11-11 的 Orca、ECC 一样。**越过 9.3 万**（93,932）。两个版本（`v0.1.14`、`v0.1.15`），另有 22 个 nightly 构建和一个 Android beta |
| #3&#8288;（↓） | [mattpocock/skills](https://github.com/mattpocock/skills) | 343.2k | +4,779 | 候补（Skills 浪潮） | 按实际时长涨 **17%**（约 5,872/周），但因 T3 Code 插进来掉了一位。对 [Superpowers](agents/superpowers.md) 的领先**正好 8,000**（343,176 对 335,176），上期 6,376。**越过 34 万**。二十个提交，没有发版 |
| #4&#8288;（=） | [ECC](https://github.com/affaan-m/ECC) | 319.8k | +4,089 | 已收录 · [profile](agents/ecc.md) | 第五个可测窗口，按实际时长涨 **12%**（约 5,024/周），11 月 20 日以来没有提交，`v2.2.3`（10 月 1 日）之后没有发版。差 224 到 32 万（319,776） |
| #5&#8288;（↓） | [Superpowers](https://github.com/obra/superpowers) | 335.2k | +3,155 | 已收录 · [profile](agents/superpowers.md) | 按实际时长降 **22%**（约 3,877/周），是 11-25 那次跳涨后的第二次回落，现在比那个窗口的速度低约 40%。11 月 3 日（`v7.0.2`）以来仍没有提交也没有发版。**越过 33.5 万**（335,176） |
| #6&#8288;（↑） | [Graphify](https://github.com/Graphify-Labs/graphify) | 158.8k | +2,249 | 已收录 · [profile](agents/graphify.md) | 第五个可测窗口，按实际时长持平（降 5%），从 #8 升上来。四个版本 `v0.9.126`–`v0.9.129` |
| #7&#8288;（↓） | [anthropics/skills](https://github.com/anthropics/skills) | 206.1k | +2,163 | 候补（Skills 浪潮） | 按实际时长降 **16%**。**越过 20.5 万**（206,094）。一个提交，更新 `claude-api` skill（harness 审计、视觉和 SDK 示例）；没有发版 |
| #8&#8288;（↓） | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 292.5k | +2,006 | 已收录 · [profile](agents/deepseek-harness.md) | 按实际时长降 **22%**，**#8 是它连续在榜 14 个窗口里最低的名次**；最近四期每期都至少掉一位（11-11 是 #2，之后 #4、#6、#7、#8）。一个预发布版 `dsh-v0.2.3-alpha.4` |
| #9&#8288;（↓） | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 72.1k | +1,737 | 已收录 · [profile](agents/cli-anything.md) | 按实际时长降 **50%**，现在比 11-25 的速度低约 64%，追平它的最低名次（10-28 的 #9）。9 月 22 日以来仍没有提交，`v0.4.0`（6 月 25 日）之后没有发版。**越过 7.2 万**（72,085） |
| #10&#8288;（新） | [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 269.5k | +1,478 | 已收录 · [profile](agents/hermes-agent.md) | **离榜三个窗口后回来**，按实际时长持平（涨 6%），这是它第 31 个在榜窗口。12 月 8 日发布 **`v1.0.0`**（"The Olympus Release"），另有 canary 构建。差 533 到 27 万（269,467） |

- 热度适合发现项目，不能单独拿来做选型。
- **窗口长度，以及一处更正。** 上一期周四才跑，这一期照常周三跑，所以窗口偏短：两次抓取相隔约 **5.70 天**（中欧时间 12 月 3 日 16:43 → 12 月 9 日 09:27），上个窗口是 **8.00 天**。下面的比较全部按实际时长；表里放日历 6 天的原始增量，个位数的变化按持平看。**上一期把自己的窗口写成约 7.71 天，这是错的：**它的两次抓取都在 UTC 15:42 前后，实际是 8.00 天，所以那一期按实际时长的比较多算了约 4%。按 8.00 天重算：59 个仓库里 26 个加速、33 个放缓（不是 28 和 31）；前十席持平（涨 0.1%，不是涨 4%）；其余九席降 14%，#10 门槛降 20%（不是 11% 和 17%）；Orca 涨 58% 到约 14,136/周（不是 65%）；Superpowers 降 24%、CLI-Anything 降 28%（不是 21% 和 26%）；[Graphify](agents/graphify.md)（降 11%）和 [Paperclip](agents/paperclip.md)（降 13%）是放缓，不是持平；addyosmani/agent-skills 涨 12%（不是 17%）。[agents 索引](agents/README.md)里那一期的窗口笔记已就地更正。
- **同口径看，整个榜面持平，全靠 Orca。** 两期都有增量的 61 个仓库里，按实际时长 **19 个加速、42 个放缓**（不算 OpenClaw）。前十席约 50,963/周，上期约 45,706（涨 11%），但 T3 Code 是第一次可测；把它换成上期就可测的下一个仓库（[Paperclip](agents/paperclip.md)），前十约 45,702/周，没有变化。这靠的是 Orca：同口径的其余九席约 28,380/周，上期约 31,571（降 10%）。#10 门槛持平（约 1,734 → 约 1,816/周）。
- **[Orca](agents/orca.md) 连续第四个窗口坐 #1**，涨 23% 到约 17,322/周。自 4 月 Hermes Agent 那几个窗口以来，本榜没有仓库跑得比它快。连坐四期追平 Hermes Agent（04-11 → 05-02），只有 mattpocock/skills 的九连（06-24 → 08-27）更长。它发了十二个桌面版本，上期十一个，所以发版节奏仍解释不了这次增长。
- **[T3 Code](agents/t3-code.md) 第一个可测增量就拿到 #2。** 它 12 月 3 日才进入跟踪，所以和 11-11 的 Orca、[ECC](agents/ecc.md)、[claude-mem](agents/claude-mem.md)、[Graphify](agents/graphify.md) 一样，是覆盖缺口补上，不是测得的加速。11 月 27 日收录的其他仓库第一个增量都小得多：[herdr](agents/herdr.md) +850（约 1,044/周，第 17）、[Paseo](agents/paseo.md) +654（第 20）、[oh-my-pi](agents/oh-my-pi.md) +350（第 31）、[QwenPaw](agents/qwenpaw.md) +161（第 39）、[CowAgent](agents/cowagent.md) +86（第 51）、[ZeroClaw](agents/zeroclaw.md) +47（第 59）、[NanoClaw](agents/nanoclaw.md) +32（第 64）。[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 12 月 3 日从 137 星重新开始，本期 +108 到 245（第 47）。
- **三个没有提交的仓库走向不同。** [ECC](agents/ecc.md) 涨 12%（11 月 20 日以来没有提交），[Superpowers](agents/superpowers.md) 降 22%（11 月 3 日以来没有），[CLI-Anything](agents/cli-anything.md) 降 50%（9 月 22 日以来没有）。Superpowers 和 CLI-Anything 现在分别比 11-25 的速度低约 40% 和 64%，两次跳涨都在像尖峰那样回落；三者本图仍找不到原因。
- **席位：infra 四席、skills 四席、agent 两席。** Infra **四席**（#1、#2、#6、#9），**连续第三个窗口**，持平它 11-25 创下的纪录；T3 Code 顶替了 [Paperclip](agents/paperclip.md)（第 11，持平，降 8%）。Skills **四席**（#3、#4、#5、#7），**连续第七个窗口**全是通用集合；addyosmani/agent-skills（第 13，持平，降 9%，没有提交）离榜。Agent **两席**：[DeepSeek Harness](agents/deepseek-harness.md) 在 #8，是它连续在榜 14 个窗口里的最低名次；[Hermes Agent](agents/hermes-agent.md) 回到 #10。
- **长连胜。** Superpowers 和 mattpocock/skills 各延长到连续 29 个窗口，DeepSeek Harness 14，anthropics/skills 7，Orca、ECC、Graphify 各 5（都从 11-11 起）。
- **[Hermes Agent](agents/hermes-agent.md) 到了 1.0。** `v1.0.0`（"The Olympus Release"，12 月 8 日）汇总了 `v0.23.1`–`v0.23.6` 这些补丁版本。发布说明的重点是重新设计的桌面端和网页端（默认启用，登录后 Hermes Cloud 机器会自动出现），以及登录即启动、崩溃后能接回 subagent 的常驻 agent；说明里还写到，远程或 Cloud 上的 agent 现在可以在打开桌面应用的那台电脑上执行命令、编辑文件、操作屏幕，"only when you allow it"（需要你允许）。这个仓库同一期回到榜上，按实际时长持平。
- **模型层：没有编码 agent 的正式版换默认模型，但 Codex 把一部分审批交给了自动审查。**（1）[Codex CLI](agents/codex.md) `rust-v0.175.0`（12 月 9 日）：没有设置 `approvals_reviewer` 时，使用 OpenAI 提供方、有工作区写权限、审批策略是 `on-request` 或 granular 的会话，现在默认用 `auto_review`（PR 65236），它依赖的 `guardian_approval` 功能默认开启。其他会话仍然问你；想让每次审批都由人来看，就设置 `approvals_reviewer = "user"`。打包模型没有变；`rust-v0.174.0`（12 月 4 日）把自动推理摘要设成了终端里的默认。（2）其他被跟踪的编码 agent 的正式版都没有换主默认。[Claude Code](agents/claude-code.md) `v2.1.336`–`v2.1.340` 在 Bedrock、Vertex 和 Foundry 的 `/model` 里加了 Haiku 5.5。[OpenCode](agents/opencode.md) `v2.4.5`–`v2.5.0` 在没有配置默认模型时，让 `opencode run` 用你最近一次会话的模型，这是兜底规则，不是新默认。[Gemini CLI](agents/gemini-cli.md) `v0.72.1` 和 `v0.73.0` 的源码默认仍是 `gemini-2.5-pro`，Gemini API 从 12 月 1 日起把它路由到 `gemini-3.8-flash`。[Pi](agents/pi.md) 窗口内没有发版（`v1.8.0` 在窗口开始前几小时发布）。[Goose](agents/goose.md) `v1.62.0` 只是在 Groq 下线一批模型后，把 Groq 提供方的默认改成 `gpt-oss-120b`。（3）Anthropic、OpenAI、Google 和 xAI 在窗口内都没有发布新的编码模型。**上一期漏记：**Qwen 12 月 3 日在 Hugging Face 发布 **Qwen4-35B-A3B** 开放权重（Apache-2.0，总参数 35B、激活 3B，原生 100 万 token 上下文），比上一期抓取早约 13 小时。（4）接下来：GitHub Copilot 12 月 14 日下线 Claude Fable 5、Claude Haiku 4.5、Gemini 3.8 Flash、Gemini 4 Argon、Grok 4.6 和 Kimi K3，12 月 18 日下线 MAI-Code-1.1-Flash 云端模型；12 月 15 日起，Gemini API 对 `gemini-4-argon` 的请求会路由到 `gemini-4-carbon`。详见[市场事件](market-events.md)。
- **安全：Hermes Agent 一条公告。** [Hermes Agent](agents/hermes-agent.md) 发布 GHSA-rfch-f32v-386j（Medium，12 月 7 日）：用 `--no-enable` 安装的插件，只要自称是某个已启用插件的名字，仍然会被执行，这是对之前一条公告修复不完整。影响 `0.23.3` 及更早版本，`0.23.4` 已修复，所以 `v1.0.0` 不受影响。窗口内其他被跟踪的 agent 没有发布公告。[Flowise](agents/flowise.md) 仍处于归档状态。
- **本次抓取起有八个仓库进入 star 跟踪：** 12 月 3 日收录的八个，[CC Switch](agents/cc-switch.md)（160.1k）、[gstack](agents/gstack.md)（143.0k）、[Understand Anything](agents/understand-anything.md)（95.9k）、[Claude Code Router](agents/claude-code-router.md)（38.5k）、[Paradev](agents/paradev.md)（17.3k）、[cc-haha](agents/cc-haha.md)（15.8k）、[Rakazo](agents/rakazo.md)（11.4k）和 [Nod](agents/nod.md)（7.2k）。它们的第一个增量下期才有。
- **本周没有新 profile；扫描到的最大几个未收录仓库进候补。** 编排和 harness 类：[multica-ai/multica](https://github.com/multica-ai/multica)（59.8k，基于 Apache-2.0 的自定义许可），一块把 issue 派给 Claude Code、Codex 等编码 agent 的团队看板；[code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)（71.4k，混合许可），现在基于 Pi 的多模型 harness；[OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)（15.7k，Apache-2.0），把一队编码 agent 从任务带到合并的 PR；[HKUDS/DeepCode](https://github.com/HKUDS/DeepCode)（16.9k，MIT）；[microsoft/FreeHand](https://github.com/microsoft/FreeHand)（8.8k，MIT，11 月 17 日创建），只有一个工具的极简 harness。另外几个体量大但未收录的：[ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)（41.2k，AGPL-3.0），DeepSeek Harness 的第三方手机客户端；[nexu-io/open-design](https://github.com/nexu-io/open-design)（111.6k，Apache-2.0），设计 agent 工作台；[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)（218.5k，AGPL-3.0），给 agent 用的网页搜索与抓取。[wangzan101/Mika](https://github.com/wangzan101/Mika)（11.1k）、[mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)（10.3k）、[janestreet/agent_skills](https://github.com/janestreet/agent_skills)（17.9k）继续候补。其余大体量结果是单个 skill、代理，或不在范围内。
- 里程碑（按原始整数核对，不看四舍五入后的列）：**mattpocock/skills 34 万**、**Superpowers 33.5 万**、**anthropics/skills 20.5 万**、**Orca 16.5 万**、[TradingAgents](https://github.com/TauricResearch/TradingAgents) **12.5 万**、[Paperclip](agents/paperclip.md) **12 万**、[OpenHands](agents/openhands.md) **9.5 万**，以及按 1k 计的 **T3 Code 9.3 万**、[Ruflo](agents/ruflo.md) **8.3 万**、**CLI-Anything 7.2 万**、两个科研集合 **6 万**、[Open Code Review](agents/open-code-review.md) **5.9 万**、[LangGraph](agents/langgraph.md) **4.6 万**、[Paseo](agents/paseo.md) **2.7 万**。差一点的：[SWE-agent](agents/swe-agent.md) **差 49** 到 2.1 万，T3 Code 差 68 到 9.4 万，[herdr](agents/herdr.md) 差 94 到 5.5 万，[CodeGraph](agents/codegraph.md) 差 104 到 8 万，ECC 差 224 到 32 万。
- [OpenClaw](agents/openclaw.md) 仍是绝对第一，395.9k star（+284，按实际时长持平，降 5%）；已写 profile，但不进增量榜，因为这么大的项目周度增量噪声太大。

<details>
<summary>更多窗口笔记：skills 浪潮占比、OpenClaw，以及前 10 之外还在涨的项目</summary>

- `.claude/skills` 浪潮**占前十中的四席**：#3、#4、#5、#7，连续第七个窗口全是通用集合；上期 addyosmani/agent-skills 补回的那一席又丢了。政策不变：curated 集合作为 Skills Wave 条目跟踪，在 [Agent Skills](comparisons/agent-skills.md) 页比较；框架端通过 [Superpowers](agents/superpowers.md) 和 [ECC](agents/ecc.md) 写 profile。
- 刚好卡在榜外（按实际时长）：[Paperclip](agents/paperclip.md) 120.6k（+1,441）第 11，持平（降 8%），发了 `v2026.1207.0`；[TradingAgents](https://github.com/TauricResearch/TradingAgents) 125.9k（+1,312）第 12，涨 128%，发了 `v1.0.2`；[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 123.6k（+1,291）第 13，持平（降 9%），没有提交；[OpenCode](agents/opencode.md) 231.9k（+1,097）第 14，持平（降 9.9%）；[Open Code Review](agents/open-code-review.md) 59.0k（+1,009）第 15，降 18%；[Pi](agents/pi.md) 126.3k（+899）第 16，降 21%；[herdr](agents/herdr.md) 54.9k（+850）第 17，第一个可测增量；[claude-mem](agents/claude-mem.md) 122.3k（+764）第 18，降 41%，八个版本（`v17.2.1`–`v17.3.1`）；[Ruflo](agents/ruflo.md) 83.6k（+744）第 19，涨 152%，八个版本（`v3.82.1`–`v3.85.1`）；[Paseo](agents/paseo.md) 27.6k（+654）第 20，第一个可测增量。OpenClaw 不进榜，所以这些榜外名次也按同样口径算。
- **两个科研集合都过了 6 万。** academic-research-skills 放缓 11%，scientific-agent-skills 放缓 15%；academic-research-skills 现在领先 125（60,161 对 60,036），上期 92。[AutoGPT](agents/autogpt.md) 涨 118%（+121，第 45），[Trail Code (Graft)](agents/graft.md) 涨 92%（+138，第 41）。[Gemini CLI](agents/gemini-cli.md) 上期跳涨后回落 20%（+256，第 33），[CodeGraph](agents/codegraph.md) 放缓 29%（+409，第 27）。
- 本窗口仍在涨但没进前 10（按增量，日历 6 天的原始口径）：[Paperclip](agents/paperclip.md) 120.6k（+1,441）、[TradingAgents](https://github.com/TauricResearch/TradingAgents) 125.9k（+1,312）、[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 123.6k（+1,291）、[OpenCode](agents/opencode.md) 231.9k（+1,097）、[Open Code Review](agents/open-code-review.md) 59.0k（+1,009）、[Pi](agents/pi.md) 126.3k（+899）、[herdr](agents/herdr.md) 54.9k（+850）、[claude-mem](agents/claude-mem.md) 122.3k（+764）、[Ruflo](agents/ruflo.md) 83.6k（+744）、[Paseo](agents/paseo.md) 27.6k（+654）、[academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 60.2k（+630）、[Claude Code](agents/claude-code.md) 158.6k（+603）、[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 60.0k（+597）、[n8n](agents/n8n.md) 213.6k（+594）、[Codex CLI](agents/codex.md) 137.7k（+487）、[Browser Use](agents/browser-use.md) 123.1k（+431）、[CodeGraph](agents/codegraph.md) 79.9k（+409）、[LiteLLM](agents/litellm.md) 64.8k（+378）、[OpenHands](agents/openhands.md) 95.2k（+375）、[QM](agents/qm.md) 16.6k（+355）、[oh-my-pi](agents/oh-my-pi.md) 40.8k（+350）、[LangGraph](agents/langgraph.md) 46.0k（+265）、[Gemini CLI](agents/gemini-cli.md) 109.8k（+256）、[LangChain](agents/langchain.md) 150.6k（+229）、[Langfuse](agents/langfuse.md) 38.4k（+216）、[Goose](agents/goose.md) 57.5k（+195）、[DeerFlow](agents/deer-flow.md) 86.3k（+194）、[CrewAI](agents/crewai.md) 61.6k（+176）、[QwenPaw](agents/qwenpaw.md) 38.6k（+161）、[mini-swe-agent](agents/mini-swe-agent.md) 10.4k（+153）、[Trail Code (Graft)](agents/graft.md) 11.7k（+138）、[jcode](agents/jcode.md) 22.4k（+135）、[Qwen Code](agents/qwen-code.md) 31.2k（+129）、[Grok Build](agents/grok-build.md) 28.2k（+122）、[AutoGPT](agents/autogpt.md) 188.4k（+121）、[nanobot](agents/nanobot.md) 50.6k（+121）、[Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.2k（+108）、[anthropics/financial-services](https://github.com/anthropics/financial-services) 41.8k（+99）、[Cline](agents/cline.md) 72.1k（+91）、[agentmemory](https://github.com/rohitg00/agentmemory) 30.8k（+86）、[CowAgent](agents/cowagent.md) 48.3k（+86）、[12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.6k（+84）、[LlamaIndex](agents/llamaindex.md) 53.2k（+81）、[OpenHuman](agents/openhuman.md) 43.1k（+78）、[ZCode](agents/zcode.md) 9.1k（+72）、[Omnigent](agents/omnigent.md) 11.7k（+64）、[Aider](agents/aider.md) 50.4k（+60）、[Letta (MemGPT)](agents/memgpt.md) 25.7k（+53）、[ZeroClaw](agents/zeroclaw.md) 33.7k（+47）、[Kimi Code](agents/kimi-code.md) 8.4k（+37）、[SWE-agent](agents/swe-agent.md) 21.0k（+37）、[TrueForge](agents/trueforge.md) 6.7k（+33）、[eve](agents/eve.md) 6.2k（+32）、[NanoClaw](agents/nanoclaw.md) 31.2k（+32）、[OpenHarness](agents/openharness.md) 16.3k（+31）、[Continue](agents/continue.md) 36.6k（+26）、[Open Interpreter](agents/open-interpreter.md) 69.0k（+26）、[CodeWhale](agents/codewhale.md) 41.2k（+23）、[MiMoCode](agents/mimocode.md) 13.8k（+5）、[CoStrict](agents/costrict.md) 4.5k（+4）、[Flowise](agents/flowise.md) 55.6k（+2）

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

- **`.claude/skills` 浪潮占四席，mattpocock/skills 仍领先 Superpowers**（2026-05 起）：curated skill 合集与 skills 框架六个月来一直占据每周热度前 10 的 2 到 6 席，席位数一直在轮换而不是不动：6/10，然后 2/10、3/10、4/10、5/10、3/10，连续四个窗口 4/10，连续两个窗口 5/10（2026-11-11 与 11-18，第一次五席全是通用集合），2026-11-25 是 4/10，2026-12-03 是 5/10，[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 再次离榜后现在是 **4/10**（2026-12-09）：[mattpocock/skills](https://github.com/mattpocock/skills)、[ECC](agents/ecc.md)、[Superpowers](agents/superpowers.md) 和 [anthropics/skills](https://github.com/anthropics/skills)，全是通用集合。mattpocock（343,176）领先 Superpowers（335,176）正好 8,000，所以本图跟踪的最大集合是一个个人目录，正是本图自 6 月以来提示的单人风险；本窗口领先继续扩大（4,779 对 3,155）。ECC（319,776）排第三。本图通过 Superpowers 和 ECC 写框架端的 profile，集合放在 [Agent Skills](comparisons/agent-skills.md) 页比较。
- **两家的模型阶梯每一级都有人了，Google 也有了新的顶端**：[Claude Fable 5.2](agents/claude-fable-5.md)（11 月 9 日）、[GPT-6 Astra](agents/gpt-6-astra.md)（9 月 3 日）和 Google 的 **Gemini 4 Carbon**（10 月 28 日发布，11 月 10 日进入 Gemini API）在顶端；往下是 **Opus 5.5**（9 月 22 日）、中间档 **Sonnet 5.5**（9 月 28 日，Claude Code 的默认）与 **GPT-6.2 Sol**（11 月 17 日，11 月 20 日起是 Codex 的默认，接替 GPT-6.1 Sol），再往下是最低档 **GPT-6 Luna**（9 月 22 日）与 **Claude Haiku 5.5**（10 月 7 日）。**10 月 26 日** OpenAI 又加了 **GPT-6.1 Terra**，可在 Codex 里选用，但没有设为默认。Google 的 **Gemini 4 Argon** 于 **10 月 13 日**开放付费 API，**12 月 1 日**被弃用（12 月 15 日起 API 请求路由到 Carbon），**Gemini 4 Neon**（11 月 18 日）位于 Carbon 与 **Gemini 4 Hydrogen**（11 月 12 日）之间；Meta 于 10 月 12 日发布 **Muse Wonder**。开放权重一侧，**Kimi K3.1 Pro** 的权重最晚 11 月 5 日已公开。见[基准与计费](comparisons/benchmarks-and-billing.md)。
- **产品边界在向上坍缩**：OpenAI 把 Codex 并入 ChatGPT 应用（7 月 9 日），又在 DevDay（9 月 29 日）用可在任何设备上使用的可复用云端环境，把它进一步搬离笔记本——OpenAI 侧的"选哪个 coding agent"继续在变成"你怎么用 ChatGPT"。打包默认模型一个月里换了两次：`rust-v0.153.4`（9 月 4 日）起是 [GPT-6 Astra](agents/gpt-6-astra.md)，`rust-v0.159.1`（9 月 29 日）起是 **GPT-6.1 Sol**，`rust-v0.161.0`（10 月 7 日）把它带到主发布线。`0.162.0`（10 月 8 日）起 TUI 还会跟随服务端的模型默认，所以实际生效的默认不发版也能变；**10 月 14 日** OpenAI 又让 GPT-5.5 从 Codex 与 ChatGPT 下线（限 ChatGPT 账号登录）。"没有被跟踪的编码 agent 在发版里换默认"的连续纪录在 11 月 9 日停在五个窗口，但不是 Codex 换的：[Claude Code](agents/claude-code.md) 把 Fable 默认换成 5.2，[Pi](agents/pi.md) 把 `anthropic` provider 的默认换成 Opus 5.5；Codex 的主默认自 9 月 29 日起一直是 GPT-6.1 Sol，直到 **`rust-v0.171.0`（11 月 20 日）换成 GPT-6.2 Sol**；同一天 [Pi](agents/pi.md) `v1.6.0` 也把它的 OpenAI 系 provider 换了过去。如果你按默认值跑 Codex，仍然请钉死模型 id——同时要知道钉死的模型也可能被下线；这两样产品都不会替你固定住。审批也变了：**`rust-v0.175.0`（12 月 9 日）**起，使用 OpenAI 提供方、有工作区写权限、审批策略是 `on-request` 或 granular 的会话，除非你设置了 `approvals_reviewer`，审批提示会交给自动审查。详见 [Codex](agents/codex.md)。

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