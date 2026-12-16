# AI Agent Map

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](zh/README.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](README.md)
[![License](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](LICENSE)
[![Agent](https://img.shields.io/badge/AGENT-MAP-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md)

<p align="center">
	<img src="assets/ai-agent-map-pixel-en.png" alt="Pixel-art style AI Agent Map banner showing four regions — daily coding agents, general autonomous agents, frameworks and platforms, and runtimes and tools — with agent icons placed on an illustrated treasure-map landscape" width="100%" />
</p>

AI Agent Map is a practical, visual-first guide for comparing mainstream AI agents, agent platforms, runtimes, and orchestration tools.

The goal is simple: help readers get to a sensible shortlist faster.

## What This Repo Is For

- The agent landscape is crowded.
- Many resources explain ideas, but not fit, anti-fit, or operating cost.
- People usually need a comparison layer, not another pile of links.

This repo stays focused on selection: what a system is good at, where it breaks down, and what kind of operator cost comes with it.

## Where To Start

| If your question is... | Start here |
| --- | --- |
| I need a shortlist first | [![Open agents](https://img.shields.io/badge/OPEN-AGENTS-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md) |
| I need help choosing for coding automation | [![Read coding guide](https://img.shields.io/badge/READ-CODING%20GUIDE-2563eb?style=for-the-badge&labelColor=1d4ed8)](use-cases/coding-automation.md) |
| I already have candidates and want a side-by-side view | [![View mainstream matrix](https://img.shields.io/badge/VIEW-MAINSTREAM%20MATRIX-dc2626?style=for-the-badge&labelColor=991b1b)](comparisons/mainstream-agent-landscape.md) |
| I care about dimensions like approval, memory, scheduling, and deployment | [![Browse capabilities](https://img.shields.io/badge/BROWSE-CAPABILITIES-16a34a?style=for-the-badge&labelColor=166534)](capabilities/README.md) |
| I want every project scored on those dimensions, side by side | [![View capability matrix](https://img.shields.io/badge/VIEW-CAPABILITY%20MATRIX-059669?style=for-the-badge&labelColor=047857)](capabilities/matrix.md) |
| I want to know how capable each model tier is and how agents bill | [![View benchmarks and billing](https://img.shields.io/badge/VIEW-BENCHMARKS%20%26%20BILLING-0891b2?style=for-the-badge&labelColor=0e7490)](comparisons/benchmarks-and-billing.md) [![View memory approaches](https://img.shields.io/badge/VIEW-MEMORY%20APPROACHES-0d9488?style=for-the-badge&labelColor=0f766e)](comparisons/memory-approaches.md) |
| My agents already run — I need to know whether they still work | [![View observability and evaluation](https://img.shields.io/badge/VIEW-OBSERVABILITY%20%26%20EVALS-4f46e5?style=for-the-badge&labelColor=3730a3)](comparisons/observability-and-evals.md) |
| I want the stock rankings and the weekly trend chart | [![View rankings](https://img.shields.io/badge/VIEW-RANKINGS-7c3aed?style=for-the-badge&labelColor=5b21b6)](rankings/README.md) |
| I want problem-first guides or the full comparison list | [![Browse use cases](https://img.shields.io/badge/BROWSE-USE%20CASES-ea580c?style=for-the-badge&labelColor=9a3412)](use-cases/README.md) [![Browse comparisons](https://img.shields.io/badge/BROWSE-COMPARISONS-475569?style=for-the-badge&labelColor=334155)](comparisons/README.md) |

## Recent Heat Ranking

Popularity is not fit.

This table tracks projects that showed up as especially hot in the latest weekly GitHub snapshot. The rank follows the 7-day gain. The total star counts below were checked when this repo was updated.

> **Last updated:** 2026-12-16 · **Snapshot window:** 2026-12-09 → 2026-12-16 (gain since last update: **7 calendar days**, about 7.31 by fetch time against 5.70 last window, so comparisons below use elapsed time) · **Star counts:** checked at update time

Project names link to the upstream GitHub repo. When this map has a written profile, it is linked separately in the "Map status" column.

| Rank | Project | Current stars | Snapshot gain | Map status | How to read it |
| --- | --- | --- | --- | --- | --- |
| #1&nbsp;(=) | [Orca](https://github.com/stablyai/orca) | 188.2k | +20,407 | In scope · [profile](agents/orca.md) | **Holds #1 for a fifth window**, up **13%** on elapsed time to about 19,551 a week, its fastest pace yet and about 11,235 a week ahead of #2. Five straight #1s pass Hermes Agent's four (04-11 → 05-02); only mattpocock/skills' nine (06-24 → 08-27) is longer, and only Hermes Agent's two April windows ever ran faster. **Past 185k** (188,201). Eleven desktop releases (`v1.4.301`–`v1.4.312`) and two Android pre-releases |
| #2&nbsp;(=) | [T3 Code](https://github.com/pingdotgg/t3code) | 102.6k | +8,680 | In scope · [profile](agents/t3-code.md) | Holds #2 and, in its **second measured window**, is up **18%** on elapsed time (about 8,316 a week). **Past 100k** (102,612). One release (`v0.1.16`) plus 28 nightly builds and two Android betas |
| #3&nbsp;(=) | [mattpocock/skills](https://github.com/mattpocock/skills) | 349.2k | +6,060 | Watchlist (Skills Wave) | Flat on elapsed time (−1%). Its lead over [Superpowers](agents/superpowers.md) grows to **10,195** (349,236 against 339,041) from 8,000. **Past 345k**. Eighteen commits, no release |
| #4&nbsp;(=) | [ECC](https://github.com/affaan-m/ECC) | 323.8k | +4,027 | In scope · [profile](agents/ecc.md) | Down **23%** on elapsed time (about 3,858 a week), even though work landed on main again: 100+ commits on Dec 14–15, the first to land there since Nov 20, and no release. **Past 320k** (323,803) |
| #5&nbsp;(↑) | [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 273.4k | +3,968 | In scope · [profile](agents/hermes-agent.md) | Up **109%** on elapsed time (about 3,802 a week), up from #10 to its best seat since 09-30 (also #5). Five patch releases after 1.0 (`v1.0.1`–`v1.0.5`) plus canary builds. **Past 270k** (273,435) |
| #6&nbsp;(↓) | [Superpowers](https://github.com/obra/superpowers) | 339.0k | +3,865 | In scope · [profile](agents/superpowers.md) | Flat on elapsed time (−4%) after two drops. It shipped **`v7.1.0`** on Dec 12, its first release since `v7.0.2` (Nov 3): fewer opening questions in brainstorming, a shorter path for small fixes, and a prompt before removing a worktree with uncommitted files |
| #7&nbsp;(↑) | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 296.0k | +3,436 | In scope · [profile](agents/deepseek-harness.md) | Up **34%** on elapsed time, its first acceleration since October and its first move up since it last held #1 (11-04), in its 15th straight window on the board. Four pre-releases toward `dsh-v0.3.0` (`alpha.1`, `rc.1`–`rc.3`). **Past 295k** (295,963) |
| #8&nbsp;(↓) | [Graphify](https://github.com/Graphify-Labs/graphify) | 161.7k | +2,846 | In scope · [profile](agents/graphify.md) | Flat on elapsed time (−1%) in its sixth measured window. One release, `v0.9.130`. **Past 160k** (161,653) |
| #9&nbsp;(↓) | [anthropics/skills](https://github.com/anthropics/skills) | 208.6k | +2,546 | Watchlist (Skills Wave) | Flat on elapsed time (−8%), with no commit in the window |
| #10&nbsp;(↓) | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 74.1k | +2,000 | In scope · [profile](agents/cli-anything.md) | Down **10%** on elapsed time; #10 is its lowest seat. Still no commit since Sep 22 and no release since `v0.4.0` (Jun 25). **Past 74k** (74,085) |

- Heat is useful for discovery, not for selection by itself.
- **Window length.** Fetches were about **7.31 days** apart (Dec 9 08:27 → Dec 16 15:48 UTC) against **5.70** last window. Every comparison below uses elapsed time; the table shows raw gains over 7 calendar days, and single-digit changes count as flat.
- **Like for like, the board rose 9%.** All ten seats were measured last window too. They ran about 55,409 a week against about 50,937 (+9%); without Orca, the other nine ran about 35,858 a week against about 33,623 (+7%). The bar for #10 was flat (about 1,815 → about 1,916 a week, +6%). Of the 71 repos with gains in both windows, **30 accelerated and 41 slowed** (OpenClaw is left out; the 41 include QwenPaw and CoStrict, which lost stars).
- **[Orca](agents/orca.md) holds #1 for a fifth window**, up 13% to about 19,551 a week. Five straight #1s pass Hermes Agent's April run of four; only mattpocock/skills' nine-window run (06-24 → 08-27) is longer. Its eleven desktop releases against twelve last window again do not explain the gain.
- **[T3 Code](agents/t3-code.md) holds #2 and crosses 100k.** With a second measured window it now has a pace to compare: up 18% to about 8,316 a week.
- **[Hermes Agent](agents/hermes-agent.md) doubles its pace after 1.0** (+109%) and climbs from #10 to #5, and **[DeepSeek Harness](agents/deepseek-harness.md) speeds up for the first time since October** (+34%, #8 → #7). The two agents on the board both sped up while the skills collections held flat or slowed.
- **The skills collections went separate ways.** [ECC](agents/ecc.md) fell 23% in the window its maintainers started merging again; [Superpowers](agents/superpowers.md) held flat (−4%) in the window it shipped `v7.1.0`; mattpocock/skills (−1%) and anthropics/skills (−8%) held flat. [CLI-Anything](agents/cli-anything.md) slowed another 10% with no commits and now runs about 68% below its 11-25 pace.
- **Seats: infra four, skills four, agents two.** Infra holds **four** (#1, #2, #8, #10) for a **fourth straight window**. Skills hold **four** (#3, #4, #6, #9), all general collections for an **eighth** straight window. Agents hold **two**: [Hermes Agent](agents/hermes-agent.md) at #5 and [DeepSeek Harness](agents/deepseek-harness.md) at #7. The ten names are the same as last window's.
- **The long runs.** Superpowers and mattpocock/skills extend to 30 straight windows each, DeepSeek Harness to 15, anthropics/skills to 8, Orca, ECC and Graphify to 6 each (all since 11-11), and CLI-Anything to 4.
- **First gains for the eight repos that entered tracking on Dec 9.** [CC Switch](agents/cc-switch.md) gained +1,760 (about 1,686 a week, 11th, just off the board), [gstack](agents/gstack.md) +1,334 (15th), [Understand Anything](agents/understand-anything.md) +695 (24th), [Rakazo](agents/rakazo.md) +514 (29th), [Nod](agents/nod.md) +380 (34th), [Paradev](agents/paradev.md) +157 (49th), [cc-haha](agents/cc-haha.md) +74 (63rd) and [Claude Code Router](agents/claude-code-router.md) +68 (66th). Read them as coverage, not acceleration; they have a pace to compare from next refresh. Understand Anything moved to `KnowifyLab/Understand-Anything` during the window, and its tracking moved with it.
- **The model layer: Codex CLI makes GPT-6.3 Astra its default the day it ships.** (1) OpenAI released **GPT-6.3 Astra** to the API on Dec 11, with no benchmark figure on its model page. [Codex CLI](agents/codex.md) `rust-v0.177.3` (Dec 11) made it the default model in the bundled catalog (PR 67276), replacing GPT-6.2 Sol after three weeks, and `rust-v0.178.0` (Dec 15) makes it the default for new chats on eligible accounts with no model configured. It reached [Copilot](agents/github-copilot.md) the same day; [Pi](agents/pi.md) `v1.10.0` added it without making it a default. (2) [Goose](agents/goose.md) `v1.63.0` (Dec 10) moved its Anthropic provider default to Sonnet 5.5. [Claude Code](agents/claude-code.md) `v2.1.341`–`v2.1.348` changed no default model but tightened permissions: sandboxed commands no longer read saved SSH and cloud logins by default, and auto mode no longer lets `sandbox.autoAllowBashIfSandboxed` approve sandboxed Bash commands (the first change is paused in Claude Desktop). [Gemini CLI](agents/gemini-cli.md) `v0.74.0` keeps the source default `gemini-2.5-pro`. (3) DeepSeek published **DeepSeek-V4.1-Flash-1214** open weights (Dec 12, MIT), reporting Terminal-Bench 4.1 61.1 against 39.2 for the 1017 version. (4) Copilot retired five models on Dec 14 as announced; **Kimi K3 moved to Dec 18**, the date GitHub had already set for the MAI-Code-1.1-Flash cloud model. Since Dec 15 `gemini-4-argon` is deprecated: existing projects route to `gemini-4-carbon`, and new projects cannot call it. Details in [market-events](market-events.md).
- **Security: four tracked projects published advisories.** [OpenCode](agents/opencode.md) GHSA-6rrh-crf8-pfvx (High, Dec 12): a web page could reach remote code execution through the local Web UI's `/api/fs/read`; fixed in 2.2.6. [Paseo](agents/paseo.md) published eight (four High), fixed in server 0.21.0 and Desktop 0.21.2. [ZeroClaw](agents/zeroclaw.md) GHSA-cmrm-r89p-x8pf (High): a leading `PATH=`-style assignment got commands past the shell allowlist; fixed in 0.8.6. [n8n](agents/n8n.md) published eight (two High: a stored cross-site scripting bug and a prototype pollution that let members run code on the host).
- **One new profile: [Skydive](agents/openai-skydive.md)**, OpenAI's real-time computer use in the ChatGPT desktop app for macOS (Dec 14), on the [personal agents](comparisons/personal-agents.md) page; it works your own Mac while you watch, unlike the cloud agents there. Google's new Gemini agent (Dec 14), an "Agent" tab in the Gemini app, is recorded in the [Gemini Task](agents/gemini-task.md) profile, since it is the same app's agent surface. [SakanaAI/SakanaCode](https://github.com/SakanaAI/SakanaCode) (Dec 2026, core and CLI Apache-2.0, early access, built for Sakana Fugu Max) and [simplexai-labs/linger](https://github.com/simplexai-labs/linger) (7.1k, a local-first personal agent) go on the watchlist. Still uncovered: [multica-ai/multica](https://github.com/multica-ai/multica) (60.7k), [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) (71.5k, source-available), [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) (15.9k), [HKUDS/DeepCode](https://github.com/HKUDS/DeepCode) (16.9k), [microsoft/FreeHand](https://github.com/microsoft/FreeHand) (12.5k, up from 8.8k), [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) (58.7k, up from 41.2k), [nexu-io/open-design](https://github.com/nexu-io/open-design) (112.4k) and [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (221.0k). This scan adds [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) (32.0k, MIT), LangChain's agent harness, and [openai/openai-agents-python](https://github.com/openai/openai-agents-python) (31.3k, MIT), OpenAI's multi-agent framework, both large and without a profile here; [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) (9.6k, MIT), which orchestrates sandboxed coding agents; and [Tencent/LoopForge](https://github.com/Tencent/LoopForge) (6.7k), self-hosted workflows that drive CodeBuddy, Codex and Claude Code. [wangzan101/Mika](https://github.com/wangzan101/Mika) (11.5k), [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (10.5k) and [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (19.3k) stay on the watchlist. The other large hits were single skills, proxies or out of scope.
- Milestones, checked against the raw counts rather than the rounded column: **mattpocock/skills 345k**, **ECC 320k**, **DeepSeek Harness 295k**, **Hermes Agent 270k**, **Orca 170k, 175k, 180k and 185k**, **Graphify 160k**, [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) **125k**, [Gemini CLI](agents/gemini-cli.md) **110k**, **T3 Code 100k**, plus 1k steps for [Understand Anything](agents/understand-anything.md) **96k**, [Ruflo](agents/ruflo.md) **84k**, [CodeGraph](agents/codegraph.md) **80k**, **CLI-Anything 73k and 74k**, [LiteLLM](agents/litellm.md) **65k**, [herdr](agents/herdr.md) **55k**, [oh-my-pi](agents/oh-my-pi.md) **41k** and [Paseo](agents/paseo.md) **28k**. Near misses: [SWE-agent](agents/swe-agent.md) is **3 short** of 21k, [TrueForge](agents/trueforge.md) 34 short of 7k, [Rakazo](agents/rakazo.md) 40 short of 12k, [agentmemory](https://github.com/rohitg00/agentmemory) 45 short of 31k and [CrewAI](agents/crewai.md) 54 short of 62k.
- [OpenClaw](agents/openclaw.md) remains the absolute leader at 396.3k stars (+407, up 12% on elapsed time); it is profiled but stays out of the gain-ranked table because reliable week-over-week deltas for a project this large are noisy.

<details>
<summary>More window notes: skills-wave share, OpenClaw, and everything growing outside the top 10</summary>

- The `.claude/skills` wave **holds four of the top ten**: #3, #4, #6 and #9, all general collections for an eighth straight window. Policy unchanged: curated collections are tracked as Skills Wave entries and compared on the [Agent Skills](comparisons/agent-skills.md) page; the framework end is profiled through [Superpowers](agents/superpowers.md) and [ECC](agents/ecc.md).
- Just off the table, on elapsed time: [CC Switch](agents/cc-switch.md) 161.8k (+1,760) at 11th, its first measured gain; [Paperclip](agents/paperclip.md) 122.3k (+1,745) at 12th, flat (−6%); [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 125.2k (+1,593) at 13th, flat (−4%); [OpenCode](agents/opencode.md) 233.5k (+1,589) at 14th, up 13%; [gstack](agents/gstack.md) 144.3k (+1,334) at 15th, its first measured gain; [Codex CLI](agents/codex.md) 138.8k (+1,058) at 16th, up 69%; [Pi](agents/pi.md) 127.4k (+1,049) at 17th, flat (−9%); [Ruflo](agents/ruflo.md) 84.5k (+902) at 18th, flat (−5%); [Claude Code](agents/claude-code.md) 159.5k (+881) at 19th, up 14%; and [claude-mem](agents/claude-mem.md) 123.1k (+812) at 20th, down 17%. OpenClaw is excluded from the board, so these off-board positions are counted the same way.
- **Last window's off-board jumps gave back.** [TradingAgents](https://github.com/TauricResearch/TradingAgents) fell 64% (+604, 27th) after its +128%, and [Open Code Review](agents/open-code-review.md) fell 61% (+503, 30th). academic-research-skills (−4%) and scientific-agent-skills (−10%) both held around 61k; academic-research-skills now leads by 211 (60,937 against 60,726). **Two tracked repos lost stars:** [QwenPaw](agents/qwenpaw.md) fell by 196 to 38,420 and [CoStrict](agents/costrict.md) by 1; this map has no cause to point to.
- Continuing to grow but outside the top 10 by gain (raw figures, 7 calendar days): [CC Switch](agents/cc-switch.md) 161.8k (+1,760), [Paperclip](agents/paperclip.md) 122.3k (+1,745), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 125.2k (+1,593), [OpenCode](agents/opencode.md) 233.5k (+1,589), [gstack](agents/gstack.md) 144.3k (+1,334), [Codex CLI](agents/codex.md) 138.8k (+1,058), [Pi](agents/pi.md) 127.4k (+1,049), [Ruflo](agents/ruflo.md) 84.5k (+902), [Claude Code](agents/claude-code.md) 159.5k (+881), [claude-mem](agents/claude-mem.md) 123.1k (+812), [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 60.9k (+776), [n8n](agents/n8n.md) 214.3k (+742), [herdr](agents/herdr.md) 55.6k (+730), [Understand Anything](agents/understand-anything.md) 96.6k (+695), [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 60.7k (+690), [Paseo](agents/paseo.md) 28.2k (+642), [TradingAgents](https://github.com/TauricResearch/TradingAgents) 126.5k (+604), [Browser Use](agents/browser-use.md) 123.7k (+573), [Rakazo](agents/rakazo.md) 12.0k (+514), [Open Code Review](agents/open-code-review.md) 59.5k (+503), [OpenHands](agents/openhands.md) 95.7k (+484), [oh-my-pi](agents/oh-my-pi.md) 41.3k (+456), [CodeGraph](agents/codegraph.md) 80.3k (+405), [Nod](agents/nod.md) 7.6k (+380), [LangGraph](agents/langgraph.md) 46.4k (+356), [LiteLLM](agents/litellm.md) 65.1k (+350), [Langfuse](agents/langfuse.md) 38.7k (+316), [CrewAI](agents/crewai.md) 61.9k (+299), [LangChain](agents/langchain.md) 150.9k (+292), [Goose](agents/goose.md) 57.7k (+282), [TrueForge](agents/trueforge.md) 7.0k (+254), [DeerFlow](agents/deer-flow.md) 86.5k (+237), [jcode](agents/jcode.md) 22.6k (+226), [Gemini CLI](agents/gemini-cli.md) 110.0k (+225), [mini-swe-agent](agents/mini-swe-agent.md) 10.6k (+182), [Qwen Code](agents/qwen-code.md) 31.4k (+178), [anthropics/financial-services](https://github.com/anthropics/financial-services) 41.9k (+159), [AutoGPT](agents/autogpt.md) 188.5k (+157), [Paradev](agents/paradev.md) 17.5k (+157), [nanobot](agents/nanobot.md) 50.8k (+142), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.4k (+134), [agentmemory](https://github.com/rohitg00/agentmemory) 31.0k (+116), [12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.7k (+102), [OpenHuman](agents/openhuman.md) 43.2k (+97), [QM](agents/qm.md) 16.6k (+91), [ZCode](agents/zcode.md) 9.2k (+88), [Omnigent](agents/omnigent.md) 11.8k (+88), [Grok Build](agents/grok-build.md) 28.3k (+87), [Trail Code (Graft)](agents/graft.md) 11.8k (+86), [CowAgent](agents/cowagent.md) 48.4k (+81), [Aider](agents/aider.md) 50.5k (+80), [ZeroClaw](agents/zeroclaw.md) 33.8k (+77), [cc-haha](agents/cc-haha.md) 15.9k (+74), [LlamaIndex](agents/llamaindex.md) 53.3k (+69), [Cline](agents/cline.md) 72.2k (+69), [Claude Code Router](agents/claude-code-router.md) 38.6k (+68), [Kimi Code](agents/kimi-code.md) 8.5k (+62), [NanoClaw](agents/nanoclaw.md) 31.3k (+59), [Letta (MemGPT)](agents/memgpt.md) 25.7k (+59), [Continue](agents/continue.md) 36.7k (+50), [SWE-agent](agents/swe-agent.md) 21.0k (+46), [eve](agents/eve.md) 6.3k (+45), [Open Interpreter](agents/open-interpreter.md) 69.1k (+42), [CodeWhale](agents/codewhale.md) 41.3k (+41), [OpenHarness](agents/openharness.md) 16.3k (+26), [Flowise](agents/flowise.md) 55.6k (+9), [MiMoCode](agents/mimocode.md) 13.8k (+4)

</details>

### Ranking Trend

How the weekly top 10 has shifted since tracking began — each line is one project, breaks mean it fell off the board that week:

<p align="center">
  <img src="assets/heat-trend-en.svg" alt="Weekly heat ranking trend (bump chart)" width="100%" />
</p>

And the same windows read as seats per layer — the quantitative version of the skills-wave story the bullets tell in prose:

<p align="center">
  <img src="assets/heat-composition-en.svg" alt="Weekly top-10 composition by layer (stacked bars)" width="100%" />
</p>

Full stock rankings by category — agents, agent infra, skills, and their verticals, sorted by total stars — live in [rankings/](rankings/README.md).

## Beyond The Rank

Popularity tells you what to look at. These six pages tell you what to pick:

- **[Capability matrix](capabilities/matrix.md)** — every project scored side by side (●/◐/○/—) across the nine shared [capability dimensions](capabilities/README.md), grouped by route. The answer to "for this capability, who treats it as a core strength."
- **[Benchmarks & billing](comparisons/benchmarks-and-billing.md)** — frontier-model capability, plus how each coding agent bills. Since the model layer went tiered and metered, "which tier for this task" is the selection decision. This map does not list or compare prices.
- **[Memory approaches](comparisons/memory-approaches.md)** — seven different things projects mean by "has memory," from self-editing stores to passive semantic recall, and which to pick for what you need to persist.
- **[Consumer personal agents](comparisons/personal-agents.md)** — the agents you hand your day to — ChatGPT dots, Skydive, Gemini Task, Claude, Muse, Grok Bot, Cue, Doubao, Qwen, AutoGLM, Yuanbao, Today — compared on facts and control rather than popularity, because closed products have no public number to rank by.
- **[Agent Skills](comparisons/agent-skills.md)** — what a skill is, which agents load one, and the five largest collections and frameworks (mattpocock/skills, Superpowers, ECC, anthropics/skills, addyosmani/agent-skills) compared on kind, footprint, maintainer and license, plus what to check before installing someone else's. Collections are compared here rather than profiled.
- **[Observability & evaluation](comparisons/observability-and-evals.md)** — the layer under everything above: once an agent runs unattended, failure stops looking like a crash and starts looking like silent quality drift. Compares [Langfuse](agents/langfuse.md), Opik, Phoenix, Helicone, LangSmith and others — and untangles the four different things "open source" means in that field.

## Market Pulse

The three structural stories shaping selection right now — full records with dates and sources live in [market-events.md](market-events.md):

- **The `.claude/skills` wave holds four seats, and mattpocock/skills still leads Superpowers** (May 2026 → ongoing): curated skill collections and skills frameworks have held between two and six of the weekly heat top 10 for six months, and the count rotates rather than sitting still: 6/10, then 2/10, 3/10, 4/10, 5/10, 3/10, 4/10 for four windows, 5/10 for two (2026-11-11 and 11-18, the first times all five seats were general collections), 4/10 on 2026-11-25, 5/10 on 2026-12-03, and **4 of 10** on 2026-12-09 and again now (2026-12-16): [mattpocock/skills](https://github.com/mattpocock/skills), [ECC](agents/ecc.md), [Superpowers](agents/superpowers.md) and [anthropics/skills](https://github.com/anthropics/skills), all general collections. mattpocock (349,236) leads Superpowers (339,041) by 10,195, so the largest collection this map tracks is a personal directory, the key-person risk this map has flagged since June; the lead widened this window (6,060 against 3,865). ECC (323,803) is third. This map profiles the framework end through Superpowers and ECC, and compares collections on the [Agent Skills](comparisons/agent-skills.md) page.
- **The model ladder now has every rung filled at both vendors, and Google has a new top**: [Claude Fable 5.2](agents/claude-fable-5.md) (Nov 9), OpenAI's **GPT-6.3 Astra** (Dec 11, the latest of the [GPT-6 Astra](agents/gpt-6-astra.md) line that began Sept 3) and Google's **Gemini 4 Carbon** (announced Oct 28, on the Gemini API Nov 10) sit at the top; below them are **Opus 5.5** (Sept 22), the mid tiers **Sonnet 5.5** (Sept 28, Claude Code's default) and **GPT-6.2 Sol** (Nov 17, Codex's default from Nov 20 until **GPT-6.3 Astra**, released Dec 11, replaced it the same day), and the lowest tiers, **GPT-6 Luna** (Sept 22) and **Claude Haiku 5.5** (Oct 7). On **Oct 26** OpenAI added **GPT-6.1 Terra**, selectable in Codex but not made a default. Google's **Gemini 4 Argon** opened to the paid API on **Oct 13** and was deprecated on **Dec 1** (since Dec 15 existing projects route to Carbon and new projects cannot call it), and **Gemini 4 Neon** (Nov 18) sits between Carbon and **Gemini 4 Hydrogen** (Nov 12); and Meta released **Muse Wonder** on Oct 12. On the open side, **Kimi K3.1 Pro**'s weights went public by Nov 5, and DeepSeek updated **V4.1-Flash** (`-1214`, Dec 12). See [benchmarks & billing](comparisons/benchmarks-and-billing.md).
- **Product boundaries are collapsing upward**: OpenAI merged Codex into the ChatGPT app (July 9), and at DevDay (Sept 29) moved it further off the laptop with reusable cloud environments usable from any device — on the OpenAI side, "which coding agent" keeps turning into "how you use ChatGPT." The bundled default model changed twice in a month: [GPT-6 Astra](agents/gpt-6-astra.md) from `rust-v0.153.4` (Sept 4), then **GPT-6.1 Sol** from `rust-v0.159.1` (Sept 29), carried to the main release line by `rust-v0.161.0` (Oct 7). Since `0.162.0` (Oct 8) the TUI also follows the server's model default, so the effective default can change without a release, and on **Oct 14** OpenAI retired GPT-5.5 from Codex and ChatGPT for ChatGPT sign-in. The run of windows with no tracked coding agent changing a default in a release ended at five on Nov 9, though not at Codex: [Claude Code](agents/claude-code.md) moved its Fable default to 5.2 and [Pi](agents/pi.md) its `anthropic` provider default to Opus 5.5, while Codex's main default stayed GPT-6.1 Sol until **`rust-v0.171.0` (Nov 20) made it GPT-6.2 Sol**, the same day [Pi](agents/pi.md) `v1.6.0` did the same for its OpenAI providers, and **`rust-v0.177.3` (Dec 11) moved it again, to GPT-6.3 Astra**, the day that model reached the API. If you run Codex on defaults, pin the model id anyway — and know that a pinned model can be retired under you; the product will not hold either still for you. Approvals moved too: since **`rust-v0.175.0` (Dec 9)**, OpenAI-provider sessions with workspace-write and an `on-request` or granular policy send approval prompts to an automatic reviewer unless you set `approvals_reviewer`. See [Codex](agents/codex.md).

## The First Cut Of The Map

<p align="center">
  <img src="assets/route-map-en.svg" alt="The AI Agent Map — 16 routes grouped into five decisions" width="100%" />
</p>

| Route | Representative projects | Typical user |
| --- | --- | --- |
| Direct execution | [Claude Code](agents/claude-code.md), [Aider](agents/aider.md), [Codex](agents/codex.md), [Kimi Code](agents/kimi-code.md), [MiMoCode](agents/mimocode.md), [CodeWhale](agents/codewhale.md), [ZCode](agents/zcode.md), [CodeBuddy](agents/codebuddy.md), [OpenCode](agents/opencode.md), [Gemini CLI](agents/gemini-cli.md), [Qwen Code](agents/qwen-code.md), [Grok Build](agents/grok-build.md), [Devin](agents/devin.md), [Jules](agents/jules.md), [oh-my-pi](agents/oh-my-pi.md), [cc-haha](agents/cc-haha.md) | Someone who wants to hand a concrete coding task to an agent (see the [terminal coding CLI comparison](comparisons/coding-cli-agents.md)) |
| Agent harness framework | [DeepSeek Harness](agents/deepseek-harness.md), [Pi](agents/pi.md), [jcode](agents/jcode.md), [OpenHands](agents/openhands.md), [SWE-agent](agents/swe-agent.md), [mini-swe-agent](agents/mini-swe-agent.md), [OpenHarness](agents/openharness.md), [QM](agents/qm.md), [Omnigent](agents/omnigent.md), [TrueForge](agents/trueforge.md) | Someone who wants to own the agent loop, tool surface, and permissions instead of inheriting a vendor's product — QM and Omnigent extend this to running *several* harnesses under one layer (see the [harness comparison](comparisons/agent-harness-frameworks.md)) |
| Frontier agentic model | [Claude Fable 5.2](agents/claude-fable-5.md), [Claude Opus 5](agents/claude-opus-5.md), [GPT-6 Astra](agents/gpt-6-astra.md), [GPT-5.5](agents/gpt-5.5.md) | Someone choosing which model to wire into their own agent system or evaluating the capability ceiling of Anthropic / OpenAI surfaces — the ceilings (Fable 5.2, Astra) and the tier you actually run under them are separate decisions (Opus 5 was Claude Code's default Opus until Opus 5.5 replaced it on Sept 22, and Sonnet 5.5 became the default Sonnet on Sept 28) |
| Open-weights agentic model | [Kimi K3](agents/kimi-k3.md), [GLM-5.3](agents/glm-5.md), [DeepSeek V4](agents/deepseek-v4.md), [Qwen3-Coder](agents/qwen3-coder.md) | Someone who wants frontier-class capability on weights they host and licence themselves — a different decision from picking between the closed ceilings |
| Agentic skills framework | [Superpowers](agents/superpowers.md), [ECC](agents/ecc.md), [gstack](agents/gstack.md) | Someone who wants a methodology + composable skills layer that plugs into Claude Code, Codex, Cursor, and similar agents |
| Workflow / orchestration layer | [oh-my-claudecode](agents/oh-my-claudecode.md), [oh-my-codex](agents/oh-my-codex.md), [Ruflo](agents/ruflo.md), [Orca](agents/orca.md), [Paperclip](agents/paperclip.md), [T3 Code](agents/t3-code.md), [Paseo](agents/paseo.md), [herdr](agents/herdr.md), [Paradev](agents/paradev.md) | Someone who already likes Claude Code or Codex and wants stronger orchestration on top (Ruflo extends this to multi-machine federation and 100+ specialized agents); Orca and Paperclip coordinate many different agents at once |
| Editor-centric AI workflow | [Cursor](agents/cursor.md), [Windsurf](agents/windsurf.md), [Google Antigravity](agents/antigravity.md), [TRAE](agents/trae.md), [Continue](agents/continue.md) | Someone who wants the editor itself to stay central |
| Review-first automation | [Cline](agents/cline.md), [GitHub Copilot](agents/github-copilot.md), [Froge Code](agents/froge-code.md), [CoStrict](agents/costrict.md), [Open Code Review](agents/open-code-review.md) | Someone who wants review and human control to stay central (CoStrict adds enterprise strict-workflow + private deployment; Open Code Review is review only, tuned for precision in CI) |
| Managed background path | [Claude Managed Agents](agents/claude-managed-agents.md) | Someone who needs scheduled, cloud, or detached Anthropic workflows |
| Consumer personal agent | [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md), [Claude (Cowork)](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse (Meta)](agents/meta-muse.md), [Grok Bot](agents/grok-bot.md), [Cue (Manus)](agents/manus-cue.md), [Doubao](agents/doubao.md), [Qwen app](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [Yuanbao](agents/yuanbao.md), [Today](agents/today-ai.md) | Someone who wants to hand errands, inboxes, bookings or their phone to an agent sold as a product rather than run as software (see the [personal agents comparison](comparisons/personal-agents.md)) |
| General-purpose autonomous agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | Someone who wants autonomous, general-purpose task execution — ml-intern is the ML-specialized variant, while WorkBuddy and Kimi Work aim the same loop at desktop knowledge work rather than repositories |
| Build-your-own system | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | Teams building their own agent platform instead of buying one |
| Runtime and tools | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | Teams that need workflow automation, code execution, LLM gateways, agent context infrastructure, agent-driven CLIs, or visual builders |
| Observability and evals | [Langfuse](agents/langfuse.md) | Someone whose agents already run in production and needs to know what they did, what they cost, and whether quality is drifting (see [observability & evaluation](comparisons/observability-and-evals.md)) |
| Browser agent | [Browser Use](agents/browser-use.md) | Someone whose task lives on a website with no API — a different question from how an agent edits files, because it decides what an agent may do as you on the open web |
| Self-hosted / local runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | Users who need on-device privacy, long-running agents, local control, channels, devices, or personal-data life integration |

## Current Mainstream Coverage

117 profiled projects, grouped by what they are. Expand a group, or browse the full route/coverage tables in [agents/](agents/README.md).

<details>
<summary><strong>Coding agents, editors, and orchestration</strong> (42 projects)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [Aider](agents/aider.md) | Direct execution | Terminal-first AI pair programmer close to git |
| [Claude Code](agents/claude-code.md) | Direct execution | Local and IDE-first coding agent |
| [Claude Managed Agents](agents/claude-managed-agents.md) | Managed background path | Anthropic managed / cloud execution mapping |
| [Codex](agents/codex.md) | Direct execution | Coding agent inside the ChatGPT app, with async cloud delegation |
| [oh-my-claudecode](agents/oh-my-claudecode.md) | Workflow layer | Teams-first orchestration layer on top of Claude Code |
| [oh-my-codex](agents/oh-my-codex.md) | Workflow layer | Stronger workflow, teams, and persistent state around Codex CLI |
| [Orca](agents/orca.md) | Workflow / orchestration layer | Open-source desktop app that runs any CLI coding agent side by side, each in its own git worktree, with review, browser, remote servers and a phone companion |
| [T3 Code](agents/t3-code.md) | Workflow / orchestration layer | Open-source control plane that drives Claude Code, Codex and eight more agents (plus any ACP agent) from one server, with desktop, web and phone clients; new threads default to Full access |
| [Paseo](agents/paseo.md) | Workflow / orchestration layer | "Agentic development environment": one daemon runs your existing coding agents in parallel worktrees, with desktop, mobile, web and CLI clients and cross-provider agent-to-agent delegation |
| [herdr](agents/herdr.md) | Workflow / orchestration layer | tmux-like terminal workspace in one Rust binary that tracks whether each pane's agent is working, blocked or idle, with a CLI and socket API to start, prompt and wait on agents |
| [Paradev](agents/paradev.md) | Workflow / orchestration layer | Open-source desktop workspace (formerly Superset) that runs Claude Code, Codex and 20 other CLI agents in parallel worktrees, with diff review and PR merge; its built-in Claude Code and Codex presets skip permission prompts, and automations and cloud workspaces need a paid plan |
| [Cursor](agents/cursor.md) | Editor-centric platform | AI editor spanning local coding, cloud agents, and integrations |
| [GitHub Copilot](agents/github-copilot.md) | Platform | Multi-surface agent platform across VS Code and GitHub |
| [Cline](agents/cline.md) | Review-first execution | Approval-first editor-native coding agent |
| [Windsurf](agents/windsurf.md) | AI-native IDE | Cascade-centered AI IDE |
| [Google Antigravity](agents/antigravity.md) | Editor-centric AI workflow | Google's agent-first platform: desktop agent app, `agy` CLI, standalone IDE and editor extensions on one Gemini-tuned harness; free weekly tier, closed source |
| [TRAE](agents/trae.md) | Editor-centric AI workflow | ByteDance's AI IDE: VS Code-style IDE with an AI-led SOLO mode, plus an Agent window for parallel, cloud and scheduled tasks; separate international and China editions; chats may train models unless Privacy Mode is on |
| [OpenHands](agents/openhands.md) | Open-source execution | Open-source software engineering agent |
| [Devin](agents/devin.md) | Managed execution | End-to-end managed software engineering execution |
| [Jules](agents/jules.md) | Managed cloud execution | GitHub-connected coding delegation with PR handoff |
| [Continue](agents/continue.md) | Editor-centric | Open-source IDE extension with full model freedom |
| [Froge Code](agents/froge-code.md) | Review-first automation | Provisionally mapped to Automagik Genie |
| [Pi](agents/pi.md) | Agent harness framework | Minimal terminal coding-agent harness with multi-provider LLM support |
| [jcode](agents/jcode.md) | Agent harness framework | Rust multi-session coding harness — fastest boot, provider-neutral OAuth, passive semantic memory |
| [CodeWhale](agents/codewhale.md) | Direct execution | Provider-neutral Rust terminal coding agent, 40+ provider routes, DeepSeek still the default (formerly DeepSeek-TUI) |
| [Kimi Code](agents/kimi-code.md) | Direct execution | Moonshot AI's official Kimi-native terminal coding CLI (successor to kimi-cli) |
| [MiMoCode](agents/mimocode.md) | Direct execution | Xiaomi's official MiMo terminal coding agent with built-in cross-session memory |
| [Grok Build](agents/grok-build.md) | Direct execution | SpaceXAI's official Rust terminal coding agent — full-screen TUI, headless CI mode, ACP editor server |
| [CoStrict](agents/costrict.md) | Review-first automation | Enterprise Cline-lineage coding agent with strict standardized workflow, AI code review, and private deployment |
| [SWE-agent](agents/swe-agent.md) | Agent harness framework | Princeton + Stanford's original SWE-bench harness with single-YAML configuration |
| [mini-swe-agent](agents/mini-swe-agent.md) | Agent harness framework | The ~100-line Python successor to SWE-agent that still scores >74% on SWE-bench Verified |
| [OpenHarness](agents/openharness.md) | Agent harness framework | HKUDS's 10-subsystem open agent harness with 43+ tools, anthropics/skills, and MCP |
| [Omnigent](agents/omnigent.md) | Agent harness framework | Meta-harness that mixes Claude Code, Codex, Cursor, OpenCode, Hermes, and Pi in one session, with policies and cloud sandboxes |
| [OpenCode](agents/opencode.md) | Direct execution | The largest vendor-neutral open-source coding agent — 222k stars (2026-10-28), MIT |
| [oh-my-pi](agents/oh-my-pi.md) | Direct execution | Stencil Labs' fork of [Pi](agents/pi.md): a terminal coding agent with LSP, debugger, subagents, 60+ providers and ACP built in; approvals default to `yolo` |
| [cc-haha](agents/cc-haha.md) | Direct execution | Desktop and mobile coding agent whose engine is built from Claude Code's leaked source, with any-model support and phone/IM approvals; custom noncommercial source-available license — read its provenance section first |
| [Gemini CLI](agents/gemini-cli.md) | Direct execution | Google's open-source terminal agent with Search grounding built in; since 2026-06-18 it serves Code Assist Standard/Enterprise and paid API keys, while consumer users were moved to Antigravity CLI |
| [Qwen Code](agents/qwen-code.md) | Direct execution | Open client and open weights, switchable across OpenAI/Anthropic/Gemini/local at runtime |
| [DeepSeek Harness](agents/deepseek-harness.md) | Agent harness framework | Everything-is-a-plugin harness — even the agent loop is swappable from config |
| [ZCode](agents/zcode.md) | Direct execution | Zhipu's desktop agentic dev environment: long-horizon "Goal" tasks, steerable from WeChat/Feishu/Telegram |
| [CodeBuddy](agents/codebuddy.md) | Direct execution | Tencent Cloud's coding line (editor plugin, CodeBuddy IDE, CodeBuddy Code CLI): a Claude-Code-shaped loop with a multi-vendor model catalog and private-cloud editions |
| [Open Code Review](agents/open-code-review.md) | Review-first automation | Alibaba's precision-first code-review CLI — deterministic pipeline around the model, plus CI and agent-plugin surfaces |

</details>

<details>
<summary><strong>Autonomous and self-hosted agents</strong> (25 projects)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [AI Edge Gallery](agents/ai-edge-gallery.md) | On-device local runtime | Mobile-first local assistant sandbox with agent skills |
| [Goose](agents/goose.md) | Open-source local platform | Extensible local agent across desktop, CLI, and API |
| [Hermes Agent](agents/hermes-agent.md) | Multi-agent / self-hosted | Long-lived self-hosted environment with memory and skills |
| [OpenClaw](agents/openclaw.md) | Runtime | Local-first multi-channel runtime layer |
| [AutoGPT](agents/autogpt.md) | Autonomous agent platform | Visual agent builder with workflows, marketplace, and multi-model support |
| [Agent Zero](agents/agent-zero.md) | Autonomous agent | Self-building autonomous agent with dynamic tool creation |
| [BabyAGI](agents/babyagi.md) | Experimental | Pioneering autonomous agent experiment — educational, not production |
| [Open Interpreter](agents/open-interpreter.md) | Runtime | Natural language to local code execution, no sandbox |
| [Mercury Agent](agents/mercury-agent.md) | Self-hosted multi-channel | Permission-hardened agent for CLI and Telegram with token budgets |
| [ml-intern](agents/ml-intern.md) | Domain-specific autonomous agent | Hugging Face's autonomous ML engineer — research, code, and ship ML using HF tooling |
| [GenericAgent](agents/generic-agent.md) | Self-evolving autonomous agent | Small-seed agent that grows a personal skill tree on every task |
| [OpenHuman](agents/openhuman.md) | Self-hosted / local runtime | Desktop life-integration agent with 118+ connectors, local Memory Tree, and Ollama support |
| [Julep](agents/julep.md) | Workflow engine | Temporal-backed durable workflow engine for stateful AI agents |
| [QM](agents/qm.md) | Agent harness framework | Y Combinator's multiplayer agent for Slack and web — per-person and per-room scopes, self-hosted, harness-agnostic |
| [WorkBuddy](agents/workbuddy.md) | General-purpose autonomous agent | Tencent's desktop office agent — the same loop, aimed at documents, decks, and spreadsheets |
| [Kimi Work](agents/kimi-work.md) | General-purpose autonomous agent | Moonshot's desktop knowledge-work agent: mounted folders, browser automation, built-in cron |
| [TrueForge](agents/trueforge.md) | Agent harness framework | Harness-as-a-server — one loop behind an HTTP API, with a chat UI, a TypeScript SDK, and an embeddable UI |
| [DeerFlow](agents/deer-flow.md) | General-purpose autonomous agent | ByteDance's self-hosted "super agent harness": a lead agent with sub-agents, long-term memory, sandboxed execution, chat-app channels and schedules |
| [nanobot](agents/nanobot.md) | Self-hosted / local runtime | Small-core self-hosted personal agent: one gateway behind a WebUI, TUI and 18 chat channels, with Dream memory and cron automations |
| [CowAgent](agents/cowagent.md) | Self-hosted / local runtime | Self-hosted personal agent (formerly chatgpt-on-wechat) for a web console, desktop, phone and eleven IM channels including WeChat, Feishu and DingTalk, with file memory, Deep Dream and Self-Evolution |
| [QwenPaw](agents/qwenpaw.md) | Self-hosted / local runtime | The AgentScope team's self-hosted personal assistant: Console, TUI and desktop app, chat channels from DingTalk to Slack, three-layer ReMe memory and several agents per instance |
| [ZeroClaw](agents/zeroclaw.md) | Self-hosted / local runtime | Self-hosted agent runtime in a single Rust binary: one agent across chat apps, email, voice and webhooks, with `supervised` autonomy by default so medium-risk actions wait for approval |
| [NanoClaw](agents/nanoclaw.md) | Self-hosted / local runtime | Always-on assistant whose small Node host runs each agent session in its own Docker container, on the Claude Agent SDK by default, reached from chat apps |
| [Rakazo](agents/rakazo.md) | Self-hosted / local runtime | Self-hosted team of bots, each with its own Linux computer, memory and routines, in group chats and chat apps; an open-source Grok Bot alternative on your own model |
| [Nod](agents/nod.md) | Self-hosted / local runtime | The n8n team's single-owner personal agent (research preview) with its own sandboxed computer and browser; a server-side trust check asks before any action your own words don't cover |

</details>

<details>
<summary><strong>Frameworks and infrastructure</strong> (26 projects)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [eve](agents/eve.md) | Build-your-own platform | Vercel's filesystem-first agent framework — durable execution, sandboxes, approvals, channels, evals |
| [LangChain](agents/langchain.md) | Platform | High-level framework for building custom agents quickly |
| [LangGraph](agents/langgraph.md) | Platform | Low-level framework for durable stateful workflows |
| [CrewAI](agents/crewai.md) | Multi-agent framework | Role-based agent collaboration with fast prototyping |
| [LlamaIndex](agents/llamaindex.md) | Data-first framework | RAG and agentic applications over documents and data |
| [n8n](agents/n8n.md) | Workflow automation | Visual workflow platform with native AI agent nodes and 400+ integrations |
| [MemGPT](agents/memgpt.md) | Stateful agent platform | Persistent memory agents that learn across sessions (now Letta) |
| [Haystack](agents/haystack.md) | Framework | Production-oriented RAG and agent framework by deepset |
| [Semantic Kernel](agents/semantic-kernel.md) | Framework | Microsoft's AI orchestration SDK for .NET, Python, and Java |
| [DSPy](agents/dspy.md) | Framework | Programmatic prompt optimization — programming, not prompting, LMs |
| [LiteLLM](agents/litellm.md) | Infrastructure | Unified API gateway for 100+ LLM providers |
| [Claude Code Router](agents/claude-code-router.md) | Runtime and tools | Local model gateway with a desktop control panel: points Claude Code, Codex, OpenCode, Pi and other coding agents at one loopback endpoint and routes each request across your providers, keys and fallbacks |
| [CC Switch](agents/cc-switch.md) | Runtime and tools | Desktop app that switches the model provider behind Claude Code, Codex, Gemini CLI, OpenCode and other coding CLIs, with an optional local proxy for format conversion and failover and one place for MCP, skills and prompts; not an agent |
| [Langfuse](agents/langfuse.md) | Infrastructure | Open-source agent observability, evals, and prompt management (watches agents, does not run them) |
| [Pydantic AI](agents/pydantic-ai.md) | Framework | Type-safe Python agent framework with structured outputs |
| [Flowise](agents/flowise.md) | Visual builder | Drag-and-drop LLM app and agent builder on top of LangChain |
| [Ruflo](agents/ruflo.md) | Workflow / orchestration layer | Multi-agent orchestration platform for Claude with federation across machines, neural memory, and 100+ specialized agents |
| [Paperclip](agents/paperclip.md) | Workflow / orchestration layer | Self-hosted control plane that runs a team of agents like a company: goal-linked tickets, org chart, budgets, approvals and scheduled routines |
| [CodeGraph](agents/codegraph.md) | Runtime and tools | Pre-indexed code knowledge graph + MCP server for Claude Code, Cursor, Codex CLI, opencode, and Hermes Agent |
| [Trail Code (Graft)](agents/graft.md) | Runtime and tools | Code context written as linked markdown in your repo, wired into eight-plus agents with one command |
| [claude-mem](agents/claude-mem.md) | Runtime and tools | Bolt-on cross-session memory: hooks capture agent activity, a model compresses it, relevant context is injected next session; paid hosted observer optional |
| [Graphify](agents/graphify.md) | Runtime and tools | Turns a codebase plus its docs, PDFs and media into a provenance-tagged knowledge graph that agents query through a skill, CLI or local MCP server |
| [Understand Anything](agents/understand-anything.md) | Runtime and tools | Has your coding agent build a knowledge graph of a codebase (summaries, architectural layers, guided tours) that people explore in a local dashboard and agents query through skills or an MCP server |
| [Browser Use](agents/browser-use.md) | Browser agent | Gives an agent a real browser — opens pages, clicks, types, fills forms |
| [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | Build-your-own system | AutoGen's successor; production multi-agent workflows across Python, .NET, and Go |
| [CLI-Anything](agents/cli-anything.md) | Runtime and tools | Auto-generates Click-based CLIs for arbitrary software so agents can drive non-API apps |

</details>

<details>
<summary><strong>Models and skills</strong> (11 entries)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [Claude Fable 5.2](agents/claude-fable-5.md) | Frontier agentic model | Anthropic's Mythos-class ceiling — the model you spend credits on, refreshed Nov 9 2026 |
| [Claude Opus 5](agents/claude-opus-5.md) | Frontier agentic model | The Opus tier below Fable; Claude Code's default Opus until Opus 5.5 replaced it on Sept 22 (Sonnet 5.5 became the default Sonnet on Sept 28) |
| [GPT-6 Astra](agents/gpt-6-astra.md) | Frontier agentic model | OpenAI's current ceiling (Sept 3 2026), shipped to the public in a restricted version |
| [GPT-5.5](agents/gpt-5.5.md) | Frontier agentic model | OpenAI's spring 2026 model, kept as the lineage reference through GPT-5.6 to Astra |
| [Kimi K3](agents/kimi-k3.md) | Open-weights agentic model | First open 3T-class model — 2.8T params, native vision, 1M context, custom licence |
| [GLM-5.3](agents/glm-5.md) | Open-weights agentic model | Strongest open-weights coding model on vendor numbers, Apache-2.0 — and ungated cyber capability |
| [DeepSeek V4](agents/deepseek-v4.md) | Open-weights agentic model | MIT at 1.6T params; SWE-bench Verified 80.6, reproducible because the weights are open |
| [Qwen3-Coder](agents/qwen3-coder.md) | Open-weights agentic model | The one that fits — ~3B activated of 80B, 256K→1M context, runs where you are |
| [Superpowers](agents/superpowers.md) | Agentic skills framework | Methodology and composable skills layer that plugs into Claude Code, Codex, Cursor, and other agents |
| [ECC](agents/ecc.md) | Agentic skills framework | Cross-harness plugin bundling 327 skills, 72 subagents, enforcement hooks, a memory vault and the AgentShield config scanner; Claude Code first |
| [gstack](agents/gstack.md) | Agentic skills framework | Review, QA, a destructive-command guard and evidence-carrying PRs as skills plus hooks for Claude Code and Codex CLI (experimental on nine more hosts), with published A/B evals and a list of cut skills |

</details>
<details>
<summary><strong>Consumer personal agents</strong> (13 products)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | Consumer personal agent | OpenAI's always-on agent in ChatGPT — GPT-6 Astra, its own cloud computer, reachable in Slack, Teams and by call; Pro only, not in Europe |
| [Skydive](agents/openai-skydive.md) | Consumer personal agent | OpenAI's real-time computer use in the ChatGPT desktop app for macOS — it works your own Mac while you watch and steer by voice or text; Pro outside the EEA, UK and Switzerland, and Business Premium |
| [Gemini Task](agents/gemini-task.md) | Consumer personal agent | The Gemini app's agent mode (formerly Spark) — scheduled work across Google Workspace and Chrome, with a published confirmation list |
| [Claude (Cowork)](agents/claude-cowork.md) | Consumer personal agent | Cowork merged into the Claude app — tasks that schedule and keep running in an isolated cloud session, three named approval modes |
| [Claude Duet](agents/claude-duet.md) | Consumer personal agent | Anthropic's separate proactive-agent app: morning brief, checks your accounts every few hours, own VM, approval before it sends, pays, signs or deletes; US waitlist |
| [Muse (Meta)](agents/meta-muse.md) | Consumer personal agent | Meta's errand agent in its own app and WhatsApp — a dedicated cloud VM, one-time card payments, US limited testing, open in Singapore |
| [Grok Bot](agents/grok-bot.md) | Consumer personal agent | xAI's team of always-on Bots sharing one cloud computer in Cursor's cloud, with saved skills on a schedule |
| [Cue (Manus)](agents/manus-cue.md) | Consumer personal agent | Manus's personal-agent app where each agent has its own email, phone number, wallet and computer; invite-only early access |
| [Doubao](agents/doubao.md) | Consumer personal agent | ByteDance's assistant with a work-task mode and a phone-OS assistant that operates other apps on partner phones (Beta) |
| [Qwen app](agents/qwen-app.md) | Consumer personal agent | Alibaba's consumer app turned errand agent — deliverables, scheduled tasks, food, hotels and government services |
| [AutoGLM](agents/autoglm.md) | Consumer personal agent | Zhipu's phone-use agent: a free app on cloud phones, plus the Apache-2.0 Open-AutoGLM framework for your own phone |
| [Yuanbao](agents/yuanbao.md) | Consumer personal agent | Tencent's free assistant with a Hy3 Agent feature that delivers office files — the consumer end of WorkBuddy's model family |
| [Today](agents/today-ai.md) | Consumer personal agent | A personal AI assistant built on memory and proactive help: morning and evening briefings, scheduled tasks, cloud computers and a Chrome extension; China-edition data kept in mainland China in principle, plus an international edition |

</details>

## Example Reading Paths

If you are still deciding where to begin, use one of these quick routes and then branch out.

| If you sound like this... | Follow this path | What it helps you answer |
| --- | --- | --- |
| I want a day-to-day coding agent and need to choose terminal vs editor | [Aider](agents/aider.md) → [Claude Code](agents/claude-code.md) → [terminal coding CLI comparison](comparisons/coding-cli-agents.md) → [Cursor](agents/cursor.md) → [Cline](agents/cline.md) → [coding automation guide](use-cases/coding-automation.md) | Which vendor CLI fits your model, terminal-first local loop vs editor-led flow vs approval-first control |
| I already like Claude Code or Codex but want stronger orchestration | [Claude Code](agents/claude-code.md) → [oh-my-claudecode](agents/oh-my-claudecode.md) → [Codex](agents/codex.md) → [oh-my-codex](agents/oh-my-codex.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | When the base agent is enough and when a workflow layer actually adds value |
| I want to understand how the 2026 model race changes agent choice | [Claude Fable 5.2](agents/claude-fable-5.md) → [Claude Opus 5](agents/claude-opus-5.md) → [GPT-6 Astra](agents/gpt-6-astra.md) → [Codex](agents/codex.md) → [Claude Code](agents/claude-code.md) → [market events](market-events.md) | How the frontier tiers and the default tier under them shift the capability ceiling, and what it means for product choice |
| I want a dedicated AI IDE instead of stitching tools together | [Cursor](agents/cursor.md) → [Windsurf](agents/windsurf.md) → [GitHub Copilot](agents/github-copilot.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Dedicated AI editor vs ecosystem platform |
| I want to hand off tickets and check back later | [Codex](agents/codex.md) → [Jules](agents/jules.md) → [Devin](agents/devin.md) → [Claude Managed Agents](agents/claude-managed-agents.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Async cloud delegation vs managed background automation |
| I need something open-source or self-hosted | [Aider](agents/aider.md) → [OpenHands](agents/openhands.md) → [Goose](agents/goose.md) → [Hermes Agent](agents/hermes-agent.md) → [capabilities](capabilities/README.md) | Terminal control, open-source execution, and local runtime ownership |
| I am building an internal agent stack, not buying a product | [LangChain](agents/langchain.md) → [LangGraph](agents/langgraph.md) → [capabilities](capabilities/README.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Framework vs runtime vs product boundaries |

## Disclaimer

Star counts and 7-day gains are point-in-time GitHub snapshots taken when the repo is updated; numbers shift quickly between weekly refreshes and small rounding differences are expected. Project descriptions, vendors, and capability summaries reflect public information at the time of writing and may change as projects evolve, get acquired, or pivot. This map is selection guidance — not endorsement, financial advice, or a production-readiness guarantee. Verify against each project's own docs before committing to a choice.