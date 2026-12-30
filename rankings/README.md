# Category Rankings

[English](../README.md) | [中文](../zh/rankings/README.md)

The home-page [heat ranking](../README.md#recent-heat-ranking) sorts by **weekly star gain** — it shows momentum. The boards on this page sort by **current total stars** — they show the standing stock of each category. Read them together: a project high here but absent from the heat table is established; a project low here but topping the heat table is breaking out.

> **Last updated:** 2026-12-30 · **Star counts:** from the most recent tracked fetch · **Sort:** current total stars, weekly gain shown for reference

> **Note on this edition's "Weekly gain" column:** the figures below cover **2026-12-23 → 2026-12-30**: 7 calendar days, about 6.60 by fetch time against 6.84 in the previous edition, so raw gains understate the pace by about 4% against last time; compare on gain per elapsed day.

## Ranking Trend

How the weekly heat top 10 has shifted over the last 12 windows. Each line is one project, higher is a better rank, and a break means it fell off the board that week. The full record since April is in [history.json](../scripts/history.json):

<p align="center">
  <img src="../assets/heat-trend-en.svg" alt="Weekly heat ranking trend (bump chart)" width="100%" />
</p>

The through-line so far: Hermes Agent owned the early boards, the `.claude/skills` wave took over from late May, and from mid-June the top three ranks rotated almost entirely among curated skills collections. **That line bent in September.** For two consecutive windows (2026-09-17 and 2026-09-24) both top-two seats were held by coding agents — [Open Code Review](../agents/open-code-review.md) and [DeepSeek Harness](../agents/deepseek-harness.md) — the first all-agent top two since **2026-05-08**, before the wave began. On 2026-09-30 the top two split again — DeepSeek Harness took its first #1 with [mattpocock/skills](https://github.com/mattpocock/skills) at #2 — and on 2026-10-07 they swapped back, mattpocock retaking #1. The wave rose to five of ten on 09-30 on the strength of two `anthropics/*` collections, then fell to **three** on 10-07 when both left; what remains is the three general collections that have carried it since June. Read the wave as durable but narrow, not as broadening. And read single-window jumps with care, because the board's own record on them is poor — jcode, addyosmani, Codex CLI, K-Dense, TradingAgents, Claude Code, CLI-Anything (10-21), Superpowers (11-04) and, most recently, Open Code Review (11-18) all fell back the window after the one that made them look like a trend. Open Code Review and anthropics/financial-services are the counterexamples that held a second window; both then kept falling — Open Code Review for three windows running, financial-services off the board by its third. On 2026-10-14 the picture firmed up rather than moved: mattpocock/skills held #1 on its largest 7-day gain on record (+11,878) and DeepSeek Harness held #2 on a fourth straight slowdown; the wave rose to **four** seats as [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) returned, and the spike rule paid out once more (OpenHuman gave back 65% the window after its ~12x jump) while Open Code Review, the counterexample, re-accelerated 93% after three slowdowns. On 2026-10-21 the top held and the middle churned: mattpocock/skills kept #1 a third straight window, DeepSeek Harness kept #2 and passed Hermes Agent in total stars, and [OpenCode](../agents/opencode.md) jumped to #3 on its 2.0 launch. Below them, three repos gained 4.7 to 7.5 times their previous window with no documented cause (K-Dense, CLI-Anything, Ruflo), giving the infra layer two seats for the first time since 08-27, and Open Code Review gave back 76% and left — so it, too, did not hold. [Pi](../agents/pi.md)'s 20-window run ended, the longest run on the board ever to end; Hermes Agent (27, every window), Superpowers and mattpocock/skills (22 each) are the runs still going. On 2026-10-28 the board cooled hard (15 of 57 repos accelerated, 42 slowed) and the spike rule paid out on all three of the previous window's unexplained jumps: K-Dense gave back 68% and left, CLI-Anything and Ruflo gave back 56% and 52% but kept seats because the bar fell too, and even OpenCode's documented breakout halved. DeepSeek Harness took #1 for the second time on a flat gain as mattpocock/skills slowed 38% — mattpocock crossed 300k but stayed behind Superpowers — and TradingAgents became the new unexplained spike at #3. The wave held four seats, all general collections for the first time since 08-27; Hermes Agent (28), Superpowers and mattpocock/skills (23 each) are the runs still going. The 2026-11-04 edition replaced one dated 11-03 that ran a day early. By fetch time its window ran about 7.45 days against about 6.24, and on that basis the top held steady, with 21 of 57 repos accelerating: DeepSeek Harness held #1 for the first time, Superpowers rose 46% with no documented cause and now leads mattpocock/skills by 324, and last window's spikes split, TradingAgents keeping a seat at #4 while Gemini CLI gave back 89%. Infra lost both seats. The wave held four seats, all general collections for a second straight window; Hermes Agent (29), Superpowers and mattpocock/skills (24 each) are the runs still going. On 2026-11-11 [mattpocock/skills](https://github.com/mattpocock/skills) retook #1 on a 45% speed-up and passed Superpowers in total stars, while Superpowers gave back 29%, so its 11-04 jump was one more spike that did not hold; TradingAgents slowed again and left. Four of the five repos that entered tracking on 11-03 took seats on their first measured gain ([Orca](../agents/orca.md) #3, [ECC](../agents/ecc.md) #5, [claude-mem](../agents/claude-mem.md) #7, [Graphify](../agents/graphify.md) #8), which reads as the coverage gap closing rather than a breakout. That left the most unusual mix on record: infra three seats (the most in 30 windows), the wave five (all general collections, a first) and agents two (tying the fewest, 05-22). Hermes Agent (30), Superpowers and mattpocock/skills (25 each) are the runs still going. On 2026-11-18 the board cooled (23 of 60 repos accelerated, 37 slowed) and [Orca](../agents/orca.md) took #1 on a flat gain, the second infra repo to do so after CodeGraph on 06-02, as mattpocock/skills gave back 39% and DeepSeek Harness 31% (to #4, its lowest seat since it was first tracked). Hermes Agent's run ended at 30 windows, every one this board has recorded; Superpowers and mattpocock/skills (26 each) are now the longest runs still going. Open Code Review returned at #6 on an 866% jump with no documented cause, so it is the new spike. The mix held: the wave five seats (all general collections), infra three, agents two. On 2026-11-25 Orca held #1 (+38%), the first infra repo to hold it two windows running, and infra took a record four seats as CLI-Anything returned and Paperclip entered for the first time. Superpowers (+76%, to #2) and CLI-Anything (+763%, to #3) both jumped with no commit or release in the window, so both are spikes; Open Code Review gave back 48% but kept #10. mattpocock/skills (#4) and DeepSeek Harness (#6) took their lowest seats on record, and addyosmani/agent-skills' run ended at 10 windows. Superpowers and mattpocock/skills (27 each) are the longest runs still going. The mix: infra four, the wave four (all general collections), agents two. On 2026-12-03 Orca held #1 for a third window (+58%), the first repo to do so since mattpocock/skills in October and the first infra repo ever, while the other nine seats cooled 14%. Superpowers (−24%, #3) and CLI-Anything (−28%, #5) gave back part of their jumps, still with no commits. *(Corrected 2026-12-09: these figures were first computed on a 7.71-day window; the fetches were 8.00 days apart.)* mattpocock/skills returned to #2; DeepSeek Harness fell to #7, its lowest seat, and became the only agent on the board. Superpowers and mattpocock/skills (28 each) are the longest runs still going. The mix: the wave five (all general collections), infra four, agents one, the fewest this board has recorded. On 2026-12-09, over a short 5.70-day window, Orca held #1 for a fourth window (+23%, about 17,322 a week, its fastest pace yet), tying Hermes Agent's four straight #1s; only mattpocock/skills' nine is longer. Like for like the ten seats were flat and the other nine fell 10%. [T3 Code](../agents/t3-code.md) took #2 on its first measured gain, another coverage gap closing. The spike rule kept paying out: Superpowers (−22%, #5) and CLI-Anything (−50%, #9) now run about 40% and 64% below their 11-25 pace, while ECC rose 12%, all three with no commits. DeepSeek Harness fell to #8, its lowest seat, and Hermes Agent returned at #10, flat, in the window it shipped 1.0. Superpowers and mattpocock/skills (29 each) are the longest runs still going. The mix: infra four (a third straight window at the record), the wave four (all general collections), agents two. On 2026-12-16, over 7.31 days, the same ten repos held the board and ran 9% faster like for like. Orca held #1 for a fifth window (+13%, about 19,551 a week, its fastest pace yet), passing Hermes Agent's four straight #1s; only mattpocock/skills' nine is longer. [T3 Code](../agents/t3-code.md) held #2 on its second measured gain (+18%) and passed 100k. The two agents on the board sped up, Hermes Agent (+109%, #10 → #5) after its 1.0 release and DeepSeek Harness (+34%, #8 → #7) for the first time since October, while ECC fell 23% and CLI-Anything slowed to #10, its lowest seat. Superpowers and mattpocock/skills (30 each) are the longest runs still going. The mix: infra four (a fourth straight window), the wave four (all general collections, an eighth straight window), agents two. On 2026-12-23, over 6.84 days, Orca held #1 for a sixth window, flat at about 18,994 a week, and passed 200k. The ten seats were flat like for like (−5%) while the wider field cooled (33 of 79 repos accelerated). mattpocock/skills sped up 17% as [T3 Code](../agents/t3-code.md) slowed 17%, leaving #2 and #3 about 110 a week apart. Hermes Agent slowed 41%, giving back most of its post-1.0 jump (#5 → #9), one more single-window jump that did not hold; [OpenCode](../agents/opencode.md) returned at #10 (+33%) for the first time since 11-04, and CLI-Anything left. Superpowers and mattpocock/skills (31 each) are the longest runs still going. The mix: the wave four (all general collections, a ninth straight window), infra three after four windows at four, agents three, the most since 11-04. On 2026-12-30, over 6.60 days, Orca held #1 for a seventh window, flat at about 17,530 a week, and the board as a whole ran flat. [DeepSeek Harness](../agents/deepseek-harness.md) passed 300k at #5. ECC rose 41% after two slower windows while mattpocock/skills slowed 20%. Open Code Review came back at #10 for the first time since 11-25, at 3.2 times its last pace and with no clear cause, so the spike rule applies to it; it displaced Hermes Agent, 11th by 187 stars. Superpowers and mattpocock/skills (32 each) are the longest runs still going. The mix did not change: the wave four (all general collections, a tenth straight window), infra three, agents three.

## Agent Board

End-to-end agents — products you point at a task. Verticals are ranked separately in [agent verticals](agent-verticals.md).

<!-- auto:board:agent -->
| Rank | Project | Vertical | Stars | Weekly gain | Map status |
| --- | --- | --- | --- | --- | --- |
| #1 | [OpenClaw](https://github.com/openclaw/openclaw) | General assistant | 397.1k | +401 | In scope · [profile](../agents/openclaw.md) |
| #2 | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | Coding | 302.4k | +3,339 | In scope · [profile](../agents/deepseek-harness.md) |
| #3 | [Hermes Agent](https://github.com/nousresearch/hermes-agent) | General assistant | 277.6k | +1,951 | In scope · [profile](../agents/hermes-agent.md) |
| #4 | [OpenCode](https://github.com/anomalyco/opencode) | Coding | 237.7k | +2,173 | In scope · [profile](../agents/opencode.md) |
| #5 | [AutoGPT](https://github.com/significant-gravitas/autogpt) | General assistant | 188.8k | +137 | In scope · [profile](../agents/autogpt.md) |
| #6 | [Claude Code](https://github.com/anthropics/claude-code) | Coding | 160.9k | +731 | In scope · [profile](../agents/claude-code.md) |
| #7 | [Codex CLI](https://github.com/openai/codex) | Coding | 140.6k | +846 | In scope · [profile](../agents/codex.md) |
| #8 | [Pi](https://github.com/earendil-works/pi) | Coding | 130.5k | +1,754 | In scope · [profile](../agents/pi.md) |
| #9 | [TradingAgents](https://github.com/tauricresearch/tradingagents) | Finance | 127.9k | +740 | Out of scope |
| #10 | [Browser Use](https://github.com/browser-use/browser-use) | General assistant | 124.7k | +486 | In scope · [profile](../agents/browser-use.md) |
| #11 | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Coding | 110.4k | +193 | In scope · [profile](../agents/gemini-cli.md) |
| #12 | [OpenHands](https://github.com/openhands/openhands) | Coding | 96.7k | +503 | In scope · [profile](../agents/openhands.md) |
| #13 | [DeerFlow](https://github.com/bytedance/deer-flow) | General assistant | 87.5k | +761 | In scope · [profile](../agents/deer-flow.md) |
| #14 | [Cline](https://github.com/cline/cline) | Coding | 72.4k | +125 | In scope · [profile](../agents/cline.md) |
| #15 | [Open Interpreter](https://github.com/openinterpreter/openinterpreter) | Coding | 69.2k | +38 | In scope · [profile](../agents/open-interpreter.md) |
| #16 | [Open Code Review](https://github.com/alibaba/open-code-review) | Coding | 62.3k | +2,138 | In scope · [profile](../agents/open-code-review.md) |
| #17 | [Goose](https://github.com/aaif-goose/goose) | General assistant | 58.4k | +270 | In scope · [profile](../agents/goose.md) |
| #18 | [nanobot](https://github.com/hkuds/nanobot) | General assistant | 51.1k | +139 | In scope · [profile](../agents/nanobot.md) |
| #19 | [Aider](https://github.com/aider-ai/aider) | Coding | 50.6k | +76 | In scope · [profile](../agents/aider.md) |
| #20 | [CowAgent](https://github.com/zhayujie/cowagent) | General assistant | 48.6k | +117 | In scope · [profile](../agents/cowagent.md) |
| #21 | [OpenHuman](https://github.com/tinyhumansai/openhuman) | General assistant | 43.4k | +91 | In scope · [profile](../agents/openhuman.md) |
| #22 | [oh-my-pi](https://github.com/can1357/oh-my-pi) | Coding | 42.2k | +369 | In scope · [profile](../agents/oh-my-pi.md) |
| #23 | [CodeWhale](https://github.com/codewhale-hq/codewhale) | Coding | 41.3k | +5 | In scope · [profile](../agents/codewhale.md) |
| #24 | [QwenPaw](https://github.com/agentscope-ai/qwenpaw) | General assistant | 38.8k | +141 | In scope · [profile](../agents/qwenpaw.md) |
| #25 | [Continue](https://github.com/continuedev/continue) | Coding | 36.8k | +30 | In scope · [profile](../agents/continue.md) |
| #26 | [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) | General assistant | 33.9k | +47 | In scope · [profile](../agents/zeroclaw.md) |
| #27 | [Qwen Code](https://github.com/qwenlm/qwen-code) | Coding | 31.7k | +143 | In scope · [profile](../agents/qwen-code.md) |
| #28 | [NanoClaw](https://github.com/nanocoai/nanoclaw) | General assistant | 31.4k | +26 | In scope · [profile](../agents/nanoclaw.md) |
| #29 | [Grok Build](https://github.com/xai-org/grok-build) | Coding | 28.5k | +93 | In scope · [profile](../agents/grok-build.md) |
| #30 | [jcode](https://github.com/1jehuang/jcode) | Coding | 24.3k | +412 | In scope · [profile](../agents/jcode.md) |
| #31 | [SWE-agent](https://github.com/swe-agent/swe-agent) | Coding | 21.1k | +29 | In scope · [profile](../agents/swe-agent.md) |
| #32 | [QM](https://github.com/yc-software/qm) | General assistant | 16.7k | +41 | In scope · [profile](../agents/qm.md) |
| #33 | [OpenHarness](https://github.com/hkuds/openharness) | Coding | 16.4k | +41 | In scope · [profile](../agents/openharness.md) |
| #34 | [cc-haha](https://github.com/nanmicoder/cc-haha) | Coding | 16.0k | +37 | In scope · [profile](../agents/cc-haha.md) |
| #35 | [MiMoCode](https://github.com/xiaomimimo/mimo-code) | Coding | 13.8k | +3 | In scope · [profile](../agents/mimocode.md) |
| #36 | [Rakazo](https://github.com/elie222/rakazo) | General assistant | 12.8k | +385 | In scope · [profile](../agents/rakazo.md) |
| #37 | [Omnigent](https://github.com/omnigent-ai/omnigent) | Coding | 12.0k | +77 | In scope · [profile](../agents/omnigent.md) |
| #38 | [mini-swe-agent](https://github.com/swe-agent/mini-swe-agent) | Coding | 11.0k | +189 | In scope · [profile](../agents/mini-swe-agent.md) |
| #39 | [ZCode](https://github.com/zai-org/zcode) | Coding | 9.3k | +62 | In scope · [profile](../agents/zcode.md) |
| #40 | [Kimi Code](https://github.com/moonshotai/kimi-code) | Coding | 8.5k | +41 | In scope · [profile](../agents/kimi-code.md) |
| #41 | [Nod](https://github.com/n8n-io/nod) | General assistant | 8.2k | +239 | In scope · [profile](../agents/nod.md) |
| #42 | [CoStrict](https://github.com/zgsm-ai/costrict) | Coding | 4.5k | +4 | In scope · [profile](../agents/costrict.md) |
<!-- /auto:board:agent -->

## Agent Infra Board

The layer under the agents — frameworks, orchestration, memory and context, gateways, and workflow engines. These are not agents you "run at a task"; they are what agent builders assemble on.

<!-- auto:board:infra -->
| Rank | Project | Group | Stars | Weekly gain | Map status |
| --- | --- | --- | --- | --- | --- |
| #1 | [Orca](https://github.com/stablyai/orca) | Orchestration | 223.3k | +16,535 | In scope · [profile](../agents/orca.md) |
| #2 | [n8n](https://github.com/n8n-io/n8n) | Workflow | 216.0k | +950 | In scope · [profile](../agents/n8n.md) |
| #3 | [Graphify](https://github.com/graphify-labs/graphify) | Memory & context | 166.6k | +2,335 | In scope · [profile](../agents/graphify.md) |
| #4 | [CC Switch](https://github.com/farion1231/cc-switch) | Gateway & runtime | 165.1k | +1,604 | In scope · [profile](../agents/cc-switch.md) |
| #5 | [LangChain](https://github.com/langchain-ai/langchain) | Framework | 151.3k | +208 | In scope · [profile](../agents/langchain.md) |
| #6 | [Paperclip](https://github.com/paperclipai/paperclip) | Orchestration | 125.3k | +1,454 | In scope · [profile](../agents/paperclip.md) |
| #7 | [claude-mem](https://github.com/thedotmack/claude-mem) | Memory & context | 124.6k | +652 | In scope · [profile](../agents/claude-mem.md) |
| #8 | [T3 Code](https://github.com/pingdotgg/t3code) | Orchestration | 117.2k | +7,902 | In scope · [profile](../agents/t3-code.md) |
| #9 | [Understand Anything](https://github.com/knowifylab/understand-anything) | Memory & context | 98.3k | +826 | In scope · [profile](../agents/understand-anything.md) |
| #10 | [Ruflo](https://github.com/ruvnet/ruflo) | Orchestration | 85.6k | +621 | In scope · [profile](../agents/ruflo.md) |
| #11 | [CodeGraph](https://github.com/colbymchenry/codegraph) | Memory & context | 81.4k | +506 | In scope · [profile](../agents/codegraph.md) |
| #12 | [CLI-Anything](https://github.com/hkuds/cli-anything) | Gateway & runtime | 76.4k | +963 | In scope · [profile](../agents/cli-anything.md) |
| #13 | [LiteLLM](https://github.com/berriai/litellm) | Gateway & runtime | 66.4k | +789 | In scope · [profile](../agents/litellm.md) |
| #14 | [CrewAI](https://github.com/crewaiinc/crewai) | Framework | 62.4k | +230 | In scope · [profile](../agents/crewai.md) |
| #15 | [herdr](https://github.com/herdrdev/herdr) | Orchestration | 56.9k | +613 | In scope · [profile](../agents/herdr.md) |
| #16 | [Flowise](https://github.com/flowiseai/flowise) | Workflow | 55.6k | +7 | In scope · [profile](../agents/flowise.md) |
| #17 | [LlamaIndex](https://github.com/run-llama/llama_index) | Framework | 53.4k | +42 | In scope · [profile](../agents/llamaindex.md) |
| #18 | [LangGraph](https://github.com/langchain-ai/langgraph) | Orchestration | 47.0k | +294 | In scope · [profile](../agents/langgraph.md) |
| #19 | [Langfuse](https://github.com/langfuse/langfuse) | Observability & evals | 39.2k | +228 | In scope · [profile](../agents/langfuse.md) |
| #20 | [Claude Code Router](https://github.com/musistudio/claude-code-router) | Gateway & runtime | 38.8k | +69 | In scope · [profile](../agents/claude-code-router.md) |
| #21 | [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Framework | 31.7k | — | In scope · [profile](../agents/openai-agents-sdk.md) |
| #22 | [agentmemory](https://github.com/rohitg00/agentmemory) | Memory & context | 31.2k | +122 | Watchlist |
| #23 | [Mastra](https://github.com/mastra-ai/mastra) | Framework | 30.4k | — | In scope · [profile](../agents/mastra.md) |
| #24 | [Paseo](https://github.com/getpaseo/paseo) | Orchestration | 29.3k | +574 | In scope · [profile](../agents/paseo.md) |
| #25 | [Letta (MemGPT)](https://github.com/letta-ai/letta) | Memory & context | 25.9k | +62 | In scope · [profile](../agents/memgpt.md) |
| #26 | [Google ADK](https://github.com/google/adk-python) | Framework | 22.9k | — | In scope · [profile](../agents/google-adk.md) |
| #27 | [Paradev](https://github.com/paradevai/paradev) | Orchestration | 17.8k | +110 | In scope · [profile](../agents/paradev.md) |
| #28 | [Trail Code (Graft)](https://github.com/trailhq/trail-code) | Memory & context | 11.9k | +28 | In scope · [profile](../agents/graft.md) |
| #29 | [Alma](https://github.com/yetone/alma) | Orchestration | 8.2k | — | In scope · [profile](../agents/alma.md) |
| #30 | [TrueForge](https://github.com/truefoundry/trueforge) | Framework | 7.4k | -2 | In scope · [profile](../agents/trueforge.md) |
| #31 | [eve](https://github.com/vercel/eve) | Framework | 6.3k | +35 | In scope · [profile](../agents/eve.md) |
| #32 | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Framework | 0.5k | +84 | In scope · [profile](../agents/microsoft-agent-framework.md) |
<!-- /auto:board:infra -->

## Skill Board

Skill collections, skill frameworks, and agent methodology — content assets rather than agent surfaces. Most are tracked as watchlist entries; the framework end is profiled through [Superpowers](../agents/superpowers.md). Focus areas are ranked separately in [skill verticals](skill-verticals.md).

<!-- auto:board:skill -->
| Rank | Project | Focus | Stars | Weekly gain | Map status |
| --- | --- | --- | --- | --- | --- |
| #1 | [mattpocock/skills](https://github.com/mattpocock/skills) | Curated collections | 360.9k | +5,080 | Watchlist |
| #2 | [Superpowers](https://github.com/obra/superpowers) | Curated collections | 345.6k | +2,982 | In scope · [profile](../agents/superpowers.md) |
| #3 | [ECC](https://github.com/affaan-m/ecc) | Curated collections | 331.8k | +4,602 | In scope · [profile](../agents/ecc.md) |
| #4 | [anthropics/skills](https://github.com/anthropics/skills) | Curated collections | 213.5k | +2,414 | Watchlist |
| #5 | [gstack](https://github.com/garrytan/gstack) | Curated collections | 146.4k | +929 | In scope · [profile](../agents/gstack.md) |
| #6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Curated collections | 127.4k | +1,058 | Watchlist |
| #7 | [scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) | Academic & scientific | 62.2k | +686 | Watchlist |
| #8 | [academic-research-skills](https://github.com/imbad0202/academic-research-skills) | Academic & scientific | 62.1k | +567 | Watchlist |
| #9 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | Finance | 42.4k | +175 | Out of scope |
| #10 | [12-factor-agents](https://github.com/humanlayer/12-factor-agents) | Methodology | 27.8k | +51 | Out of scope |
<!-- /auto:board:skill -->

## Vertical Rankings

- [Agent verticals](agent-verticals.md) — coding, general assistant, finance
- [Skill verticals](skill-verticals.md) — curated collections, academic & scientific research, finance, methodology

Boards and the trend chart are regenerated by `scripts/render-rankings.py` and `scripts/render-trend.py` on every publish — do not edit the marked table blocks by hand.
