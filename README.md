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

> **Last updated:** 2026-12-03 · **Snapshot window:** 2026-11-25 → 2026-12-03 (gain since last update: **8 calendar days**, about 7.71 by fetch time against about 7.28 last window, so comparisons below use elapsed time) · **Star counts:** checked at update time

Project names link to the upstream GitHub repo. When this map has a written profile, it is linked separately in the "Map status" column.

| Rank | Project | Current stars | Snapshot gain | Map status | How to read it |
| --- | --- | --- | --- | --- | --- |
| #1&nbsp;(=) | [Orca](https://github.com/stablyai/orca) | 153.7k | +16,155 | In scope · [profile](agents/orca.md) | **Holds #1 for a third window**, up **65%** on elapsed time to about 14,669 a week, its largest gain yet and about 9,478 a week ahead of #2. It is the first repo to hold #1 three windows running since mattpocock/skills (10-07 → 10-21), and the first infra repo to do it. **Past 150k** (153,696). Eleven desktop releases, `v1.4.277`–`v1.4.287`, the same count as last window, plus three Android pre-releases |
| #2&nbsp;(↑) | [mattpocock/skills](https://github.com/mattpocock/skills) | 338.4k | +5,716 | Watchlist (Skills Wave) | Flat on elapsed time (−4%, about 5,190 a week), back up from #4, its lowest seat. Its lead over [Superpowers](agents/superpowers.md) is **6,376** (338,397 against 332,021), up from 6,314. **Past 335k**. Nine commits, no release |
| #3&nbsp;(↓) | [Superpowers](https://github.com/obra/superpowers) | 332.0k | +5,654 | In scope · [profile](agents/superpowers.md) | Down **21%** on elapsed time in the window after its 76% jump, keeping about half of the rise, and it holds a seat. Still no commit and no release since Nov 3 (`v7.0.2`), so nothing on the repo explains the gain. **Past 330k** (332,021) |
| #4&nbsp;(↑) | [ECC](https://github.com/affaan-m/ECC) | 315.7k | +5,141 | In scope · [profile](agents/ecc.md) | Flat on elapsed time (+5%, about 4,668 a week) in its fourth measured window, up from #5. **Past 315k** (315,687). No commit in the window (the last was Nov 20) and no release since `v2.2.3` (Oct 1) |
| #5&nbsp;(↓) | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 70.3k | +4,883 | In scope · [profile](agents/cli-anything.md) | Down **26%** on elapsed time in the window after its 763% jump, but it holds a seat. Still no commit since Sep 22 and no release since `v0.4.0` (Jun 25). **Past 70k** (70,348) |
| #6&nbsp;(↑) | [anthropics/skills](https://github.com/anthropics/skills) | 203.9k | +3,596 | Watchlist (Skills Wave) | Flat on elapsed time (−0.1%) after two straight drops, up from #7. 69 short of 204k (203,931). One commit, updating the `claude-api` skill for Claude Fable 5.2; no release |
| #7&nbsp;(↓) | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 290.5k | +3,591 | In scope · [profile](agents/deepseek-harness.md) | Flat on elapsed time (−6%), but **#7 is its lowest seat** in 13 straight windows on the board; last window's #6 was the previous low. It is **the only agent in the top ten**. **Past 290k** (290,521). One pre-release, `dsh-v0.2.3-alpha.3` |
| #8&nbsp;(=) | [Graphify](https://github.com/Graphify-Labs/graphify) | 156.6k | +3,325 | In scope · [profile](agents/graphify.md) | Flat on elapsed time (−7%) in its fourth measured window. **Past 155k** (156,558). Five releases, `v0.9.121`–`v0.9.125` |
| #9&nbsp;(=) | [Paperclip](https://github.com/paperclipai/paperclip) | 119.2k | +2,193 | In scope · [profile](agents/paperclip.md) | Flat on elapsed time (−9.7%) in its fourth measured window, holding #9. 846 short of 120k (119,154). One release, `v2026.1202.0` |
| #10&nbsp;(new) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 122.4k | +1,982 | Watchlist (Skills Wave) | **Back after one window off the board**, up **17%** on elapsed time, 33 ahead of [Hermes Agent](agents/hermes-agent.md). One release, `0.6.19` |

