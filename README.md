# AI Agent Map

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](zh/README.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](README.md)
[![Website](https://img.shields.io/badge/WEBSITE-aiagentmap.dev-0891b2?style=for-the-badge&labelColor=0e7490)](https://aiagentmap.dev/en/)
[![License](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](LICENSE)
[![Agent](https://img.shields.io/badge/AGENT-MAP-d97706?style=for-the-badge&labelColor=92400e)](agents/README.md)

<p align="center">
	<a href="https://aiagentmap.dev/en/"><img src="assets/banner-en.svg" alt="AI Agent Map drawn as a transit diagram: five colored lines, one per decision, radiate from a central title; each station is a route with its profile count and up to two sample projects, beside a board of this week's top star gains" width="100%" /></a>
</p>

AI Agent Map helps you find the AI agent that fits your needs. Compare agents and tools side by side, and see who each one suits and who should skip it.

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
| I want to know which agent is best for me | [![Read how to choose](https://img.shields.io/badge/READ-HOW%20TO%20CHOOSE-2563eb?style=for-the-badge&labelColor=1d4ed8)](use-cases/which-ai-agent-is-best.md) |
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

> **Last updated:** 2026-12-30 · **Snapshot window:** 2026-12-23 → 2026-12-30 (gain since last update: **7 calendar days**, about 6.60 by fetch time against 6.84 last window, so comparisons below use elapsed time) · **Star counts:** checked at update time

<p align="center">
  <img src="assets/heat-gain-en.svg" alt="Stars gained this week by the top 10 repos, colored by layer (horizontal bars)" width="100%" />
</p>

Project names link to the upstream GitHub repo. When this map has a written profile, it is linked separately in the "Map status" column.

| Rank | Project | Current stars | Snapshot gain | Map status | How to read it |
| --- | --- | --- | --- | --- | --- |
| #1&nbsp;(=) | [Orca](https://github.com/stablyai/orca) | 223.3k | +16,535 | In scope · [profile](agents/orca.md) | **Holds #1 for a seventh window**, flat on elapsed time (−8%) at about 17,530 a week, about 9,150 a week ahead of #2. Only mattpocock/skills' nine straight #1s (06-24 → 08-27) is longer. **Past 220k** (223,295). Six desktop releases (`v1.4.321`–`v1.4.327`, with no `v1.4.325`) plus mobile pre-releases |
| #2&nbsp;(=) | [T3 Code](https://github.com/pingdotgg/t3code) | 117.2k | +7,902 | In scope · [profile](agents/t3-code.md) | Up **22%** on elapsed time (about 8,377 a week) after a slower window, and about 2,990 a week clear of #3. **Past 110k and 115k** (117,234). One stable release (`v0.1.18`), which moves its Claude default to Opus 5.6 and builds in GitHub Copilot, off by default |
| #3&nbsp;(=) | [mattpocock/skills](https://github.com/mattpocock/skills) | 360.9k | +5,080 | Watchlist (Skills Wave) | Down **20%** on elapsed time (about 5,386 a week), giving back last window's rise. Its lead over [Superpowers](agents/superpowers.md) still grows, to **15,308** (360,928 against 345,620). **Past 360k**. Eight commits, no release |
| #4&nbsp;(↑) | [ECC](https://github.com/affaan-m/ECC) | 331.8k | +4,602 | In scope · [profile](agents/ecc.md) | Up **41%** on elapsed time (about 4,879 a week) after two slower windows. 48 commits, still no release since `v2.2.3` (Oct 1), so this map has no release to tie the jump to. **Past 330k** (331,776) |
| #5&nbsp;(↑) | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 302.4k | +3,339 | In scope · [profile](agents/deepseek-harness.md) | **Past 300k** (302,421), up **11%** on elapsed time (about 3,540 a week), in its 17th straight window on the board. Six pre-releases (`v0.4.0-alpha.1` to `v0.4.1-alpha.1`), no stable release |
| #6&nbsp;(↓) | [Superpowers](https://github.com/obra/superpowers) | 345.6k | +2,982 | In scope · [profile](agents/superpowers.md) | Down **14%** on elapsed time (about 3,161 a week) as ECC and DeepSeek Harness pass it. A second window with no commit or release. **Past 345k** (345,620) |
| #7&nbsp;(↑) | [anthropics/skills](https://github.com/anthropics/skills) | 213.5k | +2,414 | Watchlist (Skills Wave) | Flat on elapsed time (+1%, about 2,559 a week). No commit in the window |
| #8&nbsp;(↓) | [Graphify](https://github.com/Graphify-Labs/graphify) | 166.6k | +2,335 | In scope · [profile](agents/graphify.md) | Flat on elapsed time (−6%, about 2,475 a week). Six releases (`v0.9.133`–`v0.9.138`). **Past 165k** (166,551) |
| #9&nbsp;(↑) | [OpenCode](https://github.com/anomalyco/opencode) | 237.7k | +2,173 | In scope · [profile](agents/opencode.md) | Up **14%** on elapsed time (about 2,304 a week) in its second window back. One stable release (`v2.7.0`, Dec 29), which replaces the `webfetch` tool with `fetch()` in Code Mode |
| #10&nbsp;(new) | [Open Code Review](https://github.com/alibaba/open-code-review) | 62.3k | +2,138 | In scope · [profile](agents/open-code-review.md) | **Back on the board** for the first time since 11-25, at **3.2 times** last window's pace (about 2,267 a week). Five releases (`v1.15.1`–`v1.15.5`), but no clear cause for a jump this size, so read it as a spike until a second window confirms it. **Past 62k** (62,346) |

- Heat is useful for discovery, not for selection by itself.
- **Window length.** Fetches were about **6.60 days** apart (Dec 23 11:57 → Dec 30 02:25 UTC) against **6.84** last window, and the window covers Christmas week. Every comparison below uses elapsed time; the table shows raw gains over 7 calendar days, and single-digit changes count as flat.
- **The board held its pace.** The top ten ran about 52,478 a week against about 52,385 for last window's ten (flat). Without Orca, the other nine ran about 34,948 against about 33,392 (+5%). The bar for #10 rose 12%, to about 2,267 a week. Of the 79 repos measured in both windows, **37 accelerated and 42 slowed** (OpenClaw is left out).
- **[Orca](agents/orca.md) holds #1 for a seventh window**, flat (−8%) at about 17,530 a week. Only mattpocock/skills' nine-window run (06-24 → 08-27) is longer. [T3 Code](agents/t3-code.md) sped up 22%, so the gap at the top narrows to about 9,150 a week, from about 12,117.
- **[DeepSeek Harness](agents/deepseek-harness.md) passes 300k stars** (302,421), up 11%, and moves to #5.
- **[Open Code Review](agents/open-code-review.md) returns at #10** at 3.2 times its last pace, its first seat since 11-25. It takes the seat of [Hermes Agent](agents/hermes-agent.md), which was flat (−7%) and is 11th, 187 stars short, in the window it shipped 1.1.
- **The skills collections split again.** [ECC](agents/ecc.md) rose 41%; mattpocock/skills (−20%) and [Superpowers](agents/superpowers.md) (−14%) slowed; anthropics/skills was flat (+1%).
- **Seats: skills four, infra three, agents three**, the same mix as last window. Skills hold #3, #4, #6 and #7, all general collections for a **tenth** straight window; infra #1, #2 and #8; agents #5, #9 and #10.
- **The long runs.** Superpowers and mattpocock/skills extend to 32 straight windows each, DeepSeek Harness to 17, anthropics/skills to 10, Orca, ECC and Graphify to 8 each (all since 11-11), T3 Code to 4 and OpenCode to 2. Hermes Agent's run ends at 3.
- **The model layer: three releases and one intrusion.** (1) This map found no new flagship language model in the pages it could read; xAI's news page and Meta's AI blog could not be checked. Three other releases: OpenAI's sound generation in ChatGPT and [Codex](agents/codex.md) (Dec 23), the weights of GLM-5.4, an existing model (Dec 23), and Tencent's Hy4.1 flash weights (Dec 24). (2) **Google disclosed on Dec 29** that an attacker "exploited a vulnerability involving an employee credential" and copied "code from versions of" Gemini 4 Hydrogen and Gemini 4 Carbon from a cloud testing environment on Dec 24 and 25. Google reports no sign of model tampering or access to customer data, and does not ask users to take any action ([statement](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)). (3) [T3 Code](agents/t3-code.md) `v0.1.18` moved its Claude default to Opus 5.6. (4) Missed last week: **Kimi K3.2 Flash** (Dec 22) is in [Kimi Code](agents/kimi-code.md) and [Kimi Work](agents/kimi-work.md); its weights are promised "in the coming weeks". Details in [market-events](market-events.md).
- **Personal agents: three changes from earlier in December.** [Claude Duet](agents/claude-duet.md) is out of preview, [ChatGPT dots](agents/chatgpt-dots.md) opened to Plus and to Europe, and [Skydive](agents/openai-skydive.md) runs on Windows. The [comparison page](comparisons/personal-agents.md) was re-read and corrected this week.
- **Security: five advisories, all for [Hermes Agent](agents/hermes-agent.md).** Three are High: recovering a crafted session database with `--allow-partial` runs commands ([GHSA-2x44-5wj9-476c](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-2x44-5wj9-476c), fixed in 1.1.0), a dashboard link runs commands in one click ([GHSA-hg2m-hp4w-q3cf](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-hg2m-hp4w-q3cf), fixed in 0.23.4), and a Kanban worker runs Python from the repository it works on ([GHSA-48fj-w457-wgp8](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-48fj-w457-wgp8), fixed in 1.0.0). Two are Medium. Version 1.1.0 or later has all five fixes.
- **Four repos join the tracking:** [Alma](agents/alma.md) (8.2k), [OpenAI Agents SDK](agents/openai-agents-sdk.md) (31.7k), [Google ADK](agents/google-adk.md) (22.9k) and [Mastra](agents/mastra.md) (30.4k). The last three got their profiles on Dec 28; gains start next window.
- **One new profile: [Alma](agents/alma.md)** (MIT), an app that shows coding agents as chats and has an agent of its own; its repository opened on Dec 24. This scan adds two candidates: [lobehub/lobehub](https://github.com/lobehub/lobehub) (87.0k), agents that join a team's chats; and [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) (57.1k, Apache-2.0), a browser CLI for agents. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) (47.1k, MIT), created on Dec 15, still waits for a longer record. Still uncovered: [manaflow-ai/cmux](https://github.com/manaflow-ai/cmux) (29.3k), [slopus/happy](https://github.com/slopus/happy) (25.2k), [openbot-hub/openbot](https://github.com/openbot-hub/openbot) (20.4k), [google/ax](https://github.com/google/ax) (15.4k), [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) (33.6k), [multica-ai/multica](https://github.com/multica-ai/multica) (62.3k), [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) (71.7k), [nexu-io/open-design](https://github.com/nexu-io/open-design) (114.0k), [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (225.6k), [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) (32.3k), [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (22.2k), [HKUDS/DeepCode](https://github.com/HKUDS/DeepCode) (17.0k), [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) (16.3k), [microsoft/FreeHand](https://github.com/microsoft/FreeHand) (15.2k), [wangzan101/Mika](https://github.com/wangzan101/Mika) (12.3k), [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (10.4k), [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) (9.7k), [Tencent/LoopForge](https://github.com/Tencent/LoopForge) (7.3k), [simplexai-labs/linger](https://github.com/simplexai-labs/linger) (7.5k).
- Milestones, checked against the raw counts rather than the rounded column (5k steps above 100k, 1k steps below): [mattpocock/skills](https://github.com/mattpocock/skills) **360k**, [Superpowers](agents/superpowers.md) **345k**, [ECC](agents/ecc.md) **330k**, [DeepSeek Harness](agents/deepseek-harness.md) **300k**, [Orca](agents/orca.md) **210k, 215k and 220k**, [Graphify](agents/graphify.md) **165k**, [CC Switch](agents/cc-switch.md) **165k**, [Codex CLI](agents/codex.md) **140k**, [Pi](agents/pi.md) **130k**, [Paperclip](agents/paperclip.md) **125k**, [T3 Code](agents/t3-code.md) **110k and 115k**; and [Understand Anything](agents/understand-anything.md) **98k**, [DeerFlow](agents/deer-flow.md) **87k**, [CodeGraph](agents/codegraph.md) **81k**, [CLI-Anything](agents/cli-anything.md) **76k**, [LiteLLM](agents/litellm.md) **66k**, [Open Code Review](agents/open-code-review.md) **61k and 62k**, [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) **62k**, [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) **62k**, [nanobot](agents/nanobot.md) **51k**, [oh-my-pi](agents/oh-my-pi.md) **42k**, [Langfuse](agents/langfuse.md) **39k**, [Paseo](agents/paseo.md) **29k**, [jcode](agents/jcode.md) **24k**, [mini-swe-agent](agents/mini-swe-agent.md) **11k**, [Nod](agents/nod.md) **8k**. Near misses: [LangGraph](agents/langgraph.md) is **15 short** of 47k and [Omnigent](agents/omnigent.md) 15 short of 12k; [cc-haha](agents/cc-haha.md) is 46 short of 16k and [ZeroClaw](agents/zeroclaw.md) 58 short of 34k.
- [OpenClaw](agents/openclaw.md) remains the absolute leader at 397.1k stars (+401, up 18% on elapsed time); it is profiled but stays out of the gain-ranked table because reliable week-over-week deltas for a project this large are noisy.

<details>
<summary>More window notes: skills-wave share, OpenClaw, and everything growing outside the top 10</summary>

- The `.claude/skills` wave **holds four of the top ten**: #3, #4, #6 and #7, all general collections for a tenth straight window. Policy unchanged: curated collections are tracked as Skills Wave entries and compared on the [Agent Skills](comparisons/agent-skills.md) page; the framework end is profiled through [Superpowers](agents/superpowers.md) and [ECC](agents/ecc.md).
- Just off the table, on elapsed time: [Hermes Agent](agents/hermes-agent.md) 277.6k (+1,951) at 11th, flat (−7%); [Pi](agents/pi.md) 130.5k (+1,754) at 12th, up 30%; [CC Switch](agents/cc-switch.md) 165.1k (+1,604) at 13th, flat (+3%); [Paperclip](agents/paperclip.md) 125.3k (+1,454) at 14th, flat (−1%); [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 127.4k (+1,058) at 15th, flat (−5%); [CLI-Anything](agents/cli-anything.md) 76.4k (+963) at 16th, down 28%, still with no commit since Sep 22; [n8n](agents/n8n.md) 216.0k (+950) at 17th, up 41%; [gstack](agents/gstack.md) 146.4k (+929) at 18th, down 19%; [Codex CLI](agents/codex.md) 140.6k (+846) at 19th, down 11%; [Understand Anything](agents/understand-anything.md) 98.3k (+826) at 20th, flat (+7%). OpenClaw is excluded from the board, so these off-board positions are counted the same way.
- **Last window's off-board jump was a spike.** [jcode](agents/jcode.md) fell 65% (+412). Two new jumps have no cause this map could find: [DeerFlow](agents/deer-flow.md) ran at 3.9 times last window's pace (+761) and [LiteLLM](agents/litellm.md) rose 86% (+789); read both as spikes until a second window. The two science collections swapped places: scientific-agent-skills leads by 25 (62,162 against 62,137). [TrueForge](agents/trueforge.md) lost 2 after gaining 400, the only tracked repo to shrink.
- Continuing to grow but outside the top 10 by gain (raw figures, 7 calendar days): [Hermes Agent](agents/hermes-agent.md) 277.6k (+1,951), [Pi](agents/pi.md) 130.5k (+1,754), [CC Switch](agents/cc-switch.md) 165.1k (+1,604), [Paperclip](agents/paperclip.md) 125.3k (+1,454), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 127.4k (+1,058), [CLI-Anything](agents/cli-anything.md) 76.4k (+963), [n8n](agents/n8n.md) 216.0k (+950), [gstack](agents/gstack.md) 146.4k (+929), [Codex CLI](agents/codex.md) 140.6k (+846), [Understand Anything](agents/understand-anything.md) 98.3k (+826), [LiteLLM](agents/litellm.md) 66.4k (+789), [DeerFlow](agents/deer-flow.md) 87.5k (+761), [TradingAgents](https://github.com/TauricResearch/TradingAgents) 127.9k (+740), [Claude Code](agents/claude-code.md) 160.9k (+731), [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 62.2k (+686), [claude-mem](agents/claude-mem.md) 124.6k (+652), [Ruflo](agents/ruflo.md) 85.6k (+621), [herdr](agents/herdr.md) 56.9k (+613), [Paseo](agents/paseo.md) 29.3k (+574), [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 62.1k (+567), [CodeGraph](agents/codegraph.md) 81.4k (+506), [OpenHands](agents/openhands.md) 96.7k (+503), [Browser Use](agents/browser-use.md) 124.7k (+486), [jcode](agents/jcode.md) 24.3k (+412), [Rakazo](agents/rakazo.md) 12.8k (+385), [oh-my-pi](agents/oh-my-pi.md) 42.2k (+369), [LangGraph](agents/langgraph.md) 47.0k (+294), [Goose](agents/goose.md) 58.4k (+270), [Nod](agents/nod.md) 8.2k (+239), [CrewAI](agents/crewai.md) 62.4k (+230), [Langfuse](agents/langfuse.md) 39.2k (+228), [LangChain](agents/langchain.md) 151.3k (+208), [Gemini CLI](agents/gemini-cli.md) 110.4k (+193), [mini-swe-agent](agents/mini-swe-agent.md) 11.0k (+189), [anthropics/financial-services](https://github.com/anthropics/financial-services) 42.4k (+175), [Qwen Code](agents/qwen-code.md) 31.7k (+143), [QwenPaw](agents/qwenpaw.md) 38.8k (+141), [nanobot](agents/nanobot.md) 51.1k (+139), [AutoGPT](agents/autogpt.md) 188.8k (+137), [Cline](agents/cline.md) 72.4k (+125), [agentmemory](https://github.com/rohitg00/agentmemory) 31.2k (+122), [CowAgent](agents/cowagent.md) 48.6k (+117), [Paradev](agents/paradev.md) 17.8k (+110), [Grok Build](agents/grok-build.md) 28.5k (+93), [OpenHuman](agents/openhuman.md) 43.4k (+91), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) 0.5k (+84), [Omnigent](agents/omnigent.md) 12.0k (+77), [Aider](agents/aider.md) 50.6k (+76), [Claude Code Router](agents/claude-code-router.md) 38.8k (+69), [Letta (MemGPT)](agents/memgpt.md) 25.9k (+62), [ZCode](agents/zcode.md) 9.3k (+62), [12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.8k (+51), [ZeroClaw](agents/zeroclaw.md) 33.9k (+47), [LlamaIndex](agents/llamaindex.md) 53.4k (+42), [Kimi Code](agents/kimi-code.md) 8.5k (+41), [OpenHarness](agents/openharness.md) 16.4k (+41), [QM](agents/qm.md) 16.7k (+41), [Open Interpreter](agents/open-interpreter.md) 69.2k (+38), [cc-haha](agents/cc-haha.md) 16.0k (+37), [eve](agents/eve.md) 6.3k (+35), [Continue](agents/continue.md) 36.8k (+30), [SWE-agent](agents/swe-agent.md) 21.1k (+29), [Trail Code (Graft)](agents/graft.md) 11.9k (+28), [NanoClaw](agents/nanoclaw.md) 31.4k (+26), [Flowise](agents/flowise.md) 55.6k (+7), [CodeWhale](agents/codewhale.md) 41.3k (+5), [CoStrict](agents/costrict.md) 4.5k (+4), [MiMoCode](agents/mimocode.md) 13.8k (+3)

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

How many projects in each group treat a capability as a core strength, counted from the matrix. **Memory** is the scarcest: 13 of 97 scored projects, with **human approval** next at 14. [How memory works in 20 of them](capabilities/memory-records.md), checked against their code.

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

- **The `.claude/skills` wave holds four seats, and mattpocock/skills still leads Superpowers** (May 2026 → ongoing): curated skill collections and skills frameworks have held between two and six of the weekly heat top 10 for more than seven months, and the count rotates rather than sitting still: 6/10, then 2/10, 3/10, 4/10, 5/10, 3/10, 4/10 for four windows, 5/10 for two (2026-11-11 and 11-18, the first times all five seats were general collections), 4/10 on 2026-11-25, 5/10 on 2026-12-03, and **4 of 10** on 2026-12-09, 12-16, 12-23 and again now (2026-12-30): [mattpocock/skills](https://github.com/mattpocock/skills), [ECC](agents/ecc.md), [Superpowers](agents/superpowers.md) and [anthropics/skills](https://github.com/anthropics/skills), all general collections. mattpocock (360,928) leads Superpowers (345,620) by 15,308, so the largest collection this map tracks is a personal directory, the key-person risk this map has flagged since June; the lead widened again this window (5,080 against 2,982). ECC (331,776) is third. This map profiles the framework end through Superpowers and ECC, and compares collections on the [Agent Skills](comparisons/agent-skills.md) page.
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
| Editor-centric AI workflow | [Grok Build desktop app (formerly Cursor)](agents/cursor.md), [Devin Desktop](agents/windsurf.md), [Google Antigravity](agents/antigravity.md), [TRAE](agents/trae.md), [Continue](agents/continue.md) (no longer maintained) | Someone who wants the editor itself to stay central |
| Review-first automation | [Cline](agents/cline.md), [GitHub Copilot](agents/github-copilot.md), [Automagik Genie](agents/froge-code.md), [CoStrict](agents/costrict.md), [Open Code Review](agents/open-code-review.md) | Someone who wants review and human control to stay central (CoStrict adds enterprise strict-workflow + private deployment; Open Code Review is review only, tuned for precision in CI) |
| Managed background path | [Claude Managed Agents](agents/claude-managed-agents.md) | Someone who needs scheduled, cloud, or detached Anthropic workflows |
| Consumer personal agent | [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md), [Claude (Cowork)](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse (Meta)](agents/meta-muse.md), [Instinct](agents/instinct.md), [Grok Bot](agents/grok-bot.md), [Cue (Manus)](agents/manus-cue.md), [Doubao](agents/doubao.md), [Qwen app](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [Yuanbao](agents/yuanbao.md), [Today](agents/today-ai.md) | Someone who wants to hand errands, inboxes, bookings or their phone to an agent sold as a product rather than run as software (see the [personal agents comparison](comparisons/personal-agents.md)) |
| General-purpose autonomous agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | Someone who wants autonomous, general-purpose task execution — ml-intern is the ML-specialized variant, while WorkBuddy and Kimi Work aim the same loop at desktop knowledge work rather than repositories |
| Build-your-own system | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md), [OpenAI Agents SDK](agents/openai-agents-sdk.md), [Google ADK](agents/google-adk.md), [Mastra](agents/mastra.md) | Teams building their own agent platform instead of buying one |
| Runtime and tools | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [RocketRide](agents/rocketride.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | Teams that need workflow automation, code execution, LLM gateways, agent context infrastructure, agent-driven CLIs, or visual builders |
| Observability and evals | [Langfuse](agents/langfuse.md) | Someone whose agents already run in production and needs to know what they did, what they cost, and whether quality is drifting (see [observability & evaluation](comparisons/observability-and-evals.md)) |
| Browser agent | [Browser Use](agents/browser-use.md) | Someone whose task lives on a website with no API — a different question from how an agent edits files, because it decides what an agent may do as you on the open web |
| Self-hosted / local runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | Users who need on-device privacy, long-running agents, local control, channels, devices, or personal-data life integration |

## Current Mainstream Coverage

123 profiled projects, grouped by what they are. Expand a group, or browse the full route/coverage tables in [agents/](agents/README.md).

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
| [Cline](agents/cline.md) | Execution with approval settings | Editor-native coding agent; you set which actions need approval |
| [Devin Desktop](agents/windsurf.md) | AI-native IDE | Formerly Windsurf: an editor with local agents and a link to Devin in the cloud |
| [Google Antigravity](agents/antigravity.md) | Editor-centric AI workflow | Google's agent-first platform: desktop agent app, `agy` CLI, standalone IDE and editor extensions on one Gemini-tuned harness; free weekly tier, closed source |
| [TRAE](agents/trae.md) | Editor-centric AI workflow | ByteDance's AI IDE: VS Code-style IDE with an AI-led SOLO mode, plus an Agent window for parallel, cloud and scheduled tasks; separate international and China editions; chats may train models unless Privacy Mode is on |
| [OpenHands](agents/openhands.md) | Self-hosted control center | Run and automate several coding agents from one UI |
| [Devin](agents/devin.md) | Managed execution | End-to-end managed software engineering execution |
| [Jules](agents/jules.md) | Managed cloud execution | Shuts down December 31, 2026. Google's cloud coding agent |
| [Continue](agents/continue.md) | Editor-centric | No longer maintained. Open-source IDE extension with your choice of model, acquired by Cursor |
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
<summary><strong>Frameworks and infrastructure</strong> (30 projects)</summary>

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
| [RocketRide](agents/rocketride.md) | Runtime and tools | Open-source engine for AI pipelines and agents, with a visual builder in VS Code; self-hosted or paid cloud. A run cannot pause for a person or resume after the engine stops |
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
| [ChatGPT dots](agents/chatgpt-dots.md) | Consumer personal agent | OpenAI's always-on agent in ChatGPT — GPT-6 Astra, its own cloud computer, reachable in Slack, by email and by call; on Plus, Pro and Business, Europe included |
| [Skydive](agents/openai-skydive.md) | Consumer personal agent | OpenAI's real-time computer use in the ChatGPT desktop app for macOS and Windows — it works your own computer while you watch and steer by voice or text; Pro outside the EEA, UK and Switzerland, and Business Premium |
| [Gemini Task](agents/gemini-task.md) | Consumer personal agent | The Gemini app's agent mode (formerly Spark) — scheduled work across Google Workspace and Chrome, with a published confirmation list |
| [Claude (Cowork)](agents/claude-cowork.md) | Consumer personal agent | Cowork merged into the Claude app — tasks that schedule and keep running in an isolated cloud session, three named approval modes |
| [Claude Duet](agents/claude-duet.md) | Consumer personal agent | Anthropic's separate proactive-agent app: morning brief, checks your accounts every few hours, own VM, built to check with you before important actions, though not every time; not in the EEA, UK or Switzerland |
| [Muse (Meta)](agents/meta-muse.md) | Consumer personal agent | Meta's errand agent in its own app and WhatsApp — a dedicated cloud VM, one-time card payments, open in the US, EU, UK, India, Japan and more |
| [Instinct](agents/instinct.md) | Consumer personal agent | An independent personal agent you text or call, over iMessage, RCS, Telegram, Signal or its own apps — bookings, orders and bills; it says it checks with you before purchases; training is on until you opt out |
| [Grok Bot](agents/grok-bot.md) | Consumer personal agent | SpaceX's team of always-on Bots sharing one cloud computer in the cloud of Grok Build (formerly Cursor), with saved skills on a schedule |
| [Cue (Manus)](agents/manus-cue.md) | Consumer personal agent | Manus's personal-agent app where each agent has its own email, phone number, wallet and computer; invite-only early access |
| [Doubao](agents/doubao.md) | Consumer personal agent | ByteDance's assistant with a work-task mode for office files and scheduled tasks; its phone-control service was switched off in December 2026 (media reports) |
| [Qwen app](agents/qwen-app.md) | Consumer personal agent | Alibaba's consumer app turned errand agent — deliverables, scheduled tasks, food, hotels and government services |
| [AutoGLM](agents/autoglm.md) | Consumer personal agent | Zhipu's phone-use agent: a free app on cloud phones, plus the Apache-2.0 Open-AutoGLM framework for your own phone |
| [Yuanbao](agents/yuanbao.md) | Consumer personal agent | Tencent's free assistant with a Hy3 Agent feature that delivers office files — the consumer end of WorkBuddy's model family |
| [Today](agents/today-ai.md) | Consumer personal agent | A personal AI assistant built on memory and proactive help: morning and evening briefings, scheduled tasks, cloud computers and a Chrome extension; China-edition data kept in mainland China in principle, plus an international edition |

</details>

## Example Reading Paths

If you are still deciding where to begin, use one of these quick routes and then branch out.

| If you sound like this... | Follow this path | What it helps you answer |
| --- | --- | --- |
| I want a day-to-day coding agent and need to choose terminal vs editor | [Claude Code](agents/claude-code.md) → [terminal coding CLI comparison](comparisons/coding-cli-agents.md) → [Grok Build desktop app (formerly Cursor)](agents/cursor.md) → [Cline](agents/cline.md) → [coding automation guide](use-cases/coding-automation.md) | Which vendor CLI fits your model, terminal-first local loop vs editor-led flow vs setting your own approvals |
| I already like Claude Code or Codex but want stronger orchestration | [Claude Code](agents/claude-code.md) → [oh-my-claudecode](agents/oh-my-claudecode.md) → [Codex](agents/codex.md) → [oh-my-codex](agents/oh-my-codex.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | When the base agent is enough and when a workflow layer actually adds value |
| I want to understand how the 2026 model race changes agent choice | [Claude Fable 5.2](agents/claude-fable-5.md) → [Claude Opus 5](agents/claude-opus-5.md) → [GPT-6 Astra](agents/gpt-6-astra.md) → [Codex](agents/codex.md) → [Claude Code](agents/claude-code.md) → [market events](market-events.md) | How the frontier tiers and the default tier under them shift the capability ceiling, and what it means for product choice |
| I want a dedicated AI IDE instead of stitching tools together | [Grok Build desktop app (formerly Cursor)](agents/cursor.md) → [Devin Desktop](agents/windsurf.md) → [GitHub Copilot](agents/github-copilot.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Dedicated AI editor vs ecosystem platform |
| I want to hand off tickets and check back later | [Codex](agents/codex.md) → [Devin](agents/devin.md) → [Claude Managed Agents](agents/claude-managed-agents.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Async cloud delegation vs managed background automation |
| I need something open-source or self-hosted | [OpenCode](agents/opencode.md) → [OpenHands](agents/openhands.md) → [Goose](agents/goose.md) → [Hermes Agent](agents/hermes-agent.md) → [capabilities](capabilities/README.md) | Terminal control, open-source execution, and local runtime ownership |
| I am building an internal agent stack, not buying a product | [LangChain](agents/langchain.md) → [LangGraph](agents/langgraph.md) → [capabilities](capabilities/README.md) → [mainstream matrix](comparisons/mainstream-agent-landscape.md) | Framework vs runtime vs product boundaries |

## Disclaimer

Star counts and 7-day gains are point-in-time GitHub snapshots taken when the repo is updated; numbers shift quickly between weekly refreshes and small rounding differences are expected. Project descriptions, vendors, and capability summaries reflect public information at the time of writing and may change as projects evolve, get acquired, or pivot. This map is selection guidance — not endorsement, financial advice, or a production-readiness guarantee. Verify against each project's own docs before committing to a choice.

## Third-Party Content And Trademarks

The [MIT License](LICENSE) covers this repository's own content, including its text, images, data files and scripts. It does not cover third-party product names, trademarks and logos, or text quoted from other sources. Those belong to their owners.

Names are used only to identify the products. Unless stated otherwise, this map is not affiliated with, partnered with or endorsed by the companies and projects it describes.

Each project has its own license. Check it in the project's repository before you use or copy anything. Some quotations appear in translation: unless the source provides its own version, the translation is ours, and the original applies.

If something infringes your rights, or you object to how we describe you or your project, use the [contact form](https://aiagentmap.dev/en/contact/). GitHub issues are public.
