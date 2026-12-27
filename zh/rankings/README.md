# 分类排行

[English](../../rankings/README.md) | [中文](../README.md)

主页的[热门榜](../README.md#近期热门榜)按 **周增量** 排序，看的是势头；这一页的榜单按 **当前 star 总量** 排序，看的是各类别的存量格局。两边对照读：总量高但没进热榜的项目是已站稳的老玩家，总量低但冲上热榜的项目是正在爆发的新势力。

> **最后更新：** 2026-12-23 · **Star 总数：** 来自最近一次追踪抓取 · **排序：** 当前 star 总量，本周增量仅作参考

> **本期"周增量"列的说明：** 下面的数字覆盖 **2026-12-16 → 2026-12-23**：日历 7 天，按抓取时间约 6.84 天，上一期 7.31 天，所以和上期比，原始增量会把速度少算约 6%，请按每天实际增量比较。

## 排名趋势

每周热度 Top 10 最近 12 个窗口的名次变化：一条折线一个项目，越靠上名次越好，折线中断表示该周掉出榜单。4 月以来的完整记录见 [history.json](../../scripts/history.json)：

<p align="center">
  <img src="../../assets/heat-trend-zh.svg" alt="每周热度排行趋势图（bump chart）" width="100%" />
</p>

到目前为止的主线：早期榜单由 Hermes Agent 统治，5 月底起 `.claude/skills` 浪潮接管，6 月中以后前三名几乎完全在 curated skills 合集之间轮换。**这条线在 9 月被掰弯了。** 连续两个窗口（2026-09-17 与 2026-09-24），增量榜前两席都由 coding agent 占住——[Open Code Review](../agents/open-code-review.md) 与 [DeepSeek Harness](../agents/deepseek-harness.md)——这是自 **2026-05-08**、也就是这波浪潮开始之前，第一次出现前二全是 agent。2026-09-30 这一期前二又分开了——DeepSeek Harness 拿到它的第一个 #1，[mattpocock/skills](https://github.com/mattpocock/skills) 排 #2——到 2026-10-07 两者又换了回来，mattpocock 重回 #1。浪潮在 09-30 靠两个 `anthropics/*` 集合升到十席中的五席，10-07 两者都离榜后又降到**三席**；留下的是自 6 月以来一直撑着它的三个通用集合。现在的形态该读成"浪潮持久但收窄"，而不是"在扩散"。同时对单窗口跳增要格外当心，因为本榜自己的记录并不好看——jcode、addyosmani、Codex CLI、K-Dense、TradingAgents、Claude Code、CLI-Anything（10-21）、Superpowers（11-04），以及最近的 Open Code Review（11-18），都在那个让它们看起来像趋势的窗口之后的下一期回落了。Open Code Review 与 anthropics/financial-services 是扛过第二个窗口的反例；但两者随后都一路下滑——Open Code Review 连续三个窗口放缓，financial-services 到第三个窗口已经掉出榜外。2026-10-14 这一期的格局是坐实而不是移动：mattpocock/skills 以它有记录以来最大的 7 天增量（+11,878）守住 #1，DeepSeek Harness 在连续第四次放缓中守住 #2；浪潮随 [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 回榜升到**四席**；尖峰规矩又兑现一次（OpenHuman 在约 12 倍跳增的下一期还回 65%），而作为反例的 Open Code Review 在三次放缓之后重新加速 93%。2026-10-21 这一期是榜首稳、中段乱：mattpocock/skills 连续第三个窗口守住 #1，DeepSeek Harness 守住 #2 并在总 star 上反超 Hermes Agent，[OpenCode](../agents/opencode.md) 随 2.0 发布跳到 #3。再往下，三个仓库的增量是上期的 4.7 到 7.5 倍，却查不到原因（K-Dense、CLI-Anything、Ruflo），让 infra 层自 08-27 以来第一次拿到两席；Open Code Review 还回 76% 离榜——它也没扛住。[Pi](../agents/pi.md) 连续 20 个窗口在榜就此结束，是本榜有史以来结束的最长连续在榜；还在跑的是 Hermes Agent（27，每个窗口都在）、Superpowers 与 mattpocock/skills（各 22）。2026-10-28 全榜明显降温（57 个仓库里 15 个加速、42 个放缓），尖峰规则在上期三个原因查不到的跳涨上全部兑现：K-Dense 还回 68% 离榜，CLI-Anything 与 Ruflo 分别还回 56% 和 52%，但因为门槛也降了而保住席位，就连 OpenCode 那次有据可查的爆发也砍半。mattpocock/skills 放缓 38%，DeepSeek Harness 增量持平而第二次拿下 #1——mattpocock 越过 30 万，但仍落后 Superpowers——TradingAgents 成了新的原因不明的尖峰，排 #3。浪潮保住四席，08-27 以来第一次全是通用集合；还在跑的是 Hermes Agent（28）、Superpowers 与 mattpocock/skills（各 23）。2026-11-04 这一期取代了提前一天跑的 11-03 那一期。按抓取时间，这个窗口约 7.45 天，上个窗口约 6.24 天，换算后榜首一带是稳住，57 个仓库里 21 个加速：DeepSeek Harness 第一次守住 #1，Superpowers 涨 46% 却查不到原因，现在只领先 mattpocock/skills 324，上期的尖峰分了岔，TradingAgents 保住 #4，Gemini CLI 还回 89%。infra 丢掉两席。浪潮保住四席，连续第二个窗口全是通用集合；还在跑的是 Hermes Agent（29）、Superpowers 与 mattpocock/skills（各 24）。2026-11-11 那期，[mattpocock/skills](https://github.com/mattpocock/skills) 提速 45% 重回 #1，总 star 超过 Superpowers；Superpowers 还回 29%，所以它 11-04 的跳增又是一次没能延续的尖峰；TradingAgents 再次放缓并离榜。11-03 进入跟踪的五个仓库里有四个在第一个可测窗口就进了前十（[Orca](../agents/orca.md) #3、[ECC](../agents/ecc.md) #5、[claude-mem](../agents/claude-mem.md) #7、[Graphify](../agents/graphify.md) #8），应读作覆盖缺口在补上，而不是爆发。于是出现了有记录以来最少见的结构：infra 三席（30 个窗口里最多），浪潮五席（第一次全是通用集合），agent 两席（追平最少纪录，05-22）。还在跑的是 Hermes Agent（30）、Superpowers 与 mattpocock/skills（各 25）。2026-11-18 全榜降温（60 个仓库里 23 个加速、37 个放缓），[Orca](../agents/orca.md) 增量持平却拿下 #1，是继 06-02 的 CodeGraph 之后第二个拿到 #1 的 infra 仓库；mattpocock/skills 还回 39%，DeepSeek Harness 降 31% 到 #4，是它进入跟踪以来最低的名次。Hermes Agent 的连续在榜停在 30 个窗口，也就是本榜记录过的每一个窗口；Superpowers 与 mattpocock/skills（各 26）现在是仍在继续的最长连续。Open Code Review 以 866% 的跳增回到 #6，查不到原因，是新的尖峰。结构没变：浪潮五席（全是通用集合），infra 三席，agent 两席。2026-11-25 这期，Orca 守住 #1（涨 38%），是第一个连续两个窗口坐 #1 的 infra 仓库；随着 CLI-Anything 回榜、Paperclip 第一次进前十，infra 以四席创下纪录。Superpowers（涨 76%，到 #2）和 CLI-Anything（涨 763%，到 #3）的跳涨在窗口里都没有提交或发版对应，所以都算尖峰；Open Code Review 还回 48% 但守住 #10。mattpocock/skills（#4）和 DeepSeek Harness（#6）都排到有记录以来最低的名次，addyosmani/agent-skills 的连续在榜停在 10 个窗口。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 27）。结构：infra 四席，浪潮四席（全是通用集合），agent 两席。2026-12-03 Orca 连续第三个窗口坐 #1（涨 58%），是继 10 月的 mattpocock/skills 之后第一个做到的仓库，也是第一个做到的 infra 仓库，而其余九席降温 14%。Superpowers（降 24%，#3）和 CLI-Anything（降 28%，#5）还回了一部分涨幅，仍然没有提交。（2026-12-09 更正：这几个数字原先按 7.71 天窗口算，两次抓取实际相隔 8.00 天。）mattpocock/skills 回到 #2；DeepSeek Harness 跌到 #7，是它最低的名次，也成了榜上唯一的 agent。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 28）。结构：浪潮五席（全是通用集合）、infra 四席、agent 一席，是本榜记录里最少的。2026-12-09 这期窗口只有 5.70 天，Orca 连续第四个窗口坐 #1（涨 23%，约 17,322/周，是它迄今最快的速度），追平 Hermes Agent 的四连；只有 mattpocock/skills 的九连更长。同口径前十席持平，其余九席降 10%。[T3 Code](../agents/t3-code.md) 第一个可测增量就拿到 #2，又是一次覆盖缺口补上。尖峰规律继续兑现：Superpowers（降 22%，#5）和 CLI-Anything（降 50%，#9）现在分别比 11-25 的速度低约 40% 和 64%，ECC 则涨 12%，三者都没有提交。DeepSeek Harness 跌到 #8，是它最低的名次；Hermes Agent 回到 #10，增速持平，同一个窗口发布了 1.0。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 29）。结构：infra 四席（连续第三个窗口持平纪录）、浪潮四席（全是通用集合）、agent 两席。2026-12-16 这期窗口约 7.31 天，上榜的还是上期那十个仓库，同口径快了 9%。Orca 连续第五个窗口坐 #1（涨 13%，约 19,551/周，是它迄今最快的速度），超过 Hermes Agent 的四连；只有 mattpocock/skills 的九连更长。[T3 Code](../agents/t3-code.md) 在第二个可测窗口守住 #2（涨 18%），越过 10 万。榜上两个 agent 都加速了：Hermes Agent 发布 1.0 后涨 109%（#10 → #5），DeepSeek Harness 10 月以来第一次加速（涨 34%，#8 → #7）；ECC 降 23%，CLI-Anything 放缓到 #10，是它最低的名次。仍在继续的最长连续是 Superpowers 与 mattpocock/skills（各 30）。结构：infra 四席（连续第四个窗口）、浪潮四席（全是通用集合，连续第八个窗口）、agent 两席。2026-12-23 这一期按 6.84 天算：Orca 连续第六个窗口坐 #1，持平在约 18,994/周，越过 20 万。前十席同口径持平（降 5%），全体则在降温（79 个仓库里 33 个加速）。mattpocock/skills 加速 17%，[T3 Code](../agents/t3-code.md) 放缓 17%，#2 和 #3 只差约 110/周。Hermes Agent 降速 41%，1.0 之后的跳涨还回去一大半（#5 → #9），又是一个没站住的单窗口跳涨；[OpenCode](../agents/opencode.md) 以 #10 回榜（涨 33%），是 11-04 之后第一次，CLI-Anything 离榜。在跑的最长连续在榜是 Superpowers 与 mattpocock/skills（各 31）。构成：浪潮四席（全是通用集合，连续第九个窗口），infra 在连续四期四席之后降到三席，agent 三席，是 11-04 以来最多。

## Agent 榜

端到端的 agent——拿来直接干活的产品。垂类细分见 [Agent 垂类排行](agent-verticals.md)。

<!-- auto:board:agent -->
| 排名 | 项目 | 垂类 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [OpenClaw](https://github.com/openclaw/openclaw) | 通用助理 | 396.7k | +353 | 已收录 · [profile](../agents/openclaw.md) |
| #2 | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 编程开发 | 299.1k | +3,119 | 已收录 · [profile](../agents/deepseek-harness.md) |
| #3 | [Hermes Agent](https://github.com/nousresearch/hermes-agent) | 通用助理 | 275.6k | +2,184 | 已收录 · [profile](../agents/hermes-agent.md) |
| #4 | [OpenCode](https://github.com/anomalyco/opencode) | 编程开发 | 235.5k | +1,978 | 已收录 · [profile](../agents/opencode.md) |
| #5 | [AutoGPT](https://github.com/significant-gravitas/autogpt) | 通用助理 | 188.7k | +145 | 已收录 · [profile](../agents/autogpt.md) |
| #6 | [Claude Code](https://github.com/anthropics/claude-code) | 编程开发 | 160.2k | +734 | 已收录 · [profile](../agents/claude-code.md) |
| #7 | [Codex CLI](https://github.com/openai/codex) | 编程开发 | 139.8k | +987 | 已收录 · [profile](../agents/codex.md) |
| #8 | [Pi](https://github.com/earendil-works/pi) | 编程开发 | 128.8k | +1,393 | 已收录 · [profile](../agents/pi.md) |
| #9 | [TradingAgents](https://github.com/tauricresearch/tradingagents) | 金融 | 127.1k | +661 | 不收录 |
| #10 | [Browser Use](https://github.com/browser-use/browser-use) | 通用助理 | 124.2k | +503 | 已收录 · [profile](../agents/browser-use.md) |
| #11 | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | 编程开发 | 110.2k | +168 | 已收录 · [profile](../agents/gemini-cli.md) |
| #12 | [OpenHands](https://github.com/openhands/openhands) | 编程开发 | 96.2k | +500 | 已收录 · [profile](../agents/openhands.md) |
| #13 | [DeerFlow](https://github.com/bytedance/deer-flow) | 通用助理 | 86.7k | +203 | 已收录 · [profile](../agents/deer-flow.md) |
| #14 | [Cline](https://github.com/cline/cline) | 编程开发 | 72.3k | +106 | 已收录 · [profile](../agents/cline.md) |
| #15 | [Open Interpreter](https://github.com/openinterpreter/openinterpreter) | 通用助理 | 69.1k | +32 | 已收录 · [profile](../agents/open-interpreter.md) |
| #16 | [Open Code Review](https://github.com/alibaba/open-code-review) | 编程开发 | 60.2k | +692 | 已收录 · [profile](../agents/open-code-review.md) |
| #17 | [Goose](https://github.com/aaif-goose/goose) | 通用助理 | 58.1k | +355 | 已收录 · [profile](../agents/goose.md) |
| #18 | [nanobot](https://github.com/hkuds/nanobot) | 通用助理 | 50.9k | +154 | 已收录 · [profile](../agents/nanobot.md) |
| #19 | [Aider](https://github.com/aider-ai/aider) | 编程开发 | 50.6k | +88 | 已收录 · [profile](../agents/aider.md) |
| #20 | [CowAgent](https://github.com/zhayujie/cowagent) | 通用助理 | 48.5k | +103 | 已收录 · [profile](../agents/cowagent.md) |
| #21 | [OpenHuman](https://github.com/tinyhumansai/openhuman) | 通用助理 | 43.3k | +103 | 已收录 · [profile](../agents/openhuman.md) |
| #22 | [oh-my-pi](https://github.com/can1357/oh-my-pi) | 编程开发 | 41.8k | +593 | 已收录 · [profile](../agents/oh-my-pi.md) |
| #23 | [CodeWhale](https://github.com/codewhale-hq/codewhale) | 编程开发 | 41.3k | +38 | 已收录 · [profile](../agents/codewhale.md) |
| #24 | [QwenPaw](https://github.com/agentscope-ai/qwenpaw) | 通用助理 | 38.7k | +269 | 已收录 · [profile](../agents/qwenpaw.md) |
| #25 | [Continue](https://github.com/continuedev/continue) | 编程开发 | 36.7k | +33 | 已收录 · [profile](../agents/continue.md) |
| #26 | [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) | 通用助理 | 33.9k | +98 | 已收录 · [profile](../agents/zeroclaw.md) |
| #27 | [Qwen Code](https://github.com/qwenlm/qwen-code) | 编程开发 | 31.5k | +131 | 已收录 · [profile](../agents/qwen-code.md) |
| #28 | [NanoClaw](https://github.com/nanocoai/nanoclaw) | 通用助理 | 31.3k | +46 | 已收录 · [profile](../agents/nanoclaw.md) |
| #29 | [Grok Build](https://github.com/xai-org/grok-build) | 编程开发 | 28.4k | +78 | 已收录 · [profile](../agents/grok-build.md) |
| #30 | [jcode](https://github.com/1jehuang/jcode) | 编程开发 | 23.9k | +1,216 | 已收录 · [profile](../agents/jcode.md) |
| #31 | [SWE-agent](https://github.com/swe-agent/swe-agent) | 编程开发 | 21.0k | +25 | 已收录 · [profile](../agents/swe-agent.md) |
| #32 | [QM](https://github.com/yc-software/qm) | 通用助理 | 16.7k | +52 | 已收录 · [profile](../agents/qm.md) |
| #33 | [OpenHarness](https://github.com/hkuds/openharness) | 编程开发 | 16.3k | +13 | 已收录 · [profile](../agents/openharness.md) |
| #34 | [cc-haha](https://github.com/nanmicoder/cc-haha) | 编程开发 | 15.9k | +57 | 已收录 · [profile](../agents/cc-haha.md) |
| #35 | [MiMoCode](https://github.com/xiaomimimo/mimo-code) | 编程开发 | 13.8k | -5 | 已收录 · [profile](../agents/mimocode.md) |
| #36 | [Rakazo](https://github.com/elie222/rakazo) | 通用助理 | 12.5k | +494 | 已收录 · [profile](../agents/rakazo.md) |
| #37 | [Omnigent](https://github.com/omnigent-ai/omnigent) | 编程开发 | 11.9k | +90 | 已收录 · [profile](../agents/omnigent.md) |
| #38 | [mini-swe-agent](https://github.com/swe-agent/mini-swe-agent) | 编程开发 | 10.8k | +197 | 已收录 · [profile](../agents/mini-swe-agent.md) |
| #39 | [ZCode](https://github.com/zai-org/zcode) | 编程开发 | 9.3k | +60 | 已收录 · [profile](../agents/zcode.md) |
| #40 | [Kimi Code](https://github.com/moonshotai/kimi-code) | 编程开发 | 8.5k | +29 | 已收录 · [profile](../agents/kimi-code.md) |
| #41 | [Nod](https://github.com/n8n-io/nod) | 通用助理 | 7.9k | +318 | 已收录 · [profile](../agents/nod.md) |
| #42 | [CoStrict](https://github.com/zgsm-ai/costrict) | 编程开发 | 4.5k | +3 | 已收录 · [profile](../agents/costrict.md) |
<!-- /auto:board:agent -->

## Agent 基础设施榜

agent 之下的那一层——框架、编排、记忆与上下文、网关和工作流引擎。它们不是"指着任务就能跑"的 agent，而是 agent 开发者用来搭建系统的底座。

<!-- auto:board:infra -->
| 排名 | 项目 | 分组 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [n8n](https://github.com/n8n-io/n8n) | 工作流 | 215.0k | +700 | 已收录 · [profile](../agents/n8n.md) |
| #2 | [Orca](https://github.com/stablyai/orca) | 编排 | 206.8k | +18,559 | 已收录 · [profile](../agents/orca.md) |
| #3 | [Graphify](https://github.com/graphify-labs/graphify) | 记忆与上下文 | 164.2k | +2,563 | 已收录 · [profile](../agents/graphify.md) |
| #4 | [CC Switch](https://github.com/farion1231/cc-switch) | 网关与执行 | 163.4k | +1,620 | 已收录 · [profile](../agents/cc-switch.md) |
| #5 | [LangChain](https://github.com/langchain-ai/langchain) | 框架 | 151.1k | +259 | 已收录 · [profile](../agents/langchain.md) |
| #6 | [claude-mem](https://github.com/thedotmack/claude-mem) | 记忆与上下文 | 123.9k | +812 | 已收录 · [profile](../agents/claude-mem.md) |
| #7 | [Paperclip](https://github.com/paperclipai/paperclip) | 编排 | 123.9k | +1,525 | 已收录 · [profile](../agents/paperclip.md) |
| #8 | [T3 Code](https://github.com/pingdotgg/t3code) | 编排 | 109.3k | +6,720 | 已收录 · [profile](../agents/t3-code.md) |
| #9 | [Understand Anything](https://github.com/knowifylab/understand-anything) | 记忆与上下文 | 97.4k | +798 | 已收录 · [profile](../agents/understand-anything.md) |
| #10 | [Ruflo](https://github.com/ruvnet/ruflo) | 编排 | 85.0k | +546 | 已收录 · [profile](../agents/ruflo.md) |
| #11 | [CodeGraph](https://github.com/colbymchenry/codegraph) | 记忆与上下文 | 80.9k | +638 | 已收录 · [profile](../agents/codegraph.md) |
| #12 | [CLI-Anything](https://github.com/hkuds/cli-anything) | 网关与执行 | 75.5k | +1,378 | 已收录 · [profile](../agents/cli-anything.md) |
| #13 | [LiteLLM](https://github.com/berriai/litellm) | 网关与执行 | 65.6k | +440 | 已收录 · [profile](../agents/litellm.md) |
| #14 | [CrewAI](https://github.com/crewaiinc/crewai) | 框架 | 62.2k | +218 | 已收录 · [profile](../agents/crewai.md) |
| #15 | [herdr](https://github.com/herdrdev/herdr) | 编排 | 56.2k | +613 | 已收录 · [profile](../agents/herdr.md) |
| #16 | [Flowise](https://github.com/flowiseai/flowise) | 工作流 | 55.6k | +4 | 已收录 · [profile](../agents/flowise.md) |
| #17 | [LlamaIndex](https://github.com/run-llama/llama_index) | 框架 | 53.4k | +103 | 已收录 · [profile](../agents/llamaindex.md) |
| #18 | [LangGraph](https://github.com/langchain-ai/langgraph) | 编排 | 46.7k | +300 | 已收录 · [profile](../agents/langgraph.md) |
| #19 | [Langfuse](https://github.com/langfuse/langfuse) | 观测与评估 | 39.0k | +270 | 已收录 · [profile](../agents/langfuse.md) |
| #20 | [Claude Code Router](https://github.com/musistudio/claude-code-router) | 网关与执行 | 38.7k | +76 | 已收录 · [profile](../agents/claude-code-router.md) |
| #21 | [agentmemory](https://github.com/rohitg00/agentmemory) | 记忆与上下文 | 31.1k | +108 | 候补 |
| #22 | [Paseo](https://github.com/getpaseo/paseo) | 编排 | 28.7k | +488 | 已收录 · [profile](../agents/paseo.md) |
| #23 | [Letta (MemGPT)](https://github.com/letta-ai/letta) | 记忆与上下文 | 25.8k | +62 | 已收录 · [profile](../agents/memgpt.md) |
| #24 | [Paradev](https://github.com/paradevai/paradev) | 编排 | 17.7k | +184 | 已收录 · [profile](../agents/paradev.md) |
| #25 | [Trail Code (Graft)](https://github.com/trailhq/trail-code) | 记忆与上下文 | 11.9k | +57 | 已收录 · [profile](../agents/graft.md) |
| #26 | [TrueForge](https://github.com/truefoundry/trueforge) | 框架 | 7.4k | +400 | 已收录 · [profile](../agents/trueforge.md) |
| #27 | [eve](https://github.com/vercel/eve) | 框架 | 6.3k | +37 | 已收录 · [profile](../agents/eve.md) |
| #28 | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 框架 | 0.5k | +83 | 已收录 · [profile](../agents/microsoft-agent-framework.md) |
<!-- /auto:board:infra -->

## Skill 榜

skill 合集、skill 框架和 agent 方法论——内容资产而非 agent 表面。多数作为候补跟踪；框架那一端通过 [Superpowers](../agents/superpowers.md) 的 profile 覆盖。方向细分见 [Skill 垂类排行](skill-verticals.md)。

<!-- auto:board:skill -->
| 排名 | 项目 | 方向 | Stars | 本周增量 | 状态 |
| --- | --- | --- | --- | --- | --- |
| #1 | [mattpocock/skills](https://github.com/mattpocock/skills) | 通用技能集 | 355.8k | +6,612 | 候补 |
| #2 | [Superpowers](https://github.com/obra/superpowers) | 通用技能集 | 342.6k | +3,597 | 已收录 · [profile](../agents/superpowers.md) |
| #3 | [ECC](https://github.com/affaan-m/ecc) | 通用技能集 | 327.2k | +3,371 | 已收录 · [profile](../agents/ecc.md) |
| #4 | [anthropics/skills](https://github.com/anthropics/skills) | 通用技能集 | 211.1k | +2,485 | 候补 |
| #5 | [gstack](https://github.com/garrytan/gstack) | 通用技能集 | 145.5k | +1,181 | 已收录 · [profile](../agents/gstack.md) |
| #6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 通用技能集 | 126.4k | +1,149 | 候补 |
| #7 | [academic-research-skills](https://github.com/imbad0202/academic-research-skills) | 学术科研 | 61.6k | +633 | 候补 |
| #8 | [scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) | 学术科研 | 61.5k | +750 | 候补 |
| #9 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | 金融 | 42.2k | +269 | 不收录 |
| #10 | [12-factor-agents](https://github.com/humanlayer/12-factor-agents) | 方法论 | 27.8k | +63 | 不收录 |
<!-- /auto:board:skill -->

## 垂类排行

- [Agent 垂类排行](agent-verticals.md)——编程开发、通用助理、金融
- [Skill 垂类排行](skill-verticals.md)——通用技能集、学术科研、金融、方法论

本页表格和趋势图由 `scripts/render-rankings.py` 与 `scripts/render-trend.py` 在每次发布时自动重新生成——标记块内的表格不要手工编辑。