- Heat is useful for discovery, not for selection by itself.
- **Window length.** This edition ran a day late, on a Thursday. Fetches were about **7.71 days** apart (Nov 25 23:42 → Dec 3 16:43, Beijing time) against about **7.28** last window. The 6% gap is over the 5% at which this board switches basis, so every comparison below uses elapsed time. The table shows raw gains over 8 calendar days; single-digit changes count as flat.
- **Orca pulled away; the rest of the top ten cooled.** Of the 59 repos with gains in both windows, **28 accelerated and 31 slowed** on elapsed time (raw gains, inflated by the longer window, give 36 and 21, with two unchanged; CoStrict, −1 → 0, and OpenClaw are left out). The ten seats ran about 47,432 a week against about 45,646 (+4%), but that is Orca alone: the other nine ran about 32,763 a week against about 36,730 for last window's other nine (−11%), and the bar for #10 fell about 17% (about 2,176 → about 1,800 a week). Of the nine, six were flat (mattpocock/skills, [ECC](agents/ecc.md), anthropics/skills, [DeepSeek Harness](agents/deepseek-harness.md), [Graphify](agents/graphify.md), [Paperclip](agents/paperclip.md)), two slowed ([Superpowers](agents/superpowers.md), [CLI-Anything](agents/cli-anything.md)) and one sped up (addyosmani/agent-skills).
- **[Orca](agents/orca.md) holds #1 for a third window**, up 65% to about 14,669 a week, about 9,478 a week ahead of #2. No repo had held #1 three windows running since mattpocock/skills (10-07 → 10-21), and no infra repo ever had. It shipped eleven desktop releases, the same count as last window, so the release pace does not explain the jump.
- **Both of last window's spikes kept part of their gains.** Superpowers gave back 21% and holds #3, keeping about half of its rise; CLI-Anything gave back 26% and holds #5, keeping about 70%. Their previous unexplained jumps gave back more the window after (Superpowers 29% after 11-04, CLI-Anything 56% after 10-21). Neither repo changed in the window: Superpowers has no commit since Nov 3 and CLI-Anything none since Sep 22, so this map still has no cause to point to.
- **Agents fall to one seat, the fewest in 33 recorded windows.** DeepSeek Harness (#7) is the only agent left; the previous low was two. [Open Code Review](agents/open-code-review.md) fell 28% to 13th, ending a two-window run, and [Hermes Agent](agents/hermes-agent.md) is 11th, flat (+8%), 33 short of #10. Skills hold **five** seats (#2, #3, #4, #6, #10), all general collections for a **sixth** straight window (the last edition said third, a miscount: every skill seat since 10-28 has been a general collection). Infra holds **four** (#1, #5, #8, #9), tying last window's record.
- **The long runs.** Superpowers and mattpocock/skills extend to 28 straight windows each, DeepSeek Harness to 13 and anthropics/skills to 6. mattpocock/skills is back at #2 after last window's #4; DeepSeek Harness slips to #7, its lowest seat. addyosmani/agent-skills returns at #10 after one window off.
- **First gains for last edition's pickups.** [DeerFlow](agents/deer-flow.md) gained +306 (about 278 a week, 32nd) and [nanobot](agents/nanobot.md) +207 (about 188 a week, 38th).
- **The model layer: no new coding model and no default change, while older models retire.** (1) **Google released Gemini 4 Live** (Dec 2, `gemini-4-live`) on the Gemini Live API, a real-time voice model rather than a coding one. On Dec 1 Google deprecated **Gemini 4 Argon**: from Dec 15 it can no longer be selected in AI Studio, and API requests to `gemini-4-argon` route to `gemini-4-carbon`. The same changelog dates the routing of `gemini-2.5-pro` to `gemini-3.8-flash` (and of `gemini-2.5-flash` to `gemini-3.5-flash-lite`) from Dec 1. [Gemini CLI](agents/gemini-cli.md)'s source default is still `gemini-2.5-pro` (that file last changed Nov 5), so Gemini API-key users on that default should now reach `gemini-3.8-flash` under Google's notice; the notice covers API requests, and this map cannot confirm the routing from the client. Its stable `v0.72.0` (Dec 2) has no model items. (2) **Anthropic retired Claude Sonnet 4.5 on the API** (Nov 30; requests now return an error) and removed fast mode from Opus 4.8, and GitHub Copilot deprecated Claude Opus 4.8 (fast) the same day. Claude Managed Agents launched in beta on Amazon Bedrock (Dec 1). OpenAI's API changelog has no model entry in the window. (3) **No stable release of a tracked coding agent changed its main default:** [Codex CLI](agents/codex.md) `rust-v0.173.0` (Dec 2), [Claude Code](agents/claude-code.md) `v2.1.333`–`v2.1.335` and [OpenCode](agents/opencode.md) `v2.4.2`–`v2.4.4` carry no default change, and [Pi](agents/pi.md) `v1.7.0` (Nov 27) moved only two provider defaults after upstream retirements (Cloudflare to `@cf/zai-org/glm-5.3`, `ant-ling` to `Ling-3.1-flash`). Details in [market-events](market-events.md).
- **Security: three Goose advisories, and a late one for Hermes Agent.** [Goose](agents/goose.md) published three High advisories on Nov 26, all fixed in `1.61.1` (released the same day): recipe parameter template injection on ACP session load runs shell commands (`1.55.0`–`1.61.0`); forged tool approvals in imported sessions run shell commands on open (before `1.61.1`); and Goose Desktop loads `.env` from the working directory, so a cloned repo can run code at launch (`1.0.0`–`1.61.0`). If you run Goose, upgrade to `1.61.1`. [Hermes Agent](agents/hermes-agent.md) published GHSA-8hwc-9vw4-p6q9 (High, Dec 2): through `/goal gate add`, any allowed chat user on the messaging gateway could run host shell commands. It affects `0.20.1` up to `0.21.1`, which fixed it long before this disclosure.
- **[Flowise](agents/flowise.md)'s repository is archived.** `FlowiseAI/Flowise` is read-only at this fetch. Its last push was Aug 13, and GitHub does not show when it was archived; this map found no announcement and had not recorded it before. The profile now carries a dated note.
- **Microsoft Agent Framework's repository is public again, with its stars reset.** `microsoft/agent-framework` returned 404 at the Nov 18 and Nov 25 fetches. At this fetch it loads again, with the same creation date (2025-04-28) and commits landing on Dec 3, but with **137 stars**, against 14,627 at the Nov 11 fetch. This map found no announcement about it. The repo re-enters tracking now; its first gain comes next refresh, and its old star history does not carry over.
- **Nine repos enter star tracking at this fetch:** the eight profiled on Nov 27, [T3 Code](agents/t3-code.md) (88.2k), [herdr](agents/herdr.md) (54.1k), [CowAgent](agents/cowagent.md) (48.2k), [oh-my-pi](agents/oh-my-pi.md) (40.4k), [QwenPaw](agents/qwenpaw.md) (38.5k), [ZeroClaw](agents/zeroclaw.md) (33.7k), [NanoClaw](agents/nanoclaw.md) (31.2k) and [Paseo](agents/paseo.md) (26.9k), plus [Microsoft Agent Framework](agents/microsoft-agent-framework.md). Their first gains come next refresh.
- **No new profile this week, but the scan found more coverage gaps.** Searching by product shape turned up eight repos this map has never mentioned, profiled in a separate pass on 2026-12-03 (see the [changelog](CHANGELOG.md)): [garrytan/gstack](https://github.com/garrytan/gstack) (143.3k, MIT), which describes itself as review, QA, a destructive-command guard and evidence-carrying PRs for Claude Code and other coding agents; [farion1231/cc-switch](https://github.com/farion1231/cc-switch) (159.0k, MIT), a desktop "All-in-One assistant" for Claude Code, Codex, OpenCode, DeepSeek Harness and others; [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) (95.3k, MIT), which turns code into a knowledge graph you can query; [musistudio/claude-code-router](https://github.com/musistudio/claude-code-router) (38.5k, MIT), a local control plane that routes across models; [ParadevAI/Paradev](https://github.com/ParadevAI/Paradev) (17.1k, MIT), which calls itself "an open-source Codex App and Conductor alternative" for running coding agents in parallel; [NanmiCoder/cc-haha](https://github.com/NanmiCoder/cc-haha) (15.7k), a local-first desktop workbench for Claude Code; and two open-source personal agents, [elie222/rakazo](https://github.com/elie222/rakazo) (10.9k, Apache-2.0), "an open-source Grok Bot alternative" with your own model and sandbox, and [n8n-io/nod](https://github.com/n8n-io/nod) (6.4k, Apache-2.0), a local-first personal agent with its own computer. [wangzan101/Mika](https://github.com/wangzan101/Mika) (10.7k), [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork) (9.8k) and [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (15.0k) stay on the watchlist. The other large hits were single skills or out of scope.
- Milestones, checked against the raw counts rather than the rounded column: **mattpocock/skills 335k**, **Superpowers 330k**, **ECC 315k**, DeepSeek Harness **290k**, [OpenCode](agents/opencode.md) **230k**, **Graphify 155k**, **Orca 150k**, [LangChain](agents/langchain.md) **150k**, [Pi](agents/pi.md) **125k**, [claude-mem](agents/claude-mem.md) **120k**, **CLI-Anything 70k**, [LiteLLM](agents/litellm.md) **64k**, [Goose](agents/goose.md) **57k**, [OpenHuman](agents/openhuman.md) **43k**, [Langfuse](agents/langfuse.md) **38k**, plus 1k steps for [DeerFlow](agents/deer-flow.md) **86k**, CodeGraph **79k**, [Cline](agents/cline.md) **72k**, [Open Interpreter](agents/open-interpreter.md) **69k**, both research collections **59k** and [Open Code Review](agents/open-code-review.md) **58k**, [Qwen Code](agents/qwen-code.md) **31k**, [Grok Build](agents/grok-build.md) **28k**, [QM](agents/qm.md) **16k** and [ZCode](agents/zcode.md) **9k**. Near misses: Hermes Agent is **11 short** of 268k, [Claude Code](agents/claude-code.md) 22 short of 158k, anthropics/skills 69 short of 204k and [SWE-agent](agents/swe-agent.md) 86 short of 21k.
- [OpenClaw](agents/openclaw.md) remains the absolute leader at 395.6k stars (+422, down 18% on elapsed time); it is profiled but stays out of the gain-ranked table because reliable week-over-week deltas for a project this large are noisy.

<details>
<summary>More window notes: skills-wave share, OpenClaw, and everything growing outside the top 10</summary>

- The `.claude/skills` wave **holds five of the top ten**: #2, #3, #4, #6 and #10, all general collections for a sixth straight window; it regained the seat it lost last window when addyosmani/agent-skills came back. Policy unchanged: curated collections are tracked as Skills Wave entries and compared on the [Agent Skills](comparisons/agent-skills.md) page; the framework end is profiled through [Superpowers](agents/superpowers.md) and [ECC](agents/ecc.md).
- Just off the table, on elapsed time: [Hermes Agent](agents/hermes-agent.md) 268.0k (+1,949) at 11th, flat (+8%), on `v0.23.5`, `v0.23.6` and daily canary builds; [claude-mem](agents/claude-mem.md) 121.5k (+1,830) at 12th, flat (+7%); [Open Code Review](agents/open-code-review.md) 58.0k (+1,725) at 13th, down 28%, on five releases (`v1.14.4`–`v1.14.8`); [OpenCode](agents/opencode.md) 230.8k (+1,709) at 14th, up 13%; [Pi](agents/pi.md) 125.4k (+1,590) at 15th, up 24%, on `v1.7.0`; academic-research-skills 59.5k (+991) at 16th, down 18%; scientific-agent-skills 59.4k (+989) at 17th, up 15%; [Claude Code](agents/claude-code.md) 158.0k (+947) at 18th, flat (−5%), on three releases (`v2.1.333`–`v2.1.335`); [n8n](agents/n8n.md) 213.0k (+900) at 19th, down 35%; and [CodeGraph](agents/codegraph.md) 79.5k (+812) at 20th, flat (+2%). OpenClaw is excluded from the board, so these off-board positions are counted the same way.
- **The research collections ran level.** academic-research-skills slowed 18% and scientific-agent-skills sped up 15%, which left their raw gains two apart (+991 against +989); academic-research-skills now leads by 92 (59,531 against 59,439), up from 90. [Gemini CLI](agents/gemini-cli.md) rose 126% (+452, 26th), with one stable release (`v0.72.0`). [QM](agents/qm.md) rose 609% (+413, 28th) on three desktop releases (`desktop-v0.1.8`–`v0.1.10`). [Grok Build](agents/grok-build.md) rose 320% (+240, 35th) with no commit since Sep 29. [LangChain](agents/langchain.md) rose 141% (+367, 29th) and passed 150k. [mini-swe-agent](agents/mini-swe-agent.md) gave back 39% (+217) after last window's 63% rise.
- Continuing to grow but outside the top 10 by gain (raw figures, 8 calendar days): [Hermes Agent](agents/hermes-agent.md) 268.0k (+1,949), [claude-mem](agents/claude-mem.md) 121.5k (+1,830), [Open Code Review](agents/open-code-review.md) 58.0k (+1,725), [OpenCode](agents/opencode.md) 230.8k (+1,709), [Pi](agents/pi.md) 125.4k (+1,590), [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 59.5k (+991), [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 59.4k (+989), [Claude Code](agents/claude-code.md) 158.0k (+947), [n8n](agents/n8n.md) 213.0k (+900), [CodeGraph](agents/codegraph.md) 79.5k (+812), [TradingAgents](https://github.com/TauricResearch/TradingAgents) 124.6k (+807), [Codex CLI](agents/codex.md) 137.2k (+804), [Browser Use](agents/browser-use.md) 122.7k (+638), [LiteLLM](agents/litellm.md) 64.4k (+523), [OpenHands](agents/openhands.md) 94.8k (+499), [Gemini CLI](agents/gemini-cli.md) 109.6k (+452), [Ruflo](agents/ruflo.md) 82.8k (+414), [QM](agents/qm.md) 16.2k (+413), [LangChain](agents/langchain.md) 150.3k (+367), [LangGraph](agents/langgraph.md) 45.8k (+360), [Langfuse](agents/langfuse.md) 38.2k (+332), [DeerFlow](agents/deer-flow.md) 86.1k (+306), [Goose](agents/goose.md) 57.3k (+290), [jcode](agents/jcode.md) 22.3k (+241), [Grok Build](agents/grok-build.md) 28.1k (+240), [mini-swe-agent](agents/mini-swe-agent.md) 10.3k (+217), [CrewAI](agents/crewai.md) 61.5k (+217), [nanobot](agents/nanobot.md) 50.5k (+207), [OpenHuman](agents/openhuman.md) 43.0k (+171), [Qwen Code](agents/qwen-code.md) 31.1k (+170), [agentmemory](https://github.com/rohitg00/agentmemory) 30.8k (+168), [Cline](agents/cline.md) 72.0k (+156), [anthropics/financial-services](https://github.com/anthropics/financial-services) 41.7k (+146), [ZCode](agents/zcode.md) 9.0k (+129), [eve](agents/eve.md) 6.2k (+122), [LlamaIndex](agents/llamaindex.md) 53.1k (+121), [12-factor-agents](https://github.com/humanlayer/12-factor-agents) 27.5k (+119), [Omnigent](agents/omnigent.md) 11.7k (+112), [Trail Code (Graft)](agents/graft.md) 11.6k (+101), [Aider](agents/aider.md) 50.3k (+91), [Letta (MemGPT)](agents/memgpt.md) 25.6k (+91), [AutoGPT](agents/autogpt.md) 188.3k (+78), [Open Interpreter](agents/open-interpreter.md) 69.0k (+58), [Kimi Code](agents/kimi-code.md) 8.4k (+56), [Continue](agents/continue.md) 36.6k (+53), [SWE-agent](agents/swe-agent.md) 20.9k (+44), [TrueForge](agents/trueforge.md) 6.7k (+41), [OpenHarness](agents/openharness.md) 16.3k (+33), [Flowise](agents/flowise.md) 55.6k (+15), [MiMoCode](agents/mimocode.md) 13.8k (+7), [CodeWhale](agents/codewhale.md) 41.2k (+3)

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
- **[Consumer personal agents](comparisons/personal-agents.md)** — the agents you hand your day to — ChatGPT dots, Gemini Task, Claude, Muse, Grok Bot, Cue, Doubao, Qwen, AutoGLM, Yuanbao, Today — compared on facts and control rather than popularity, because closed products have no public number to rank by.
- **[Agent Skills](comparisons/agent-skills.md)** — what a skill is, which agents load one, and the five largest collections and frameworks (mattpocock/skills, Superpowers, ECC, anthropics/skills, addyosmani/agent-skills) compared on kind, footprint, maintainer and license, plus what to check before installing someone else's. Collections are compared here rather than profiled.
- **[Observability & evaluation](comparisons/observability-and-evals.md)** — the layer under everything above: once an agent runs unattended, failure stops looking like a crash and starts looking like silent quality drift. Compares [Langfuse](agents/langfuse.md), Opik, Phoenix, Helicone, LangSmith and others — and untangles the four different things "open source" means in that field.

## Market Pulse

The three structural stories shaping selection right now — full records with dates and sources live in [market-events.md](market-events.md):

- **The `.claude/skills` wave holds five seats, and mattpocock/skills still leads Superpowers** (May 2026 → ongoing): curated skill collections and skills frameworks have held between two and six of the weekly heat top 10 for six months, and the count rotates rather than sitting still: 6/10, then 2/10, 3/10, 4/10, 5/10, 3/10, 4/10 for four windows, 5/10 for two (2026-11-11 and 11-18, the first times all five seats were general collections), 4/10 on 2026-11-25, and now **5 of 10** again (2026-12-03) as [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) returned: [mattpocock/skills](https://github.com/mattpocock/skills), [Superpowers](agents/superpowers.md), [ECC](agents/ecc.md), [anthropics/skills](https://github.com/anthropics/skills) and addyosmani/agent-skills, all general collections. mattpocock (338,397) leads Superpowers (332,021) by 6,376, so the largest collection this map tracks is a personal directory, the key-person risk this map has flagged since June; the lead widened slightly this window (5,716 against 5,654). ECC (315,687) is third. This map profiles the framework end through Superpowers and ECC, and compares collections on the [Agent Skills](comparisons/agent-skills.md) page.
- **The model ladder now has every rung filled at both vendors, and Google has a new top**: [Claude Fable 5.2](agents/claude-fable-5.md) (Nov 9), [GPT-6 Astra](agents/gpt-6-astra.md) (Sept 3) and Google's **Gemini 4 Carbon** (announced Oct 28, on the Gemini API Nov 10) sit at the top; below them are **Opus 5.5** (Sept 22), the mid tiers **Sonnet 5.5** (Sept 28, Claude Code's default) and **GPT-6.2 Sol** (Nov 17, Codex's default from Nov 20, succeeding GPT-6.1 Sol), and the lowest tiers, **GPT-6 Luna** (Sept 22) and **Claude Haiku 5.5** (Oct 7). On **Oct 26** OpenAI added **GPT-6.1 Terra**, selectable in Codex but not made a default. Google's **Gemini 4 Argon** opened to the paid API on **Oct 13** and was deprecated on **Dec 1** (API requests route to Carbon from Dec 15), and **Gemini 4 Neon** (Nov 18) sits between Carbon and **Gemini 4 Hydrogen** (Nov 12); and Meta released **Muse Wonder** on Oct 12. On the open side, **Kimi K3.1 Pro**'s weights went public by Nov 5. See [benchmarks & billing](comparisons/benchmarks-and-billing.md).
- **Product boundaries are collapsing upward**: OpenAI merged Codex into the ChatGPT app (July 9), and at DevDay (Sept 29) moved it further off the laptop with reusable cloud environments usable from any device — on the OpenAI side, "which coding agent" keeps turning into "how you use ChatGPT." The bundled default model changed twice in a month: [GPT-6 Astra](agents/gpt-6-astra.md) from `rust-v0.153.4` (Sept 4), then **GPT-6.1 Sol** from `rust-v0.159.1` (Sept 29), carried to the main release line by `rust-v0.161.0` (Oct 7). Since `0.162.0` (Oct 8) the TUI also follows the server's model default, so the effective default can change without a release, and on **Oct 14** OpenAI retired GPT-5.5 from Codex and ChatGPT for ChatGPT sign-in. The run of windows with no tracked coding agent changing a default in a release ended at five on Nov 9, though not at Codex: [Claude Code](agents/claude-code.md) moved its Fable default to 5.2 and [Pi](agents/pi.md) its `anthropic` provider default to Opus 5.5, while Codex's main default stayed GPT-6.1 Sol until **`rust-v0.171.0` (Nov 20) made it GPT-6.2 Sol**, the same day [Pi](agents/pi.md) `v1.6.0` did the same for its OpenAI providers. If you run Codex on defaults, pin the model id anyway — and know that a pinned model can be retired under you; the product will not hold either still for you. See [Codex](agents/codex.md).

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
| Consumer personal agent | [ChatGPT dots](agents/chatgpt-dots.md), [Gemini Task](agents/gemini-task.md), [Claude (Cowork)](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Muse (Meta)](agents/meta-muse.md), [Grok Bot](agents/grok-bot.md), [Cue (Manus)](agents/manus-cue.md), [Doubao](agents/doubao.md), [Qwen app](agents/qwen-app.md), [AutoGLM](agents/autoglm.md), [Yuanbao](agents/yuanbao.md), [Today](agents/today-ai.md) | Someone who wants to hand errands, inboxes, bookings or their phone to an agent sold as a product rather than run as software (see the [personal agents comparison](comparisons/personal-agents.md)) |
| General-purpose autonomous agent | [AutoGPT](agents/autogpt.md), [Agent Zero](agents/agent-zero.md), [BabyAGI](agents/babyagi.md), [Julep](agents/julep.md), [GenericAgent](agents/generic-agent.md), [ml-intern](agents/ml-intern.md), [WorkBuddy](agents/workbuddy.md), [Kimi Work](agents/kimi-work.md), [DeerFlow](agents/deer-flow.md) | Someone who wants autonomous, general-purpose task execution — ml-intern is the ML-specialized variant, while WorkBuddy and Kimi Work aim the same loop at desktop knowledge work rather than repositories |
| Build-your-own system | [LangChain](agents/langchain.md), [LangGraph](agents/langgraph.md), [CrewAI](agents/crewai.md), [LlamaIndex](agents/llamaindex.md), [Haystack](agents/haystack.md), [Semantic Kernel](agents/semantic-kernel.md), [DSPy](agents/dspy.md), [Pydantic AI](agents/pydantic-ai.md), [eve](agents/eve.md), [Microsoft Agent Framework](agents/microsoft-agent-framework.md) | Teams building their own agent platform instead of buying one |
| Runtime and tools | [n8n](agents/n8n.md), [MemGPT](agents/memgpt.md), [Open Interpreter](agents/open-interpreter.md), [LiteLLM](agents/litellm.md), [Flowise](agents/flowise.md), [CodeGraph](agents/codegraph.md), [Trail Code (Graft)](agents/graft.md), [CLI-Anything](agents/cli-anything.md), [claude-mem](agents/claude-mem.md), [Graphify](agents/graphify.md), [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md), [CC Switch](agents/cc-switch.md) | Teams that need workflow automation, code execution, LLM gateways, agent context infrastructure, agent-driven CLIs, or visual builders |
| Observability and evals | [Langfuse](agents/langfuse.md) | Someone whose agents already run in production and needs to know what they did, what they cost, and whether quality is drifting (see [observability & evaluation](comparisons/observability-and-evals.md)) |
| Browser agent | [Browser Use](agents/browser-use.md) | Someone whose task lives on a website with no API — a different question from how an agent edits files, because it decides what an agent may do as you on the open web |
| Self-hosted / local runtime | [AI Edge Gallery](agents/ai-edge-gallery.md), [Goose](agents/goose.md), [Hermes Agent](agents/hermes-agent.md), [OpenClaw](agents/openclaw.md), [Mercury Agent](agents/mercury-agent.md), [OpenHuman](agents/openhuman.md), [nanobot](agents/nanobot.md), [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md), [NanoClaw](agents/nanoclaw.md), [Rakazo](agents/rakazo.md), [Nod](agents/nod.md) | Users who need on-device privacy, long-running agents, local control, channels, devices, or personal-data life integration |

## Current Mainstream Coverage

116 profiled projects, grouped by what they are. Expand a group, or browse the full route/coverage tables in [agents/](agents/README.md).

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
<summary><strong>Consumer personal agents</strong> (12 products)</summary>

| Project | Route | One-line positioning |
| --- | --- | --- |
| [ChatGPT dots](agents/chatgpt-dots.md) | Consumer personal agent | OpenAI's always-on agent in ChatGPT — GPT-6 Astra, its own cloud computer, reachable in Slack, Teams and by call; Pro only, not in Europe |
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