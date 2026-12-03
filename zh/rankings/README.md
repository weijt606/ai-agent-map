# 分类排行

[English](../../rankings/README.md) | [中文](../README.md)

主页的[热门榜](../README.md#近期热门榜)按 **周增量** 排序，看的是势头；这一页的榜单按 **当前 star 总量** 排序，看的是各类别的存量格局。两边对照读：总量高但没进热榜的项目是已站稳的老玩家，总量低但冲上热榜的项目是正在爆发的新势力。

> **最后更新：** 2026-12-03 · **Star 总数：** 来自最近一次追踪抓取 · **排序：** 当前 star 总量，本周增量仅作参考

> **本期"周增量"列的说明：** 下面的数字覆盖 **2026-11-25 → 2026-12-03**：日历 8 天（这一期晚了一天），按抓取时间约 7.71 天，上一期约 7.28 天，所以原始增量会把提速多算约 6%，请按每天实际增量比较。九个仓库本次抓取起进入跟踪，本期没有增量：T3 Code、Paseo、herdr、oh-my-pi、CowAgent、QwenPaw、ZeroClaw、NanoClaw，以及仓库重新公开、star 已清零的 Microsoft Agent Framework。

## 排名趋势

每周热度 Top 10 自开始追踪以来的名次变化——一条折线一个项目，越靠上名次越好，折线中断表示该周掉出榜单：

<p align="center">
  <img src="../../assets/heat-trend-zh.svg" alt="每周热度排行趋势图（bump chart）" width="100%" />
</p>

到目前为止的主线：早期榜单由 Hermes Agent 统治，5 月底起 `.claude/skills` 浪潮接管，6 月中以后前三名几乎完全在 curated skills 合集之间轮换。**这条线在 9 月被掰弯了。** 连续两个窗口（2026-09-17 与 2026-09-24），增量榜前两席都由 coding agent 占住——[Open Code Review](../agents/open-code-review.md) 与 [DeepSeek Harness](../agents/deepseek-harness.md)——这是自 **2026-05-08**、也就是这波浪潮开始之前，第一次出现前二全是 agent。2026-09-30 这一期前二又分开了——DeepSeek Harness 拿到它的第一个 #1，[mattpocock/skills](https://github.com/mattpocock/skills) 排 #2——到 2026-10-07 两者又换了回来，mattpocock 重回 #1。浪潮在 09-30 靠两个 `anthropics/*` 集合升到十席中的五席，10-07 两者都离榜后又降到**三席**；留下的是自 6 月以来一直撑着它的三个通用集合。现在的形态该读成"浪潮持久但收窄"，而不是"在扩散"。同时对单窗口跳增要格外当心，因为本榜自己的记录并不好看——jcode、addyosmani、Codex CLI、K-Dense、TradingAgents、Claude Code、CLI-Anything（10-21）、Superpowers（11-04），以及最近的 Open Code Review（11-18），都在那个让它们看起来像趋势的窗口之后的下一期回落了。Open Code Review 与 anthropics/financial-services 是扛过第二个窗口的反例；但两者随后都一路下滑——Open Code Review 连续三个窗口放缓，financial-services 到第三个窗口已经掉出榜外。2026-10-14 这一期的格局是坐实而不是移动：mattpocock/skills 以它有记录以来最大的 7 天增量（+11,878）守住 #1，DeepSeek Harness 在连续第四次放缓中守住 #2；浪潮随 [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 回榜升到**四席**；尖峰规矩又兑现一次（OpenHuman 在约 12 倍跳增的下一期还回 65%），而作为反例的 Open Code Review 在三次放缓之后重新加速 93%。2026-10-21 这一期是榜首稳、中段乱：mattpocock/skills 连续第三个窗口守住 #1，DeepSeek Harness 守住 #2 并在总 star 上反超 Hermes Agent，[OpenCode](../agents/opencode.md) 随 2.0 发布跳到 #3。再往下，三个仓库的增量是上期的 4.7 到 7.5 倍，却查不到原因（K-Dense、CLI-Anything、Ruflo），让 infra 层自 08-27 以来第一次拿到两席；Open Code Review 还回 76% 离榜——它也没扛住。[Pi](../agents/pi.md) 连续 20 个窗口在榜就此结束，是本榜有史以来结束的最长连续在榜；还在跑的是 Hermes Agent（27，每个窗口都在）、Superpowers 与 mattpocock/skills（各 22）。2026-10-28 全榜明显降温（57 个仓库里 15 个加速、42 个放缓），尖峰规则在上期三个原因查不到的跳涨上全部兑现：K-Dense 还回 68% 离榜，CLI-Anything 与 Ruflo 分别还回 56% 和 52%，但因为门槛也降了而保住席位，就连 OpenCode 那次有据可查的爆发也砍半。mattpocock/skills 放缓 38%，DeepSeek Harness 增量持平而第二次拿下 #1——mattpocock 越过 30 万，但仍落后 Superpowers——TradingAgents 成了新的原因不明的尖峰，排 #3。浪潮保住四席，08-27 以来第一次全是通用集合；还在跑的是 Hermes Agent（28）、Superpowers 与 mattpocock/skills（各 23）。2026-11-04 这一期取代了提前一天跑的 11-03 那一期。按抓取时间，这个窗口约 7.45 天，上个窗口约 6.24 天，换算后榜首一带是稳住，57 个仓库里 21 个加速：DeepSeek Harness 第一次守住 #1，Superpowers 涨 46% 却查不到原因，现在只领先 mattpocock/skills 324，上期的尖峰分了岔，TradingAgents 保住 #4，Gemini CLI 还回 89%。infra 丢掉两席。浪潮保住四席，连续第二个窗口全是通用集合；还在跑的是 Hermes Agent（29）、Superpowers 与 mattpocock/skills（各 24）。2026-11-11 那期，[mattpocock/skills](https://github.com/mattpocock/skills) 提速 45% 重回 #1，总 star 超过 Superpowers；Superpowers 还回 29%，所以它 11-04 的跳增又是一次没能延续的尖峰；TradingAgents 再次放缓并离榜。11-03 进入跟踪的五个仓库里有四个在第一个可测窗口就进了前十（[Orca](../agents/orca.md) #3、[ECC](../agents/ecc.md) #5、[claude-mem](../agents/claude-mem.md) #7、[Graphify](../agents/graphify.md) #8），应读作覆盖缺口在补上，而不是爆发。于是出现了有记录以来最少见的结构：infra 三席（30 个窗口里最多），浪潮五席（第一次全是通用集合），agent 两席（追平最少纪录，05-22）。还在跑的是 Hermes Agent（30）、Superpowers 与 mattpocock/skills（各 25）。2026-11-18 全榜降温（60 个仓库里 23 个加速、37 个放缓），[Orca](../agents/orca.md) 增量持平却拿下 #1，是继 06-02 的 CodeGraph 之后第二个拿到 #1 的 infra 仓库；mattpocock/skills 还回 39%，DeepSeek Harness 降 31% 到 #4，是它进入跟踪以来最低的名次。Hermes Agent 的连续在榜停在 30 个窗口，也就是本榜记录过的每一个窗口；Superpowers 与 mattpocock/skills（各 26）现在是仍在继续的最长连续。Open Code Review 以 866% 的跳增回到 #6，查不到原因，是新的尖峰。结构没变：浪潮五席（全是通用集合），infra 三席，agent 两席。2026-11-25 这期，Orca 守住 #1（涨 38%），是第一个连续两个窗口坐 #1 的 infra 仓库；随着 CLI-Anything 回榜、Paperclip 第一次进前十，infra 以四席创下纪录。Superpowers（涨 76%，到 #2）和 CLI-Anything（涨 763%，到 #3）的跳涨在窗口里都没有提交或发版对应，所以都算尖峰；Open Code Review 还回 48% 但守住 #10。mattpocock/skills（#4）和 DeepSeek Harness（#6）都排到有记录以来最低的名次，addyosmani/agent-skills 的连续在榜停在 10 个窗口。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 27）。结构：infra 四席，浪潮四席（全是通用集合），agent 两席。2026-12-03 Orca 连续第三个窗口坐 #1（涨 65%），是继 10 月的 mattpocock/skills 之后第一个做到的仓库，也是第一个做到的 infra 仓库，而其余九席降温 11%。Superpowers（降 21%，#3）保住约一半涨幅，CLI-Anything（降 26%，#5）保住约 70%，仍然没有提交。mattpocock/skills 回到 #2；DeepSeek Harness 跌到 #7，是它最低的名次，也成了榜上唯一的 agent。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 28）。结构：浪潮五席（全是通用集合）、infra 四席、agent 一席，是本榜记录里最少的。

## Agent 榜

端到端的 agent——拿来直接干活的产品。垂类细分见 [Agent 垂类排行](agent-verticals.md)。

<!-- auto:board:agent -->
| 排名 | 项目 | 垂类 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [OpenClaw](https://github.com/openclaw/openclaw) | 通用助理 | 395.6k | +422 | 已收录 · [profile](../agents/openclaw.md) |
| #2 | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 编程开发 | 290.5k | +3,591 | 已收录 · [profile](../agents/deepseek-harness.md) |
| #3 | [Hermes Agent](https://github.com/nousresearch/hermes-agent) | 通用助理 | 268.0k | +1,949 | 已收录 · [profile](../agents/hermes-agent.md) |
| #4 | [OpenCode](https://github.com/anomalyco/opencode) | 编程开发 | 230.8k | +1,709 | 已收录 · [profile](../agents/opencode.md) |
| #5 | [AutoGPT](https://github.com/significant-gravitas/autogpt) | 通用助理 | 188.3k | +78 | 已收录 · [profile](../agents/autogpt.md) |
| #6 | [Claude Code](https://github.com/anthropics/claude-code) | 编程开发 | 158.0k | +947 | 已收录 · [profile](../agents/claude-code.md) |
| #7 | [Codex CLI](https://github.com/openai/codex) | 编程开发 | 137.2k | +804 | 已收录 · [profile](../agents/codex.md) |
| #8 | [Pi](https://github.com/earendil-works/pi) | 编程开发 | 125.4k | +1,590 | 已收录 · [profile](../agents/pi.md) |
| #9 | [TradingAgents](https://github.com/tauricresearch/tradingagents) | 金融 | 124.6k | +807 | 不收录 |
| #10 | [Browser Use](https://github.com/browser-use/browser-use) | 通用助理 | 122.7k | +638 | 已收录 · [profile](../agents/browser-use.md) |
| #11 | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | 编程开发 | 109.6k | +452 | 已收录 · [profile](../agents/gemini-cli.md) |
| #12 | [OpenHands](https://github.com/openhands/openhands) | 编程开发 | 94.8k | +499 | 已收录 · [profile](../agents/openhands.md) |
| #13 | [DeerFlow](https://github.com/bytedance/deer-flow) | 通用助理 | 86.1k | +306 | 已收录 · [profile](../agents/deer-flow.md) |
| #14 | [Cline](https://github.com/cline/cline) | 编程开发 | 72.0k | +156 | 已收录 · [profile](../agents/cline.md) |
| #15 | [Open Interpreter](https://github.com/openinterpreter/openinterpreter) | 通用助理 | 69.0k | +58 | 已收录 · [profile](../agents/open-interpreter.md) |
| #16 | [Open Code Review](https://github.com/alibaba/open-code-review) | 编程开发 | 58.0k | +1,725 | 已收录 · [profile](../agents/open-code-review.md) |
| #17 | [Goose](https://github.com/aaif-goose/goose) | 通用助理 | 57.3k | +290 | 已收录 · [profile](../agents/goose.md) |
| #18 | [nanobot](https://github.com/hkuds/nanobot) | 通用助理 | 50.5k | +207 | 已收录 · [profile](../agents/nanobot.md) |
| #19 | [Aider](https://github.com/aider-ai/aider) | 编程开发 | 50.3k | +91 | 已收录 · [profile](../agents/aider.md) |
| #20 | [CowAgent](https://github.com/zhayujie/cowagent) | 通用助理 | 48.2k | — | 已收录 · [profile](../agents/cowagent.md) |
| #21 | [OpenHuman](https://github.com/tinyhumansai/openhuman) | 通用助理 | 43.0k | +171 | 已收录 · [profile](../agents/openhuman.md) |
| #22 | [CodeWhale](https://github.com/codewhale-hq/codewhale) | 编程开发 | 41.2k | +3 | 已收录 · [profile](../agents/codewhale.md) |
| #23 | [oh-my-pi](https://github.com/can1357/oh-my-pi) | 编程开发 | 40.4k | — | 已收录 · [profile](../agents/oh-my-pi.md) |
| #24 | [QwenPaw](https://github.com/agentscope-ai/qwenpaw) | 通用助理 | 38.5k | — | 已收录 · [profile](../agents/qwenpaw.md) |
| #25 | [Continue](https://github.com/continuedev/continue) | 编程开发 | 36.6k | +53 | 已收录 · [profile](../agents/continue.md) |
| #26 | [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) | 通用助理 | 33.7k | — | 已收录 · [profile](../agents/zeroclaw.md) |
| #27 | [NanoClaw](https://github.com/nanocoai/nanoclaw) | 通用助理 | 31.2k | — | 已收录 · [profile](../agents/nanoclaw.md) |
| #28 | [Qwen Code](https://github.com/qwenlm/qwen-code) | 编程开发 | 31.1k | +170 | 已收录 · [profile](../agents/qwen-code.md) |
| #29 | [Grok Build](https://github.com/xai-org/grok-build) | 编程开发 | 28.1k | +240 | 已收录 · [profile](../agents/grok-build.md) |
| #30 | [jcode](https://github.com/1jehuang/jcode) | 编程开发 | 22.3k | +241 | 已收录 · [profile](../agents/jcode.md) |
| #31 | [SWE-agent](https://github.com/swe-agent/swe-agent) | 编程开发 | 20.9k | +44 | 已收录 · [profile](../agents/swe-agent.md) |
| #32 | [OpenHarness](https://github.com/hkuds/openharness) | 编程开发 | 16.3k | +33 | 已收录 · [profile](../agents/openharness.md) |
| #33 | [QM](https://github.com/yc-software/qm) | 通用助理 | 16.2k | +413 | 已收录 · [profile](../agents/qm.md) |
| #34 | [MiMoCode](https://github.com/xiaomimimo/mimo-code) | 编程开发 | 13.8k | +7 | 已收录 · [profile](../agents/mimocode.md) |
| #35 | [Omnigent](https://github.com/omnigent-ai/omnigent) | 编程开发 | 11.7k | +112 | 已收录 · [profile](../agents/omnigent.md) |
| #36 | [mini-swe-agent](https://github.com/swe-agent/mini-swe-agent) | 编程开发 | 10.3k | +217 | 已收录 · [profile](../agents/mini-swe-agent.md) |
| #37 | [ZCode](https://github.com/zai-org/zcode) | 编程开发 | 9.0k | +129 | 已收录 · [profile](../agents/zcode.md) |
| #38 | [Kimi Code](https://github.com/moonshotai/kimi-code) | 编程开发 | 8.4k | +56 | 已收录 · [profile](../agents/kimi-code.md) |
| #39 | [CoStrict](https://github.com/zgsm-ai/costrict) | 编程开发 | 4.5k | +0 | 已收录 · [profile](../agents/costrict.md) |
<!-- /auto:board:agent -->

## Agent 基础设施榜

agent 之下的那一层——框架、编排、记忆与上下文、网关和工作流引擎。它们不是"指着任务就能跑"的 agent，而是 agent 开发者用来搭建系统的底座。

<!-- auto:board:infra -->
| 排名 | 项目 | 分组 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [n8n](https://github.com/n8n-io/n8n) | 工作流 | 213.0k | +900 | 已收录 · [profile](../agents/n8n.md) |
| #2 | [Graphify](https://github.com/graphify-labs/graphify) | 记忆与上下文 | 156.6k | +3,325 | 已收录 · [profile](../agents/graphify.md) |
| #3 | [Orca](https://github.com/stablyai/orca) | 编排 | 153.7k | +16,155 | 已收录 · [profile](../agents/orca.md) |
| #4 | [LangChain](https://github.com/langchain-ai/langchain) | 框架 | 150.3k | +367 | 已收录 · [profile](../agents/langchain.md) |
| #5 | [claude-mem](https://github.com/thedotmack/claude-mem) | 记忆与上下文 | 121.5k | +1,830 | 已收录 · [profile](../agents/claude-mem.md) |
| #6 | [Paperclip](https://github.com/paperclipai/paperclip) | 编排 | 119.2k | +2,193 | 已收录 · [profile](../agents/paperclip.md) |
| #7 | [T3 Code](https://github.com/pingdotgg/t3code) | 编排 | 88.2k | — | 已收录 · [profile](../agents/t3-code.md) |
| #8 | [Ruflo](https://github.com/ruvnet/ruflo) | 编排 | 82.8k | +414 | 已收录 · [profile](../agents/ruflo.md) |
| #9 | [CodeGraph](https://github.com/colbymchenry/codegraph) | 记忆与上下文 | 79.5k | +812 | 已收录 · [profile](../agents/codegraph.md) |
| #10 | [CLI-Anything](https://github.com/hkuds/cli-anything) | 网关与执行 | 70.3k | +4,883 | 已收录 · [profile](../agents/cli-anything.md) |
| #11 | [LiteLLM](https://github.com/berriai/litellm) | 网关与执行 | 64.4k | +523 | 已收录 · [profile](../agents/litellm.md) |
| #12 | [CrewAI](https://github.com/crewaiinc/crewai) | 框架 | 61.5k | +217 | 已收录 · [profile](../agents/crewai.md) |
| #13 | [Flowise](https://github.com/flowiseai/flowise) | 工作流 | 55.6k | +15 | 已收录 · [profile](../agents/flowise.md) |
| #14 | [herdr](https://github.com/herdrdev/herdr) | 编排 | 54.1k | — | 已收录 · [profile](../agents/herdr.md) |
| #15 | [LlamaIndex](https://github.com/run-llama/llama_index) | 框架 | 53.1k | +121 | 已收录 · [profile](../agents/llamaindex.md) |
| #16 | [LangGraph](https://github.com/langchain-ai/langgraph) | 编排 | 45.8k | +360 | 已收录 · [profile](../agents/langgraph.md) |
| #17 | [Langfuse](https://github.com/langfuse/langfuse) | 观测与评估 | 38.2k | +332 | 已收录 · [profile](../agents/langfuse.md) |
| #18 | [agentmemory](https://github.com/rohitg00/agentmemory) | 记忆与上下文 | 30.8k | +168 | 候补 |
| #19 | [Paseo](https://github.com/getpaseo/paseo) | 编排 | 26.9k | — | 已收录 · [profile](../agents/paseo.md) |
| #20 | [Letta (MemGPT)](https://github.com/letta-ai/letta) | 记忆与上下文 | 25.6k | +91 | 已收录 · [profile](../agents/memgpt.md) |
| #21 | [Trail Code (Graft)](https://github.com/trailhq/trail-code) | 记忆与上下文 | 11.6k | +101 | 已收录 · [profile](../agents/graft.md) |
| #22 | [TrueForge](https://github.com/truefoundry/trueforge) | 框架 | 6.7k | +41 | 已收录 · [profile](../agents/trueforge.md) |
| #23 | [eve](https://github.com/vercel/eve) | 框架 | 6.2k | +122 | 已收录 · [profile](../agents/eve.md) |
| #24 | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 框架 | 0.1k | — | 已收录 · [profile](../agents/microsoft-agent-framework.md) |
<!-- /auto:board:infra -->

## Skill 榜

skill 合集、skill 框架和 agent 方法论——内容资产而非 agent 表面。多数作为候补跟踪；框架那一端通过 [Superpowers](../agents/superpowers.md) 的 profile 覆盖。方向细分见 [Skill 垂类排行](skill-verticals.md)。

<!-- auto:board:skill -->
| 排名 | 项目 | 方向 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [mattpocock/skills](https://github.com/mattpocock/skills) | 通用技能集 | 338.4k | +5,716 | 候补 |
| #2 | [Superpowers](https://github.com/obra/superpowers) | 通用技能集 | 332.0k | +5,654 | 已收录 · [profile](../agents/superpowers.md) |
| #3 | [ECC](https://github.com/affaan-m/ecc) | 通用技能集 | 315.7k | +5,141 | 已收录 · [profile](../agents/ecc.md) |
| #4 | [anthropics/skills](https://github.com/anthropics/skills) | 通用技能集 | 203.9k | +3,596 | 候补 |
| #5 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 通用技能集 | 122.3k | +1,982 | 候补 |
| #6 | [academic-research-skills](https://github.com/imbad0202/academic-research-skills) | 学术科研 | 59.5k | +991 | 候补 |
| #7 | [scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) | 学术科研 | 59.4k | +989 | 候补 |
| #8 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | 金融 | 41.7k | +146 | 不收录 |
| #9 | [12-factor-agents](https://github.com/humanlayer/12-factor-agents) | 方法论 | 27.5k | +119 | 不收录 |
<!-- /auto:board:skill -->

## 垂类排行

- [Agent 垂类排行](agent-verticals.md)——编程开发、通用助理、金融
- [Skill 垂类排行](skill-verticals.md)——通用技能集、学术科研、金融、方法论

本页表格和趋势图由 `scripts/render-rankings.py` 与 `scripts/render-trend.py` 在每次发布时自动重新生成——标记块内的表格不要手工编辑。
