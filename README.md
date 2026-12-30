# AI Agent Map

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](zh/README.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](README.md)
[![Website](https://img.shields.io/badge/WEBSITE-aiagentmap.dev-0891b2?style=for-the-badge&labelColor=0e7490)](https://aiagentmap.dev/en/)
[![License](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](LICENSE)
[![Agent](https://img.shields.io/badge/AGENT-MAP-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md)

<p align="center">
	<a href="https://aiagentmap.dev/en/"><img src="assets/banner-en.svg" alt="AI Agent Map drawn as a transit diagram: five colored lines, one per decision, radiate from a central title; each station is a route with its profile count and up to two sample projects, beside a board of this week's top star gains" width="100%" /></a>
</p>

AI Agent Map is a practical, visual-first guide for comparing mainstream AI agents, agent platforms, runtimes, and orchestration tools.

The goal is simple: help readers get to a sensible shortlist faster.

**Prefer to click through it?** [aiagentmap.dev](https://aiagentmap.dev/en/) is built from this repo and works on phones too, with no account needed.

| On the website | What you can do |
| --- | --- |
| [Find an agent](https://aiagentmap.dev/en/agents/) | Search by name and filter by route or open source |
| [Compare](https://aiagentmap.dev/en/compare/) | Put two or three agents side by side and share the link |
| [Open source](https://aiagentmap.dev/en/open-source/) | See open-source projects by use, each with its licence |
| [Trending](https://aiagentmap.dev/en/heat/) | See which projects gained the most stars this week |

Missing an agent, or built one? [Suggest it](CONTRIBUTING.md#suggest-an-agent). Listing is free.

## What This Repo Is For

- The agent landscape is crowded.
- Many resources explain ideas, but not fit, anti-fit, or operating cost.
- People usually need a comparison layer, not another pile of links.

This repo stays focused on selection: what a system is good at, where it breaks down, and what kind of operator cost comes with it.

## Where To Start

<p align="center">
  <img src="assets/decision-en.svg" alt="Decision chart: use an agent or build one, where it runs, how you work, and which coding agents to start with. The same picks are linked in the coding automation guide" width="100%" />
</p>

The chart covers coding agents; the [coding automation guide](use-cases/coding-automation.md#quick-start) links every pick. For anything else, start from your question:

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

> **Last updated:** 2026-12-23 · **Snapshot window:** 2026-12-16 → 2026-12-23 (gain since last update: **7 calendar days**, about 6.84 by fetch time against 7.31 last window, so comparisons below use elapsed time) · **Star counts:** checked at update time

<p align="center">
  <img src="assets/heat-gain-en.svg" alt="Stars gained this week by the top 10 repos, colored by layer (horizontal bars)" width="100%" />
</p>

Project names link to the upstream GitHub repo. When this map has a written profile, it is linked separately in the "Map status" column.

| Rank | Project | Current stars | Snapshot gain | Map status | How to read it |
| --- | --- | --- | --- | --- | --- |
| #1&nbsp;(=) | [Orca](https://github.com/stablyai/orca) | 206.8k | +18,559 | In scope · [profile](agents/orca.md) | **Holds #1 for a sixth window**, flat on elapsed time (−3%) at about 18,994 a week, about 12,117 a week ahead of #2. Only mattpocock/skills' nine straight #1s (06-24 → 08-27) is longer. **Past 200k** (206,760). Eight desktop releases (`v1.4.313`–`v1.4.320`) and six mobile pre-releases |
| #2&nbsp;(=) | [T3 Code](https://github.com/pingdotgg/t3code) | 109.3k | +6,720 | In scope · [profile](agents/t3-code.md) | Holds #2 but slows **17%** on elapsed time (about 6,877 a week) in its third measured window. **Past 105k** (109,332). One stable release (`v0.1.17`) plus 30 pre-releases |
| #3&nbsp;(=) | [mattpocock/skills](https://github.com/mattpocock/skills) | 355.8k | +6,612 | Watchlist (Skills Wave) | Up **17%** on elapsed time (about 6,767 a week). Its lead over [Superpowers](agents/superpowers.md) grows to **13,210** (355,848 against 342,638) from 10,195. **Past 355k**. Four commits, no release |
| #4&nbsp;(↑) | [Superpowers](https://github.com/obra/superpowers) | 342.6k | +3,597 | In scope · [profile](agents/superpowers.md) | Flat on elapsed time (−1%), and up two seats because ECC and Hermes Agent slowed. No commit or release in the window. **Past 340k** (342,638) |
| #5&nbsp;(↓) | [ECC](https://github.com/affaan-m/ECC) | 327.2k | +3,371 | In scope · [profile](agents/ecc.md) | Down **11%** on elapsed time (about 3,450 a week), its second slower window in a row, while work on main continues: 396 commits, still no release since `v2.2.3` (Oct 1). **Past 325k** (327,174) |
| #6&nbsp;(↑) | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 299.1k | +3,119 | In scope · [profile](agents/deepseek-harness.md) | Flat on elapsed time (−3%) after last window's speed-up, in its 16th straight window on the board. Two pre-releases toward `dsh-v0.3.0` (`rc.4`, `rc.5`). **918 short of 300k** (299,082) |
| #7&nbsp;(↑) | [Graphify](https://github.com/Graphify-Labs/graphify) | 164.2k | +2,563 | In scope · [profile](agents/graphify.md) | Flat on elapsed time (−4%). Two releases (`v0.9.131`, `v0.9.132`); the first redacts secrets from document text before it reaches an extraction backend |
| #8&nbsp;(↑) | [anthropics/skills](https://github.com/anthropics/skills) | 211.1k | +2,485 | Watchlist (Skills Wave) | Flat on elapsed time (+4%). One commit (Dec 22), which updates its `claude-api` skill for Opus 5.6 and Sonnet 5.6. **Past 210k** (211,125) |
| #9&nbsp;(↓) | [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 275.6k | +2,184 | In scope · [profile](agents/hermes-agent.md) | Down **41%** on elapsed time (about 2,235 a week), giving back most of its post-1.0 jump (#5 → #9). Three patch releases (`v1.0.6`–`v1.0.8`) plus canary builds. **Past 275k** (275,619) |
| #10&nbsp;(new) | [OpenCode](https://github.com/anomalyco/opencode) | 235.5k | +1,978 | In scope · [profile](agents/opencode.md) | **Back on the board** for the first time since 11-04, up **33%** on elapsed time (about 2,024 a week), in the window `v2.6.0` (Dec 17) replaced Electron with a native Rust desktop app. Seven releases (`v2.6.0`–`v2.6.7`, with no `v2.6.2`). **Past 235k** (235,494) |

- Heat is useful for discovery, not for selection by itself.
- **Window length.** Fetches were about **6.84 days** apart (Dec 16 15:48 → Dec 23 11:57 UTC) against **7.31** last window. Every comparison below uses elapsed time; the table shows raw gains over 7 calendar days, and single-digit changes count as flat.
- **Like for like, the board was flat.** All ten seats were measured last window too. They ran about 52,386 a week against about 55,015 (−5%); without Orca, the other nine ran about 33,393 a week against about 35,464 (−6%). The bar for #10 was flat (about 1,916 → about 2,024 a week, +6%). Across the whole field it cooled: of the 79 repos measured in both windows, **33 accelerated and 46 slowed** (OpenClaw is left out).
- **[Orca](agents/orca.md) holds #1 for a sixth window**, flat (−3%) at about 18,994 a week, after four faster windows in a row. Only mattpocock/skills' nine-window run (06-24 → 08-27) is longer. It passed 200k.
- **[T3 Code](agents/t3-code.md) holds #2 on a slower window** (−17%, about 6,877 a week); mattpocock/skills, up 17%, is about 110 a week behind it.
- **[OpenCode](agents/opencode.md) returns at #10** (+33%), its first seat since 11-04, in the window its desktop app dropped Electron. **[Hermes Agent](agents/hermes-agent.md) slows 41%**, giving back most of its post-1.0 jump, and falls from #5 to #9; [DeepSeek Harness](agents/deepseek-harness.md) holds flat (−3%) at #6. [CLI-Anything](agents/cli-anything.md) leaves after four windows (−26%, 14th), still with no commit since Sep 22.
- **The skills collections split again.** mattpocock/skills sped up 17%; [Superpowers](agents/superpowers.md) (−1%) and anthropics/skills (+4%) held flat; [ECC](agents/ecc.md) slowed another 11% while 396 commits landed on main.
- **Seats: skills four, infra three, agents three.** Infra drops to **three** (#1, #2, #7) after four windows at four. Agents rise to **three**, the most since 11-04: [DeepSeek Harness](agents/deepseek-harness.md) at #6, [Hermes Agent](agents/hermes-agent.md) at #9 and [OpenCode](agents/opencode.md) at #10. Skills hold **four** (#3, #4, #5, #8), all general collections for a **ninth** straight window.
- **The long runs.** Superpowers and mattpocock/skills extend to 31 straight windows each, DeepSeek Harness to 16, anthropics/skills to 9, Orca, ECC and Graphify to 7 each (all since 11-11), and T3 Code and Hermes Agent to 3 each.
- **Second gains for the eight repos tracked since Dec 9.** They now have a pace to compare: [Paradev](agents/paradev.md) rose 25%, [Understand Anything](agents/understand-anything.md) 23% and [Claude Code Router](agents/claude-code-router.md) 19%; [CC Switch](agents/cc-switch.md) (−2%, 11th for a second window), [gstack](agents/gstack.md) (−5%) and [Rakazo](agents/rakazo.md) (+3%) were flat; [Nod](agents/nod.md) fell 11% and [cc-haha](agents/cc-haha.md) 18%.
- **The model layer: Claude Opus 5.6 and Sonnet 5.6 become Claude Code's defaults the day they ship.** (1) Anthropic released both on Dec 21. [Claude Code](agents/claude-code.md) `v2.1.354` makes them the default Opus and Sonnet "on most plans and providers"; on Enterprise plans the default stays Opus 5.5 for now, and an admin has to turn 5.6 on before anyone can use it; Opus 5.6 requires 30-day data retention unless your organization is cleared for zero data retention. They reached [Copilot](agents/github-copilot.md) the same day. [Pi](agents/pi.md) `v1.11.0` added both but keeps Opus 5.5 as its `anthropic` default. (2) Google released **Gemini Helium** on Dec 18, succeeding Gemini 4 Hydrogen; it is the default for free, AI Plus and trial accounts in [Antigravity](agents/antigravity.md). [Gemini CLI](agents/gemini-cli.md) `v0.74.1` keeps the source default `gemini-2.5-pro`. (3) OpenAI opened **GPT-Ada** to selected partners only, through its new Voyager program and a Copilot private preview (Dec 21). (4) Mistral published **Mistral 5 Flash Preview** open weights (Dec 16). (5) Copilot retired Kimi K3 and MAI-Code-1.1-Flash on Dec 18 as scheduled. Details in [market-events](market-events.md).
- **Replit bought [Cline](agents/cline.md)** (announced Dec 16, the day of the last refresh, which did not record it). The code stays open source under Apache 2.0, but new Cline account sign-ups are closed, and existing Cline credits and ClinePass subscriptions work only until **January 15, 2027**. The announcement mentions no change for people who run Cline on their own provider keys; if you use Cline's own provider, plan the move now.
- **Security: five tracked projects published advisories.** [LiteLLM](agents/litellm.md) published 27 on Dec 16–18, two of them Critical: an unauthenticated takeover of the proxy admin (GHSA-pr9m-xfj5-j534) and a bypass that lets any virtual key read the proxy's credentials (GHSA-6g5v-v6mm-qqfv); 1.108.33, 1.112.9, 1.113.7 and 1.114.1 carry the fixes for both. [eve](agents/eve.md) GHSA-jhmh-wq24-gp3p (Critical): unauthenticated remote code execution in self-hosted deployments on the default local Workflow world; fixed in 0.83.0. [n8n](agents/n8n.md) published seven on Dec 23 (five High, three of which let members run code); fixed in 1.123.112, 2.50.19, 3.7.5 and 3.8.1. [Hermes Agent](agents/hermes-agent.md) GHSA-jhq9-2fj9-wjvq (High) was already fixed in 1.0.1. [LangGraph](agents/langgraph.md) published one Low.
- **No new profile this week; the watchlist grows.** This scan adds [manaflow-ai/cmux](https://github.com/manaflow-ai/cmux) (29.3k), a macOS terminal with tabs and notifications for coding agents; [slopus/happy](https://github.com/slopus/happy) (25.2k, MIT), which runs Claude, Codex and Grok sessions from one app; [openbot-hub/openbot](https://github.com/openbot-hub/openbot) (18.9k), a local desktop app for a team of agents; [google/ax](https://github.com/google/ax) (15.4k, Apache-2.0), Google's agent orchestration runtime; and [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) (33.2k, Apache-2.0), a personal agent with its own virtual machine. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) (41.0k, MIT), a voice and screen agent that calls itself an alternative to [Skydive](agents/openai-skydive.md), was created on Dec 15; this map wants to see more than eight days of history before profiling it. `ccch1mneyyy/dsh-Go` (58.7k last week) now returns 404 and leaves the list. Still uncovered: [multica-ai/multica](https://github.com/multica-ai/multica) (61.5k), [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) (71.6k), [nexu-io/open-design](https://github.com/nexu-io/open-design) (113.2k), [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (223.3k), [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) (32.2k), [openai/openai-agents-python](https://github.com/openai/openai-agents-python) (31.5k), [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (21.4k), [HKUDS/DeepCode](https://github.com/HKUDS/DeepCode) (16.9k), [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) (16.1k), [microsoft/FreeHand](https://github.com/microsoft/FreeHand) (14.3k), [wangzan101/Mika](https://github.com/wangzan101/Mika) (12.1k), [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (10.4k), [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) (9.6k), [Tencent/LoopForge](https://github.com/Tencent/LoopForge) (7.1k), [simplexai-labs/linger](https://github.com/simplexai-labs/linger) (7.0k). The other large hits were single skills, proxies or out of scope.
- Milestones, checked against the raw counts rather than the rounded column (5k steps above 100k, 1k steps below): [mattpocock/skills](https://github.com/mattpocock/skills) **350k and 355k**, [Superpowers](agents/superpowers.md) **340k**, [ECC](agents/ecc.md) **325k**, [Hermes Agent](agents/hermes-agent.md) **275k**, [OpenCode](agents/opencode.md) **235k**, [n8n](agents/n8n.md) **215k**, [anthropics/skills](https://github.com/anthropics/skills) **210k**, [Orca](agents/orca.md) **190k, 195k, 200k and 205k**, [Claude Code](agents/claude-code.md) **160k**, [gstack](agents/gstack.md) **145k**, [T3 Code](agents/t3-code.md) **105k**; and [Understand Anything](agents/understand-anything.md) **97k**, [OpenHands](agents/openhands.md) **96k**, [Ruflo](agents/ruflo.md) **85k**, [CLI-Anything](agents/cli-anything.md) **75k**, [CrewAI](agents/crewai.md) **62k**, [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) **61k**, [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) **61k**, [Open Code Review](agents/open-code-review.md) **60k**, [Goose](agents/goose.md) **58k**, [herdr](agents/herdr.md) **56k**, [anthropics/financial-services](https://github.com/anthropics/financial-services) **42k**, [agentmemory](https://github.com/rohitg00/agentmemory) **31k**, [jcode](agents/jcode.md) **23k**, [SWE-agent](agents/swe-agent.md) **21k**, [Rakazo](agents/rakazo.md) **12k**, [TrueForge](agents/trueforge.md) **7k**. Near misses: [Langfuse](agents/langfuse.md) is **27 short** of 39k, [nanobot](agents/nanobot.md) 56 short of 51k, [CodeGraph](agents/codegraph.md) 61 short of 81k, [Nod](agents/nod.md) 66 short of 8k, [jcode](agents/jcode.md) 143 short of 24k and [DeepSeek Harness](agents/deepseek-harness.md) 918 short of 300k.
- [OpenClaw](agents/openclaw.md) remains the absolute leader at 396.7k stars (+353, flat on elapsed time at −7%); it is profiled but stays out of the gain-ranked table because reliable week-over-week deltas for a project this large are noisy.

<details>
<summary>More window notes: skills-wave share, OpenClaw, and everything growing outside the top 10</summary>

- The `.claude/skills` wave **holds four of the top ten**: #3, #4, #5 and #8, all general collections for a ninth straight window. Policy unchanged: curated collections are tracked as Skills Wave entries and compared on the [Agent Skills](comparisons/agent-skills.md) page; the framework end is profiled through [Superpowers](agents/superpowers.md) and [ECC](agents/ecc.md).
- Just off the table, on elapsed time: [CC Switch](agents/cc-switch.md) 163.4k (+1,620) at 11th, flat (−2%); [Paperclip](agents/paperclip.md) 123.9k (+1,525) at 12th, flat (−7%); [Pi](agents/pi.md) 128.8k (+1,393) at 13th, up 42%; [CLI-Anything](agents/cli-anything.md) 75.5k (+1,378) at 14th, down 26%; [jcode](agents/jcode.md) 23.9k (+1,216) at 15th, up 475%; [gstack](agents/gstack.md) 145.5k (+1,181) at 16th, flat (−5%); [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 126.4k (+1,149) at 17th, down 23%; [Codex CLI](agents/codex.md) 139.8k (+987) at 18th, flat (0%); [claude-mem](agents/claude-mem.md) 123.9k (+812) at 19th, flat (+7%); [Understand Anything](agents/understand-anything.md) 97.4k (+798) at 20th, up 23%. OpenClaw is excluded from the board, so these off-board positions are counted the same way.
- **One off-board jump without a clear cause.** [jcode](agents/jcode.md) gained +1,216, 5.7 times last window's pace, in a week with ten releases between Dec 17 and 19; this map found no first-party explanation, so read it as a spike until a second window confirms it. [Open Code Review](agents/open-code-review.md) regained 47% and passed 60k, [CodeGraph](agents/codegraph.md) rose 68% and [Ruflo](agents/ruflo.md) fell 35%. The two science collections are 94 apart, academic-research-skills ahead (61,570 against 61,476). [QwenPaw](agents/qwenpaw.md) grew again (+269) after losing 196; [MiMoCode](agents/mimocode.md) lost 5, the only tracked repo to shrink.
- Continuing to grow but outside the top 10 by gain (raw figures, 7 calendar days): [CC Switch](agents/cc-switch.md) 163.4k (+1,620), [Paperclip](agents/paperclip.md) 123.9k (+1,525), [Pi](agents/pi.md) 128.8k (+1,393), [CLI-Anything](agents/cli-anything.md) 75.5k (+1,378), [jcode](agents/jcode.md) 23.9k (+1,216), [gstack](agents/gstack.md) 145.5k (+1,181), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 126.4k (+1,149), [Codex CLI](agents/codex.md) 139.8k (+987), [claude-mem](agents/claude-mem.md) 123.9k (+812), [Understand Anything](agents/understand-anything.md) 97.4k (+798), [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 61.5k (+750), [Claude Code](agents/claude-code.md) 160.2k (+734), [n8n](agents/n8n.md) 215.0k (+700), [Open Code Review](agents/open-code-review.md) 60.2k (+692), [TradingAgents](https://github.com/TauricResearch/TradingAgents) 127.1k (+661), [CodeGraph](agents/codegraph.md) 80.9k (+638), [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 61.6k (+633), [herdr](agents/herdr.md) 56.2k (+613), [oh-my-pi](agents/oh-my-pi.md) 41.8k (+593), [Ruflo](agents/ruflo.md) 85.0k (+546), [Browser Use](agents/browser-use.md) 124.2k (+503), [OpenHands](agents/openhands.md) 96.2k (+500), [Rakazo](agents/rakazo.md) 12.5k (+494), [Paseo](agents/paseo.md) 28.7k (+488), [LiteLLM](agents/litellm.md) 65.6k (+440), [TrueForge](agents/trueforge.md) 7.4k (+400), [Goose](agents/goose.md) 58.1k (+355), [Nod](agents/nod.md) 7.9k (+318), [LangGraph](agents/langgraph.md) 46.7k (+300), [Langfuse](agents/langfuse.md) 39.0k (+270), [anthropics/financial-services](https://github.com/anthropics/financial-services) 42.2k (+269), [QwenPaw](agents/qwenpaw.md) 38.7k (+269), [LangChain](agents/langchain.md) 151.1k (+259), [CrewAI](agents/crewai.md) 62.2k (+218), [DeerFlow](agents/deer-flow.md) 86.7k (+203), [mini-swe-agent](agents/mini-swe-agent.md) 10.8k (+197), [Paradev](agents/paradev.md) 17.7k (+184), [Gemini CLI](agents/gemini-cli.md) 110.2k (+168), [nanobot](agents/nanobot.md) 50.9k (+154), [AutoGPT](agents/autogpt.md) 188.7k (+145), [Qwen Code](agents/qwen-code.md) 31.5k (+131), [agentmemory](https://github.com/rohitg00/agentmemory) 31.1k (+108), [Cline](agents/cline.md) 72.3k (+106), [CowAgent](agents/cowagent.md) 48.5k (+103), [OpenHuman](agents/openhuman.md) 43.3k (+103), [LlamaIndex](agents/llamaindex.md) 53.4k (+103), [ZeroClaw](agents/zeroclaw.md) 33.9k (+98), [Omnigent](agents/omnigent.md) 11.9k (+90), [Aider](agents/aider.md) 50.6k (+88), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.5k (+83), [Grok Build](agents/grok-build.md) 28.4k (+78), [Claude Code Router](agents/claude-code-router.md) 38.7k (+76), [12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.8k (+63), [Letta (MemGPT)](agents/memgpt.md) 25.8k (+62), [ZCode](agents/zcode.md) 9.3k (+60), [Trail Code (Graft)](agents/graft.md) 11.9k (+57), [cc-haha](agents/cc-haha.md) 15.9k (+57), [QM](agents/qm.md) 16.7k (+52), [NanoClaw](agents/nanoclaw.md) 31.3k (+46), [CodeWhale](agents/codewhale.md) 41.3k (+38), [eve](agents/eve.md) 6.3k (+37), [Continue](agents/continue.md) 36.7k (+33), [Open Interpreter](agents/open-interpreter.md) 69.1k (+32), [Kimi Code](agents/kimi-code.md) 8.5k (+29), [SWE-agent](agents/swe-agent.md) 21.0k (+25), [OpenHarness](agents/openharness.md) 16.3k (+13), [Flowise](agents/flowise.md) 55.6k (+4), [CoStrict](agents/costrict.md) 4.5k (+3)

</details>

### Ranking Trend

How the weekly top 10 has shifted over the last 12 windows. Each line is one project; a break means it fell off the board that week:

<p align="center">
  <img src="assets/heat-trend-en.svg" alt="Weekly heat ranking trend (bump chart)" width="100%" />
</p>

And every window since tracking began, read as seats per layer — the quantitative version of the skills-wave story the bullets tell in prose:

<p align="center">
  <img src="assets/heat-composition-en.svg" alt="Weekly top-10 composition by layer (stacked bars)" width="100%" />
</p>

Full stock rankings by category — agents, agent infra, skills, and their verticals, sorted by total stars — live in [rankings/](rankings/README.md).

## Beyond The Rank

How many projects in each group treat a capability as a core strength, counted from the matrix. **Memory** is the scarcest: 13 of 96 scored projects, with **human approval** next at 14. [How memory works in 20 of them](capabilities/memory-records.md), checked against their code.

<p align="center">
  <img src="assets/capability-heatmap-en.svg" alt="Core strengths by agent group and capability dimension (heatmap)" width="100%" />
</p>

Popularity tells you what to look at. These six pages tell you what to pick:

- **[Capability matrix](capabilities/matrix.md)** — every project scored side by side (●/◐/○/—) across the nine shared [capability dimensions](capabilities/README.md), grouped by route. The answer to "for this capability, who treats it as a core strength."
- **[Benchmarks & billing](comparisons/benchmarks-and-billing.md)** — frontier-model capability, plus how each coding agent bills. Since the model layer went tiered and metered, "which tier for this task" is the selection decision. This map does not list or compare prices.
- **[Memory approaches](comparisons/memory-approaches.md)** — seven different things projects mean by "has memory," from self-editing stores to passive semantic recall, and which to pick for what you need to persist.
- **[Consumer personal agents](comparisons/personal-agents.md)** — the agents you hand your day to — ChatGPT dots, Skydive, Gemini Task, Claude, Muse, Grok Bot, Cue, Doubao, Qwen, AutoGLM, Yuanbao, Today — compared on facts and control rather than popularity, because closed products have no public number to rank by.
- **[Agent Skills](comparisons/agent-skills.md)** — what a skill is, which agents load one, and the five largest collections and frameworks (mattpocock/skills, Superpowers, ECC, anthropics/skills, addyosmani/agent-skills) compared on kind, footprint, maintainer and license, plus what to check before installing someone else's. Collections are compared here rather than profiled.
- **[Observability & evaluation](comparisons/observability-and-evals.md)** — the layer under everything above: once an agent runs unattended, failure stops looking like a crash and starts looking like silent quality drift. Compares [Langfuse](agents/langfuse.md), Opik, Phoenix, Helicone, LangSmith and others — and untangles the four different things "open source" means in that field.

## Market Pulse

The three structural stories shaping selection right now — full records with dates and sources live in [market-events.md](market-events.md):

- **The `.claude/skills` wave holds four seats, and mattpocock/skills still leads Superpowers** (May 2026 → ongoing): curated skill collections and skills frameworks have held between two and six of the weekly heat top 10 for seven months, and the count rotates rather than sitting still: 6/10, then 2/10, 3/10, 4/10, 5/10, 3/10, 4/10 for four windows, 5/10 for two (2026-11-11 and 11-18, the first times all five seats were general collections), 4/10 on 2026-11-25, 5/10 on 2026-12-03, and **4 of 10** on 2026-12-09, 12-16 and again now (2026-12-23): [mattpocock/skills](https://github.com/mattpocock/skills), [ECC](agents/ecc.md), [Superpowers](agents/superpowers.md) and [anthropics/skills](https://github.com/anthropics/skills), all general collections. mattpocock (355,848) leads Superpowers (342,638) by 13,210, so the largest collection this map tracks is a personal directory, the key-person risk this map has flagged since June; the lead widened again this window (6,612 against 3,597). ECC (327,174) is third. This map profiles the framework end through Superpowers and ECC, and compares collections on the [Agent Skills](comparisons/agent-skills.md) page.
- **The model ladder now has every rung filled at both vendors, and Google has a new top**: [Claude Fable 5.2](agents/claude-fable-5.md) (Nov 9), OpenAI's **GPT-6.3 Astra** (Dec 11, the latest of the [GPT-6 Astra](agents/gpt-6-astra.md) line that began Sept 3) and Google's **Gemini 4 Carbon** (announced Oct 28, on the Gemini API Nov 10) sit at the top; below them are **Opus 5.6** and the mid tier **Sonnet 5.6** (both Dec 21, now Claude Code's default Opus and Sonnet on most plans, replacing the 5.5 pair), OpenAI's **GPT-6.2 Sol** (Nov 17, Codex's default from Nov 20 until **GPT-6.3 Astra**, released Dec 11, replaced it the same day), and the lowest tiers, **GPT-6 Luna** (Sept 22) and **Claude Haiku 5.5** (Oct 7). On **Oct 26** OpenAI added **GPT-6.1 Terra**, selectable in Codex but not made a default. Google's **Gemini 4 Argon** opened to the paid API on **Oct 13** and was deprecated on **Dec 1** (since Dec 15 existing projects route to Carbon and new projects cannot call it), and **Gemini 4 Neon** (Nov 18) sits between Carbon and **Gemini Helium** (Dec 18, which succeeds November's Gemini 4 Hydrogen); and Meta released **Muse Wonder** on Oct 12. On the open side, **Kimi K3.1 Pro**'s weights went public by Nov 5, and DeepSeek updated **V4.1-Flash** (`-1214`, Dec 12), and Mistral put out **Mistral 5 Flash Preview** (Dec 16). See [benchmarks & billing](comparisons/benchmarks-and-billing.md).
- **Product boundaries are collapsing upward**: OpenAI merged Codex into the ChatGPT app (July 9), and at DevDay (Sept 29) moved it further off the laptop with reusable cloud environments usable from any device — on the OpenAI side, "which coding agent" keeps turning into "how you use ChatGPT." The bundled default model changed twice in a month: [GPT-6 Astra](agents/gpt-6-astra.md) from `rust-v0.153.4` (Sept 4), then **GPT-6.1 Sol** from `rust-v0.159.1` (Sept 29), carried to the main release line by `rust-v0.161.0` (Oct 7). Since `0.162.0` (Oct 8) the TUI also follows the server's model default, so the effective default can change without a release, and on **Oct 14** OpenAI retired GPT-5.5 from Codex and ChatGPT for ChatGPT sign-in. The run of windows with no tracked coding agent changing a default in a release ended at five on Nov 9, though not at Codex: [Claude Code](agents/claude-code.md) moved its Fable default to 5.2 and [Pi](agents/pi.md) its `anthropic` provider default to Opus 5.5, while Codex's main default stayed GPT-6.1 Sol until **`rust-v0.171.0` (Nov 20) made it GPT-6.2 Sol**, the same day [Pi](agents/pi.md) `v1.6.0` did the same for its OpenAI providers, and **`rust-v0.177.3` (Dec 11) moved it again, to GPT-6.3 Astra**, the day that model reached the API. Claude Code did the same on **Dec 21** (`v2.1.354`), moving its Opus and Sonnet defaults to 5.6 on release day. Ownership moves too: Replit bought [Cline](agents/cline.md) on Dec 16. If you run Codex on defaults, pin the model id anyway — and know that a pinned model can be retired under you; the product will not hold either still for you. Approvals moved too, three times in two weeks: `rust-v0.175.0` (Dec 9) sent approval prompts in eligible workspace-write sessions to an automatic reviewer, `rust-v0.176.0` (Dec 10) sent them back to you, and **`rust-v0.180.0` (Dec 23)** made the automatic reviewer the default again; set `approvals_reviewer` to choose for yourself. See [Codex](agents/codex.md).

## The First Cut Of The Map

<p align="center">
  <img src="assets/route-map-en.svg" alt="The AI Agent Map — 16 routes grouped into five decisions" width="100%" />
</p>

| Route | Representative projects | Typical user |
| --- | --- | --- |
| Direct execution | [Claude Code](agents/claude-code.md), [Aider](agents/aider.md), [Codex](agents/codex.md), [Kimi Code](agents/kimi-code.md), [MiMoCode](agents/mimocode.md), [CodeWhale](agents/codewhale.md), [ZCode](agents/zcode.md), [CodeBuddy](agents/codebuddy.md), [OpenCode](agents/opencode.md), [Gemini CLI](agents/gemini-cli.md), [Qwen Code](agents/qwen-code.md), [Grok Build TUI](agents/grok-build.md), [Devin](agents/devin.md), [Jules](agents/jules.md), [oh-my-pi](agents/oh-my-pi.md), [cc-haha](agents/cc-haha.md) | Someone who wants to hand a concrete coding task to an agent (see the [terminal coding CLI comparison](comparisons/coding-cli-agents.md)) |
| Agent harness framework | [DeepSeek Harness](agents/deepseek-harness.md), [Pi](agents/pi.md), [jcode](agents/jcode.md), [OpenHands](agents/openhands.md), [SWE-agent](agents/swe-agent.md), [mini-swe-agent](agents/mini-swe-agent.md), [OpenHarness](agents/openharness.md), [QM](agents/qm.md), [Omnigent](agents/omnigent.md), [TrueForge](agents/trueforge.md) | Someone who wants to own the agent loop, tool surface, and permissions instead of inheriting a vendor's product — Omnigent extends this to running *several* harnesses under one layer, and QM to one agent shared by a whole company (see the [harness comparison](comparisons/agent-harness-frameworks.md)) |
| Frontier agentic model | [Claude Fable 5.2](agents/claude-fable-5.md), [Claude Opus 5](agents/claude-opus-5.md), [GPT-6 Astra](agents/gpt-6-astra.md), [GPT-5.5](agents/gpt-5.5.md) | Someone choosing which model to wire into their own agent system or evaluating the capability ceiling of Anthropic / OpenAI surfaces — the ceilings (Fable 5.2, Astra) and the tier you actually run under them are separate decisions (Opus 5 was Claude Code's default Opus until Opus 5.5 replaced it on Sept 22; since Dec 21 the defaults on most plans are Opus 5.6 and Sonnet 5.6) |
| Open-weights agentic model | [Kimi K3](agents/kimi-k3.md), [GLM-5.3](agents/glm-5.md), [DeepSeek V4](agents/deepseek-v4.md), [Qwen3-Coder](agents/qwen3-coder.md) | Someone who wants frontier-class capability on weights they host and licence themselves — a different decision from picking between the closed ceilings |
| Agentic skills framework | [Superpowers](agents/superpowers.md), [ECC](agents/ecc.md), [gstack](agents/gstack.md) | Someone who wants a methodology + composable skills layer that plugs into Claude Code, Codex, Cursor, and similar agents |
| Workflow / orchestration layer | [oh-my-claudecode](agents/oh-my-claudecode.md), [oh-my-codex](agents/oh-my-codex.md), [Ruflo](agents/ruflo.md), [Orca](agents/orca.md), [Paperclip](agents/paperclip.md), [T3 Code](agents/t3-code.md), [Paseo](agents/paseo.md), [herdr](agents/herdr.md), [Paradev](agents/paradev.md), [Alma](agents/alma.md) | Someone who already likes Claude Code or Codex and wants stronger orchestration on top (Ruflo extends this to multi-machine federation and 100+ specialized agents); Orca and Paperclip coordinate many different agents at once |
| Editor-centric AI workflow | [Grok Build desktop app (formerly Cursor)](agents/cursor.md), [Devin Desktop](agents/windsurf.md), [Google Antigravity](agents/antigravity.md), [TRAE](agents/trae.md), [Continue](agents/continue.md) | Someone who wants the editor itself to stay central |
| Review-first automation | [Cline](agents/cline.md), [GitHub Copilot](agents/github-copilot.md), [Automagik Genie](agents/froge-code.md), [CoStrict](agents/costrict.md), [Open Code Review](agents/open-code-review.md) | Someone who wants review and human control to stay central (CoStrict adds enterprise strict-workflow + private deployment; Open Code Review is review only, tuned for precision in CI) |
| Managed background path | [Claude Managed Agents](agents/claude-managed-agents.md) | Someone who needs scheduled, cloud, or detached Anthropic workflows |
| Consumer personal agent | [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md), [Claude (Cowork)](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse (Meta)](agents/meta-muse.md), [Instinct](agents/instinct.md), [Grok Bot](agents/grok-bot.md), [Cue (Manus)](agents/manus-cue.md), [Doubao](agents/doubao.md), [Qwen app](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [Yuanbao](agents/yuanbao.md), [Today](agents/today-ai.md) | Someone who wants to hand errands, inboxes, bookings or their phone to an agent sold as a product rather than run as software (see the [personal agents comparison](comparisons/personal-agents.md)) |
| General-purpose autonomous agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | Someone who wants autonomous, general-purpose task execution — ml-intern is the ML-specialized variant, while WorkBuddy and Kimi Work aim the same loop at desktop knowledge work rather than repositories |
| Build-your-own system | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md), [OpenAI Agents SDK](agents/openai-agents-sdk.md), [Google ADK](agents/google-adk.md), [Mastra](agents/mastra.md) | Teams building their own agent platform instead of buying one |
| Runtime and tools | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | Teams that need workflow automation, code execution, LLM gateways, agent context infrastructure, agent-driven CLIs, or visual builders |
| Observability and evals | [Langfuse](agents/langfuse.md) | Someone whose agents already run in production and needs to know what they did, what they cost, and whether quality is drifting (see [observability & evaluation](comparisons/observability-and-evals.md)) |
| Browser agent | [Browser Use](agents/browser-use.md) | Someone whose task lives on a website with no API — a different question from how an agent edits files, because it decides what an agent may do as you on the open web |
| Self-hosted / local runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | Users who need on-device privacy, long-running agents, local control, channels, devices, or personal-data life integration |

## Current Mainstream Coverage

122 profiled projects, grouped by what they are. Expand a group, or browse the full route/coverage tables in [agents/](agents/README.md).

<details>
<summary><strong>Coding agents, editors, and orchestration</strong> (43 projects)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [Aider](agents/aider.md) | Direct execution | Terminal-first AI pair programmer close to git; no commits since May 2026 |
| [Claude Code](agents/claude-code.md) | Direct execution | Local and IDE-first coding agent |
| [Claude Managed Agents](agents/claude-managed-agents.md) | Managed background path | Anthropic managed / cloud execution mapping |
| [Codex](agents/codex.md) | Direct execution | Coding agent inside the ChatGPT app, with async cloud delegation |
| [oh-my-claudecode](agents/oh-my-claudecode.md) | Workflow layer | Teams-first orchestration layer on top of Claude Code |
| [oh-my-codex](agents/oh-my-codex.md) | Workflow layer | Stronger workflow, teams, and persistent state around Codex CLI |
| [Orca](agents/orca.md) | Workflow / orchestration layer | Open-source desktop app that runs any CLI coding agent side by side, each in its own git worktree, with review, browser, remote servers, a phone companion and bots that take jobs from chat, Slack or GitHub |
| [T3 Code](agents/t3-code.md) | Workflow / orchestration layer | Open-source control plane that drives Claude Code, Codex and eight more agents (plus any ACP agent) from one server, with desktop, web and phone clients; new threads default to Full access |
| [Paseo](agents/paseo.md) | Workflow / orchestration layer | "Agentic development environment": one daemon runs your existing coding agents in parallel worktrees, with desktop, mobile, web and CLI clients and cross-provider agent-to-agent delegation |
| [herdr](agents/herdr.md) | Workflow / orchestration layer | tmux-like terminal workspace in one Rust binary that tracks whether each pane's agent is working, blocked or idle, with a CLI and socket API to start, prompt and wait on agents |
| [Paradev](agents/paradev.md) | Workflow / orchestration layer | Open-source desktop workspace (formerly Superset) that runs Claude Code, Codex and 20 other CLI agents in parallel worktrees, with diff review and PR merge; its built-in Claude Code and Codex presets skip permission prompts, and automations and cloud workspaces need a paid plan |
| [Alma](agents/alma.md) | Workflow / orchestration layer | Open-source desktop and phone app that shows Claude Code, Codex, Pi and other agents as chats and tells you which one is waiting; also has its own agent. Its own agent asks before risky commands on the desktop, but on the server version it runs its tools without asking by default |
| [Grok Build desktop app (formerly Cursor)](agents/cursor.md) | Editor-centric platform | AI editor spanning local coding, cloud agents, and integrations |
| [GitHub Copilot](agents/github-copilot.md) | Platform | Multi-surface agent platform across VS Code and GitHub |
| [Cline](agents/cline.md) | Review-first execution | Approval-first editor-native coding agent |
| [Devin Desktop](agents/windsurf.md) | AI-native IDE | Formerly Windsurf: an editor with local agents and a link to Devin in the cloud |
| [Google Antigravity](agents/antigravity.md) | Editor-centric AI workflow | Google's agent-first platform: desktop agent app, `agy` CLI, standalone IDE and editor extensions on one Gemini-tuned harness; free weekly tier, closed source |
| [TRAE](agents/trae.md) | Editor-centric AI workflow | ByteDance's AI IDE: VS Code-style IDE with an AI-led SOLO mode, plus an Agent window for parallel, cloud and scheduled tasks; separate international and China editions; chats may train models unless Privacy Mode is on |
| [OpenHands](agents/openhands.md) | Self-hosted control center | Run and automate several coding agents from one UI |
| [Devin](agents/devin.md) | Managed execution | End-to-end managed software engineering execution |
| [Jules](agents/jules.md) | Managed cloud execution | Shuts down December 31, 2026. Google's cloud coding agent |
| [Continue](agents/continue.md) | Editor-centric | Open-source IDE extension with full model freedom |
| [Automagik Genie](agents/froge-code.md) | Review-first automation | Plan, build and independent review inside Claude Code or Codex; a person merges |
| [Pi](agents/pi.md) | Agent harness framework | Minimal terminal coding-agent harness with multi-provider LLM support |
| [jcode](agents/jcode.md) | Agent harness framework | Fast Rust coding agent for many parallel sessions with your own model accounts |
| [CodeWhale](agents/codewhale.md) | Direct execution | Provider-neutral Rust terminal coding agent, 40+ provider routes, DeepSeek still the default (formerly DeepSeek-TUI) |
| [Kimi Code](agents/kimi-code.md) | Direct execution | Moonshot AI's official Kimi-native terminal coding CLI (successor to kimi-cli) |
| [MiMoCode](agents/mimocode.md) | Direct execution | Xiaomi's official MiMo terminal coding agent, with optional memory kept in local files |
| [Grok Build TUI](agents/grok-build.md) | Direct execution | SpaceX's terminal coding agent (`grok`) — Grok and other vendors' models, headless runs, handover to the cloud |
| [CoStrict](agents/costrict.md) | Review-first automation | Enterprise coding agent based on Roo Code, with a strict workflow and AI code review |
| [SWE-agent](agents/swe-agent.md) | Agent harness framework | Research agent from the SWE-bench team, superseded by mini-swe-agent |
| [mini-swe-agent](agents/mini-swe-agent.md) | Agent harness framework | Very small Python agent that the SWE-agent team now recommends |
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
| [Agent Zero](agents/agent-zero.md) | Autonomous agent | Self-hosted agent with its own Linux workspace: terminal, browser and desktop apps |
| [BabyAGI](agents/babyagi.md) | Experimental | Pioneering autonomous agent experiment — educational, not production |
| [Open Interpreter](agents/open-interpreter.md) | Terminal coding agent | Coding agent forked from Codex, for low-cost and open models |
| [Mercury Agent](agents/mercury-agent.md) | Self-hosted multi-channel | Personal agent across desktop, terminal and chat apps, with permission modes and a token budget |
| [ml-intern](agents/ml-intern.md) | Domain-specific autonomous agent | Repository archived, moved into HuggingChat. Hugging Face's autonomous ML engineer — research, code, and ship ML using HF tooling |
| [GenericAgent](agents/generic-agent.md) | Self-evolving autonomous agent | Small-seed agent that grows a personal skill tree on every task |
| [OpenHuman](agents/openhuman.md) | Self-hosted / local runtime | Early-beta assistant with 100+ app connections; memory is hosted by default |
| [Julep](agents/julep.md) | Durable framework | Python agent flows with enforced approval; release candidate, no commits since July 2026 |
| [QM](agents/qm.md) | Agent harness framework | Y Combinator's multiplayer agent for Slack and web — per-person and per-room scopes, self-hosted, runs on Pi |
| [WorkBuddy](agents/workbuddy.md) | General-purpose autonomous agent | Tencent's desktop office agent — the same loop, aimed at documents, decks, and spreadsheets |
| [Kimi Work](agents/kimi-work.md) | General-purpose autonomous agent | Moonshot's desktop knowledge-work agent: mounted folders, browser automation, built-in cron |
| [TrueForge](agents/trueforge.md) | Agent harness framework | Harness-as-a-server — one loop behind an HTTP API, with a chat UI, a TypeScript SDK, and an embeddable UI |
| [DeerFlow](agents/deer-flow.md) | General-purpose autonomous agent | ByteDance's self-hosted "super agent harness": a lead agent with sub-agents, long-term memory, sandboxed execution, chat-app channels and schedules |
| [nanobot](agents/nanobot.md) | Self-hosted / local runtime | Self-hosted personal agent: one gateway behind a WebUI, TUI and 18 chat channels, with Dream memory and cron automations |
| [CowAgent](agents/cowagent.md) | Self-hosted / local runtime | Self-hosted personal agent (formerly chatgpt-on-wechat) for a web console, desktop, phone and eleven IM channels including WeChat, Feishu and DingTalk, with file memory, Deep Dream and Self-Evolution |
| [QwenPaw](agents/qwenpaw.md) | Self-hosted / local runtime | The AgentScope team's self-hosted personal assistant: Console, TUI and desktop app, chat channels from DingTalk to Slack, three-layer ReMe memory and several agents per instance |
| [ZeroClaw](agents/zeroclaw.md) | Self-hosted / local runtime | Self-hosted agent runtime in a single Rust binary: one agent across chat apps, email, voice and webhooks, with `supervised` autonomy by default so medium-risk actions wait for approval |
| [NanoClaw](agents/nanoclaw.md) | Self-hosted / local runtime | Always-on assistant whose small Node host runs each agent session in its own Docker container, on the Claude Agent SDK by default, reached from chat apps |
| [Rakazo](agents/rakazo.md) | Self-hosted / local runtime | Self-hosted team of bots, each with its own Linux computer, memory and routines, in group chats and chat apps; an open-source Grok Bot alternative on your own model |
| [Nod](agents/nod.md) | Self-hosted / local runtime | The n8n team's single-owner personal agent (research preview) with its own sandboxed computer and browser; a server-side trust check asks before any action your own words don't cover |

</details>

<details>
<summary><strong>Frameworks and infrastructure</strong> (29 projects)</summary>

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
| [Semantic Kernel](agents/semantic-kernel.md) | Framework | Microsoft's earlier AI SDK; succeeded by Microsoft Agent Framework, its Java version is rarely updated |
| [DSPy](agents/dspy.md) | Framework | Programmatic prompt optimization — programming, not prompting, LMs |
| [LiteLLM](agents/litellm.md) | Infrastructure | Unified API gateway for 100+ LLM providers |
| [Claude Code Router](agents/claude-code-router.md) | Runtime and tools | Local model gateway with a desktop control panel: points Claude Code, Codex, OpenCode, Pi and other coding agents at one loopback endpoint and routes each request across your providers, keys and fallbacks |
| [CC Switch](agents/cc-switch.md) | Runtime and tools | Desktop app that switches the model provider behind Claude Code, Codex, Gemini CLI, OpenCode and other coding CLIs, with an optional local proxy for format conversion and failover and one place for MCP, skills and prompts; not an agent |
| [Langfuse](agents/langfuse.md) | Infrastructure | Open-source agent observability, evals, and prompt management (watches agents, does not run them) |
| [Pydantic AI](agents/pydantic-ai.md) | Framework | Type-safe Python agent framework with structured outputs |
| [Flowise](agents/flowise.md) | Visual builder | Discontinued in August 2026. Drag-and-drop LLM app and agent builder on top of LangChain |
| [Ruflo](agents/ruflo.md) | Workflow / orchestration layer | Multi-agent orchestration platform for Claude with federation across machines, neural memory, and 100+ specialized agents |
| [Paperclip](agents/paperclip.md) | Workflow / orchestration layer | Self-hosted control plane that runs a team of agents like a company: goal-linked tickets, org chart, budgets, approvals and scheduled routines |
| [CodeGraph](agents/codegraph.md) | Runtime and tools | Pre-indexed code knowledge graph + MCP server for Claude Code, Cursor, Codex CLI, opencode, and Hermes Agent |
| [Trail Code (Graft)](agents/graft.md) | Runtime and tools | Code map as linked markdown files, plus a decision inbox, shared sessions and saved learnings for Claude Code |
| [claude-mem](agents/claude-mem.md) | Runtime and tools | Bolt-on cross-session memory: hooks capture agent activity, a model compresses it, an index of recent work is shown next session; paid hosted observer optional |
| [Graphify](agents/graphify.md) | Runtime and tools | Turns a codebase plus its docs, PDFs and media into a provenance-tagged knowledge graph that agents query through a skill, CLI or local MCP server |
| [Understand Anything](agents/understand-anything.md) | Runtime and tools | Has your coding agent build a knowledge graph of a codebase (summaries, architectural layers, guided tours) that people explore in a local dashboard and agents query through skills or an MCP server |
| [Browser Use](agents/browser-use.md) | Browser agent | Gives an agent a real browser — opens pages, clicks, types, fills forms |
| [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | Build-your-own system | Successor to AutoGen and Semantic Kernel; production multi-agent workflows in Python and .NET, with Go in preview |
| [OpenAI Agents SDK](agents/openai-agents-sdk.md) | Build-your-own system | OpenAI's small agent library for Python and TypeScript, with hand-offs, approvals and sandboxes; run records go to OpenAI by default |
| [Google ADK](agents/google-adk.md) | Build-your-own system | Google's agent framework in five languages, with graph workflows; tuned for Gemini and Google Cloud |
| [Mastra](agents/mastra.md) | Build-your-own system | TypeScript framework for agents in web products: workflows, memory, chat channels and a local test screen |
| [CLI-Anything](agents/cli-anything.md) | Runtime and tools | Ready-made and generated command-line tools so agents can drive desktop software |

</details>

<details>
<summary><strong>Models and skills</strong> (11 entries)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [Claude Fable 5.2](agents/claude-fable-5.md) | Frontier agentic model | Anthropic's Mythos-class ceiling — the model you spend credits on, refreshed Nov 9 2026 |
| [Claude Opus 5](agents/claude-opus-5.md) | Frontier agentic model | The Opus tier below Fable; Claude Code's default Opus until Opus 5.5 replaced it on Sept 22 (on most plans the defaults are now Opus 5.6 and Sonnet 5.6, since Dec 21) |
| [GPT-6 Astra](agents/gpt-6-astra.md) | Frontier agentic model | OpenAI's current ceiling (Sept 3 2026), shipped to the public in a restricted version |
| [GPT-5.5](agents/gpt-5.5.md) | Frontier agentic model | OpenAI's spring 2026 model, kept as the lineage reference through GPT-5.6 to Astra |
| [Kimi K3](agents/kimi-k3.md) | Open-weights agentic model | First open 3T-class model — 2.8T params, native vision, 1M context, custom licence |
| [GLM-5.3](agents/glm-5.md) | Open-weights agentic model | Strongest open-weights coding model on vendor numbers, custom licence — and ungated cyber capability |
| [DeepSeek V4](agents/deepseek-v4.md) | Open-weights agentic model | MIT at 1.6T params; SWE-bench Verified 80.6, reproducible because the weights are open |
| [Qwen3-Coder](agents/qwen3-coder.md) | Open-weights agentic model | The one that fits — ~3B activated of 80B, 256K→1M context, runs where you are |
| [Superpowers](agents/superpowers.md) | Agentic skills framework | Methodology and composable skills layer that plugs into Claude Code, Codex, Cursor, and other agents |
| [ECC](agents/ecc.md) | Agentic skills framework | Cross-harness plugin bundling 327 skills, 72 subagents, enforcement hooks, a memory vault and the AgentShield config scanner; Claude Code first |
| [gstack](agents/gstack.md) | Agentic skills framework | Review, QA, a destructive-command guard and evidence-carrying PRs as skills plus hooks for Claude Code and Codex CLI (experimental on nine more hosts), with published A/B evals and a list of cut skills |

</details>
<details>
<summary><strong>Consumer personal agents</strong> (14 products)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | Consumer personal agent | OpenAI's always-on agent in ChatGPT — GPT-6 Astra, its own cloud computer, reachable in Slack, Teams and by call; Pro only, not in Europe |
| [Skydive](agents/openai-skydive.md) | Consumer personal agent | OpenAI's real-time computer use in the ChatGPT desktop app for macOS — it works your own Mac while you watch and steer by voice or text; Pro outside the EEA, UK and Switzerland, and Business Premium |
| [Gemini Task](agents/gemini-task.md) | Consumer personal agent | The Gemini app's agent mode (formerly Spark) — scheduled work across Google Workspace and Chrome, with a published confirmation list |
| [Claude (Cowork)](agents/claude-cowork.md) | Consumer personal agent | Cowork merged into the Claude app — tasks that schedule and keep running in an isolated cloud session, three named approval modes |
| [Claude Duet](agents/claude-duet.md) | Consumer personal agent | Anthropic's separate proactive-agent app: morning brief, checks your accounts every few hours, own VM, approval before it sends, pays, signs or deletes; US waitlist |
| [Muse (Meta)](agents/meta-muse.md) | Consumer personal agent | Meta's errand agent in its own app and WhatsApp — a dedicated cloud VM, one-time card payments, open in the US, EU, UK, India, Japan and more |
| [Instinct](agents/instinct.md) | Consumer personal agent | An independent personal agent you text or call, over iMessage, RCS, Telegram, Signal or its own apps — bookings, orders and bills; it says it checks with you before purchases; training is on until you opt out |
| [Grok Bot](agents/grok-bot.md) | Consumer personal agent | SpaceX's team of always-on Bots sharing one cloud computer in the cloud of Grok Build (formerly Cursor), with saved skills on a schedule |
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
| I want a day-to-day coding agent and need to choose terminal vs editor | [Claude Code](agents/claude-code.md) → [terminal coding CLI comparison](comparisons/coding-cli-agents.md) → [Grok Build desktop app (formerly Cursor)](agents/cursor.md) → [Cline](agents/cline.md) → [coding automation guide](use-cases/coding-automation.md) | Which vendor CLI fits your model, terminal-first local loop vs editor-led flow vs approval-first control |
| I already like Claude Code or Codex but want stronger orchestration | [Claude Code](agents/claude-code.md) → [oh-my-claudecode](agents/oh-my-claudecode.md) → [Codex](agents/codex.md) → [oh-my-codex](agents/oh-my-codex.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | When the base agent is enough and when a workflow layer actually adds value |
| I want to understand how the 2026 model race changes agent choice | [Claude Fable 5.2](agents/claude-fable-5.md) → [Claude Opus 5](agents/claude-opus-5.md) → [GPT-6 Astra](agents/gpt-6-astra.md) → [Codex](agents/codex.md) → [Claude Code](agents/claude-code.md) → [market events](market-events.md) | How the frontier tiers and the default tier under them shift the capability ceiling, and what it means for product choice |
| I want a dedicated AI IDE instead of stitching tools together | [Grok Build desktop app (formerly Cursor)](agents/cursor.md) → [Devin Desktop](agents/windsurf.md) → [GitHub Copilot](agents/github-copilot.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Dedicated AI editor vs ecosystem platform |
| I want to hand off tickets and check back later | [Codex](agents/codex.md) → [Devin](agents/devin.md) → [Claude Managed Agents](agents/claude-managed-agents.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Async cloud delegation vs managed background automation |
| I need something open-source or self-hosted | [OpenCode](agents/opencode.md) → [OpenHands](agents/openhands.md) → [Goose](agents/goose.md) → [Hermes Agent](agents/hermes-agent.md) → [capabilities](capabilities/README.md) | Terminal control, open-source execution, and local runtime ownership |
| I am building an internal agent stack, not buying a product | [LangChain](agents/langchain.md) → [LangGraph](agents/langgraph.md) → [capabilities](capabilities/README.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Framework vs runtime vs product boundaries |

## Disclaimer

Star counts and 7-day gains are point-in-time GitHub snapshots taken when the repo is updated; numbers shift quickly between weekly refreshes and small rounding differences are expected. Project descriptions, vendors, and capability summaries reflect public information at the time of writing and may change as projects evolve, get acquired, or pivot. This map is selection guidance — not endorsement, financial advice, or a production-readiness guarantee. Verify against each project's own docs before committing to a choice.