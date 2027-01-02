# Changelog

[English](CHANGELOG.md) | [中文](zh/CHANGELOG.md)

Structural milestones of the map, newest first. The heat tables are refreshed every Wednesday; those routine updates are recorded in the git history and in the "Market events" timeline in [agents/README.md](agents/README.md), not here.

## 2027-01-02 — Marketing guide and a picked list of skills

- New guide: [AI agents for marketing and growth](use-cases/marketing-and-growth.md). It covers SEO, content, ads, app stores and sales, and says for each entry whether it is an agent, an app, a skill or an official connector.
- [scripts/skills.json](scripts/skills.json) holds 23 skills picked by use, each with its licence, whether it includes scripts, and what to know before installing. The website's Skills page reads it.

## 2027-01-01 — Licences, trademarks and quotations

- The [README](README.md#third-party-content-and-trademarks) now says what this repository's MIT License covers and what it does not: third-party names, trademarks, logos and quoted text. It also says that this map is not affiliated with the projects it describes.
- [CONTRIBUTING](CONTRIBUTING.md#legal-and-copyright-guardrails) says that contributions are released under the MIT License, and how to quote and credit third-party material.
- Fourteen profiles now name the licence in the "Open source" row and link to it.
- The longest README and guide quotations in five profiles are replaced with our own summaries. Two translated quotations in the Today profile are marked as our translation, and the Chinese DeepSeek Harness quotations now use the project's own Chinese text.
- Two old illustrations that showed vendor logos are removed. No page used them.

## 2027-01-01 — New profile: RocketRide

[RocketRide](agents/rocketride.md) is an open-source engine for AI pipelines and agents with a visual builder. The map now has 123 profiles.

- It joins the runtime and tools group and the [capability matrix](capabilities/matrix.md).
- Someone who makes it or works for its maker suggested it through an issue. The profile was written independently, from the docs, security advisories and source code; it was read, not run.
- The profile explains a critical security problem fixed in server 3.7.0, and a key setting that 4.0 renames and the current docs already use.

## 2026-12-31 — New guide: Which AI agent is best?

[Which AI agent is best?](use-cases/which-ai-agent-is-best.md) explains why a ranking cannot answer that, and gives five questions and a way to compare candidates.

- The [coding guide](use-cases/coding-automation.md) and the [personal agents comparison](comparisons/personal-agents.md) now open with a table of common situations: where to start, why, the trade-off and what else to compare. These are editorial starting points, not a ranking.
- **Corrected while checking them:** [Continue](agents/continue.md) is no longer maintained, and [Doubao](agents/doubao.md)'s phone assistant stopped operating apps on December 14 (media reports). Both had been described as current. [Cline](agents/cline.md) was described as asking before every important action; its current defaults do not ask before file edits.

## 2026-12-30 — New profile: Alma

[Alma](agents/alma.md) shows the coding agents you already run as chats on your computer and phone, and has an agent of its own. The map now has 122 profiles.

- It joins the workflow / orchestration layer, the [capability matrix](capabilities/matrix.md) and the guide to [running several coding agents in parallel](comparisons/parallel-coding-agents.md).
- The profile says what runs without asking, and that on the server version Alma's own agent runs its tools without asking by default. It was read, not run.

## 2026-12-30 — Personal agents page re-read

The [personal agents comparison](comparisons/personal-agents.md) was read again against the vendors' own pages, and the profiles behind it were corrected. The biggest changes are to [ChatGPT dots](agents/chatgpt-dots.md), [Skydive](agents/openai-skydive.md), [Gemini Task](agents/gemini-task.md) and [Claude Duet](agents/claude-duet.md). The page's log lists each one.

## 2026-12-28 — What "memory" means in 20 agents

[How memory works in 20 agents](capabilities/memory-records.md) records what each project stores, how it comes back, whether you can delete it, and what was read to find out. Everything was read, nothing was run.

- **Seven memory marks go from ● to ◐:** Agent Zero, LangGraph, MiMoCode, nanobot, OpenHuman, QM and Understand Anything. Thirteen keep ●.
- **Profiles corrected along the way.** [Letta](agents/memgpt.md) is rewritten around Letta Code. [QM](agents/qm.md) now runs only Pi, so it is no longer listed as a meta-harness. [Graft](agents/graft.md) is part of Trail-code. [CowAgent](agents/cowagent.md)'s new installs start with limited write access.
- **[Evidence records](capabilities/evidence-records.md):** the plan to give every mark a record is dropped. A record is added when a mark changes or is disputed, and the validation script checks the memory ones.
- **[Muse](agents/meta-muse.md) re-read:** now open in the EU, UK, India and more. Training on conversations is on by default, with an opt-out.
- **Personal agents:** each profile now says who it suits and what it costs you.
- **New profile: [Instinct](agents/instinct.md)**, an independent personal agent, 120 → 121. It also joins the [personal agents comparison](comparisons/personal-agents.md).

## 2026-12-28 — Cursor is now Grok Build

SpaceX renamed Cursor on November 30. The two profiles that share the new name are rewritten, and the comparisons, guides and tables that recommend it use both names.

- **[Grok Build desktop app (formerly Cursor)](agents/cursor.md):** what changed, which plans include other vendors' models, run modes, training, and the October security incident.
- **[Grok Build TUI](agents/grok-build.md):** now describes version 2. The old profile did not cover other vendors' models or handover to the cloud. Its public source is older than version 2. Its capability scores are updated.
- **[Suggest an agent](CONTRIBUTING.md#suggest-an-agent):** a short form for suggesting a project, open to its makers too.

## 2026-12-28 — Running several coding agents in parallel

A new guide, [How to run several coding agents in parallel](comparisons/parallel-coding-agents.md), covers git worktrees, what Claude Code and Codex already include, and how Orca, T3 Code, Paseo, herdr and Paradev differ, including which of them run commands without asking.

- **[Paseo](agents/paseo.md):** its tools for starting other agents are now on by default. The profile said they were off. Codex now starts in Auto-review there, not in a mode that asks you.
- **[herdr](agents/herdr.md):** notes the separate desktop and phone apps; the profile covers the terminal version.

## 2026-12-28 — OpenAI Agents SDK, Google ADK and Mastra

Three frameworks that the comparison guide could only mention now have full profiles, which brings the map to 120.

- **[OpenAI Agents SDK](agents/openai-agents-sdk.md):** small and quick to learn. Run records go to OpenAI by default.
- **[Google ADK](agents/google-adk.md):** five languages. Its documentation says approvals do not work with its database or Google Cloud session stores.
- **[Mastra](agents/mastra.md):** workflows, memory and channels for TypeScript products. Includes a warning about the malicious packages published in June 2026.
- **[AI agent frameworks compared](comparisons/agent-frameworks.md)** now covers all three and adds two head-to-head sections.

## 2026-12-28 — AI agent frameworks compared

A new guide, [AI agent frameworks compared](comparisons/agent-frameworks.md), covers LangChain, LangGraph, CrewAI, Pydantic AI, Microsoft Agent Framework, LlamaIndex, Haystack and eve: which to start with, how each saves progress and waits for a person, and what to check before committing.

- **[Semantic Kernel](agents/semantic-kernel.md)** now names Microsoft Agent Framework as its successor. The planners the profile praised had been removed from the product.
- **AutoGen** is archived, no longer in maintenance mode; [Microsoft Agent Framework](agents/microsoft-agent-framework.md) is updated.
- **[CrewAI](agents/crewai.md)** now covers Flows, checkpoints and human feedback. The old page said it was not suited to stateful, branching work.
- **[Capability matrix](capabilities/matrix.md):** human approval ○ → ◐ for LangChain, CrewAI, LlamaIndex, Haystack and Pydantic AI; Pydantic AI multi-agent ○ → ◐.

## 2026-12-27 — 30 older profiles checked against official sources

Thirty profiles that had not been updated for more than two months were compared with their projects' own sources; one, LangGraph, needed no change.

- **Shut down or inactive:** [Jules](agents/jules.md) closes on December 31, 2026 and has been taken out of the recommendations. [Aider](agents/aider.md) has had no commits since May 2026, so terminal recommendations now point to [OpenCode](agents/opencode.md).
- **Rewritten because the product changed:** [OpenHands](agents/openhands.md), [Julep](agents/julep.md), [OpenHuman](agents/openhuman.md), [jcode](agents/jcode.md) and [Mercury Agent](agents/mercury-agent.md).
- **Renamed:** the page called "Froge Code" is now [Automagik Genie](agents/froge-code.md). No product named Froge Code was found, and the old page mixed two different projects. The address is unchanged.
- **Safety defaults added** where a tool acts without asking or without a sandbox: [OpenClaw](agents/openclaw.md), [Goose](agents/goose.md), [eve](agents/eve.md) and others.
- **[Capability matrix](capabilities/matrix.md):** eve deployment control ◐ → ●; Kimi Work human approval ○ → ◐; jcode memory ● → ◐; OpenHuman deployment control ● → ◐ and delivery surfaces ◐ → ●; Mercury delivery surfaces ◐ → ●; Julep re-scored for version 3 (memory ● → ◐, approval ○ → ●, scheduling ● → ◐).

## 2026-12-27 — Licences checked against their sources

Every profile marked open or partly open was compared with the licence file in its repository, or with the model card for open weights. Corrections: the **[GLM-5.3](agents/glm-5.md)** weights are under a custom GLM-5.3 License, not Apache-2.0, which covers only the GitHub code (5, 5.1, 5.2 and 5.3-Flash are MIT). [AutoGPT](agents/autogpt.md)'s current platform is Polyform Shield. [LiteLLM](agents/litellm.md) and [Flowise](agents/flowise.md) have commercially licensed enterprise code. [Qwen3-Coder](agents/qwen3-coder.md)'s main checkpoints are Apache-2.0. [ml-intern](agents/ml-intern.md) is archived and moved into HuggingChat. [Flowise](agents/flowise.md)'s team announced in August 2026 that it is winding down; this map had missed the announcement.

The [Open Interpreter](agents/open-interpreter.md) profile is rewritten: the repository now holds a Rust coding agent forked from Codex under Apache-2.0, not the earlier Python tool.

## 2026-12-27 — Windsurf is now Devin Desktop

The [Windsurf profile](agents/windsurf.md) is rewritten: Cognition renamed the product Devin Desktop on June 2, 2026 and removed its Cascade agent on September 8, and this map had not recorded either. The page keeps its address. It now covers what changed, the new local agent, third-party agents through ACP, quotas, and how it differs from [Devin](agents/devin.md). In the [capability matrix](capabilities/matrix.md), its **multi-agent** mark goes from ○ to ◐ for parallel sessions, worktrees and preview subagents.

## 2026-12-27 — Decision chart and social preview card

[Where To Start](README.md#where-to-start) and the [coding automation guide](use-cases/coding-automation.md) now open the choice as a chart: three questions, each narrowing the coding agents to start with. A bilingual social preview card is in `assets/social-preview.png`; it carries no counts or dates, so it does not go stale.

## 2026-12-27 — New banner and two new charts

The home page banner is redrawn as a transit map: five lines radiate from the center for the five decisions, with one station per route, its profile count and up to two sample projects, and the week's top star gains on a departure board. It replaces an April illustration that still showed four regions. Two charts are new: this week's star gains as bars, and a heatmap that counts core strengths per group from the [capability matrix](capabilities/matrix.md). The ranking trend chart now covers the last 12 windows at a readable size, names every project on the chart, and gives Orca, T3 Code and DeepSeek Harness their own colors. All of them are drawn from the repo's own data, regenerate with each weekly refresh, and fail validation if they fall behind. The route map now names Claude Fable 5.2 instead of 5.1.

## 2026-12-23 — Claude 5.6 defaults, Cline's new owner and Antigravity's model table recorded

The [Claude Code](agents/claude-code.md) profile and every page that names its current defaults now say Opus 5.6 and Sonnet 5.6 (Dec 21, on most plans). [Benchmarks & billing](comparisons/benchmarks-and-billing.md) adds rows for Claude Opus 5.6, Claude Sonnet 5.6 and Gemini Helium, records the GPT-6.3 Astra scores Anthropic published, and adds Mistral 5 Flash Preview to the open-weights table. The [Cline](agents/cline.md) profile records its acquisition by Replit and the January 15, 2027 end of Cline credits and ClinePass. The [Antigravity](agents/antigravity.md) model table was re-read. Correction: the [Codex](agents/codex.md) profile and the home page missed that `rust-v0.176.0` (Dec 10) reversed the automatic-approval default recorded on Dec 9; both now give the full sequence, including its return in `rust-v0.180.0` (Dec 23). The [Orca](agents/orca.md) profile adds Orca Bots (Nov 19), which it had missed, and raises its memory and scheduling scores in the [capability matrix](capabilities/matrix.md). Correction: the Orca, [Paradev](agents/paradev.md), [T3 Code](agents/t3-code.md) and [Paseo](agents/paseo.md) profiles said Orca leaves permissions to each agent; by default it launches them with permission prompts bypassed. The [coding automation guide](use-cases/coding-automation.md) compares steering agents in a workbench with issue-to-PR handoff. Profile count unchanged at 117.

## 2026-12-16 — Skydive profiled (117 profiles); Codex's new default recorded; Understand Anything's move followed

OpenAI's **[Skydive](agents/openai-skydive.md)** (Dec 14), real-time computer use in the ChatGPT desktop app for macOS, joins the **consumer personal agent** route as the thirteenth agent on the [personal agents](comparisons/personal-agents.md) page, 116 → 117. The [Gemini Task](agents/gemini-task.md) profile records the new Gemini agent (Dec 14), an "Agent" tab in the Gemini app.

The [Codex](agents/codex.md) profile, the [coding CLI comparison](comparisons/coding-cli-agents.md) and the [GPT-6 Astra](agents/gpt-6-astra.md) profile record that `rust-v0.177.3` (Dec 11) made GPT-6.3 Astra the bundled default, replacing GPT-6.2 Sol. The [benchmarks & billing](comparisons/benchmarks-and-billing.md) page adds a GPT-6.3 Astra row (no benchmark figure) and DeepSeek's V4.1-Flash-1214 point update to the open-weights table. [Understand Anything](agents/understand-anything.md) moved from `Egonex-AI` to `KnowifyLab`; its profile links and its star tracking moved with it. The 2026-12-09 market-events entry now notes that GitHub moved Kimi K3's Copilot retirement to December 18.

## 2026-12-09 — Codex approval default recorded; eight repos enter tracking; last window's length corrected

The [Codex](agents/codex.md) profile records that `rust-v0.175.0` sends approval prompts in eligible OpenAI-provider sessions to an automatic reviewer unless `approvals_reviewer` is set. The [benchmarks & billing](comparisons/benchmarks-and-billing.md) open-weights table adds Qwen4-35B-A3B (Apache-2.0), with no score because its card publishes results only as an image. The eight repos profiled on 2026-12-03 enter star tracking. The 2026-12-03 window note in the [agents index](agents/README.md) and the [rankings](rankings/README.md) read-out are corrected in place: that window ran 8.00 days, not about 7.71, so its elapsed-time comparisons were recomputed.

## 2026-12-03 — Eight profiles added (116 profiles): gstack, CC Switch, Understand Anything, Claude Code Router, Paradev, Rakazo, Nod and cc-haha

The coverage scan in this week's refresh named eight repos this map had never mentioned; all eight are profiled here. [gstack](agents/gstack.md) joins the agentic skills frameworks next to Superpowers and ECC, and is listed in [agent skills](comparisons/agent-skills.md) and among the projects the [capability matrix](capabilities/matrix.md) deliberately does not score. [Paradev](agents/paradev.md) (formerly Superset) joins the workflow / orchestration layer. [Understand Anything](agents/understand-anything.md), [Claude Code Router](agents/claude-code-router.md) and [CC Switch](agents/cc-switch.md) join runtime and tools; Understand Anything is added to [memory approaches](comparisons/memory-approaches.md), and the two gateways to the [landscape table](comparisons/mainstream-agent-landscape.md) next to LiteLLM. [Rakazo](agents/rakazo.md) and [Nod](agents/nod.md) join the self-hosted runtimes and are added to [personal agents](comparisons/personal-agents.md) and memory approaches. Seven are scored in the capability matrix; the self-hosted Standouts note now corrects "the only ● on human approval", which stopped being true with Rakazo and Nod. [cc-haha](agents/cc-haha.md) joins direct execution with its provenance stated first: by its own first README and LICENSE, its engine is built from Claude Code source leaked on 2026-03-31, and its current license is a custom noncommercial one. All eight are in `catalog.json` with `"tracked": false` and enter star tracking at the next refresh.

## 2026-12-03 — Gemini 4 Argon marked deprecated; nine repos enter tracking; Flowise archived

The [benchmarks & billing](comparisons/benchmarks-and-billing.md) Argon row now records Google's Dec 1 deprecation (API requests route to `gemini-4-carbon` from Dec 15), and the [Gemini CLI](agents/gemini-cli.md) profile records that Google dates the `gemini-2.5-pro` → `gemini-3.8-flash` API routing from Dec 1, while the CLI's source default is still `gemini-2.5-pro`. The eight profiles added on 2026-11-27 entered star tracking, and so did [Microsoft Agent Framework](agents/microsoft-agent-framework.md), whose repository is public again with its star count restarted at 137. [Flowise](agents/flowise.md) carries a dated note that its repository is archived.

## 2026-11-27 — Eight profiles added (108 profiles): T3 Code, Paseo, herdr, oh-my-pi, CowAgent, QwenPaw, ZeroClaw and NanoClaw

A coverage scan by product shape found eight in-scope open-source projects this map had never mentioned. Three join the workflow / orchestration layer next to [Orca](agents/orca.md): [T3 Code](agents/t3-code.md) and [Paseo](agents/paseo.md), which drive the coding agents you already have from one server with desktop, web and phone clients, and [herdr](agents/herdr.md), a terminal workspace for agents. [oh-my-pi](agents/oh-my-pi.md), a fork of [Pi](agents/pi.md), joins direct execution. Four join the self-hosted runtimes next to [nanobot](agents/nanobot.md): [CowAgent](agents/cowagent.md), [QwenPaw](agents/qwenpaw.md), [ZeroClaw](agents/zeroclaw.md) and [NanoClaw](agents/nanoclaw.md). All eight are scored in the [capability matrix](capabilities/matrix.md); CowAgent and QwenPaw are added to [memory approaches](comparisons/memory-approaches.md). They are in `catalog.json` with `"tracked": false` and enter star tracking at the next refresh (run on 2026-12-03). DeepSeek-Reasonix was considered and left out: its repository was archived on 2026-11-12. The direct-execution matrix note now also lists CodeBuddy, which was left out of the delivery-surfaces sentence.

## 2026-11-25 — Gemini 4 Neon joins the benchmark table; GPT-6.2 Sol recorded as Codex's and Pi's default; DeerFlow and nanobot tracked

[Benchmarks & billing](comparisons/benchmarks-and-billing.md) adds Gemini 4 Neon with Google's Terminal-Bench 4.1 and FrontierCode 2.0 scores, and the GPT-6.2 Sol and GPT-6.1 Sol rows now record the Nov 20 default change in [Codex CLI](agents/codex.md) `rust-v0.171.0` and [Pi](agents/pi.md) `v1.6.0`; the Codex, Pi and GPT-6 Astra profiles, the coding CLI comparison and the home page's Market Pulse are updated to match. [Gemini Task](agents/gemini-task.md)'s prerequisite is renamed from Keep Activity to History, following Google's help page. [DeerFlow](agents/deer-flow.md) and [nanobot](agents/nanobot.md) enter star tracking.

## 2026-11-19 — Consumer personal agents and Agent Skills pages re-reviewed

Both pages missed the 2026-11-18 refresh and were re-read against first-party sources a day later. [Consumer personal agents](comparisons/personal-agents.md): Gemini Task went free in six countries on Nov 17 and its Task models are now Hydrogen, Neon and Carbon by plan; Muse opened in Australia, and its Regions cell is corrected to include Canada and Japan; Cue's surfaces are updated; the [Gemini Task](agents/gemini-task.md) and [Muse](agents/meta-muse.md) profiles get the same fixes. [Agent Skills](comparisons/agent-skills.md): stars move to the 11-18 snapshot, addyosmani/agent-skills has 26 skills and ten commands, ECC's README now says 327 skills and 72 agents (also updated in [its profile](agents/ecc.md) and the indexes), and several rows are corrected: the Claude API row separates the Messages API from Managed Agents and VS Code's skill folders are listed per harness. The page also notes that Claude Code's docs say the built-in `pdf` and `xlsx` skills sync into it, contradicting Anthropic's overview.

## 2026-11-18 — DeerFlow and nanobot profiled (100 profiles)

[DeerFlow](agents/deer-flow.md) (`bytedance/deer-flow`, MIT) joins the general-purpose autonomous agent route, and [nanobot](agents/nanobot.md) (`HKUDS/nanobot`, MIT) joins the self-hosted / local runtime route. Both are scored in the [capability matrix](capabilities/matrix.md) (whose "broadest profile" line also gains Omnigent, which it had left out), nanobot is added to [memory approaches](comparisons/memory-approaches.md), and both are in the catalog as pending pickups.

## 2026-11-18 — GPT-6.2 and Gemini 4 Hydrogen join the benchmark table; Antigravity's model table re-read; Microsoft Agent Framework paused from tracking

[Benchmarks & billing](comparisons/benchmarks-and-billing.md) adds GPT-6.2 Astra, GPT-6.2 Sol and Gemini 4 Hydrogen. The [Antigravity](agents/antigravity.md) model table is re-read against Google's page: it adds Carbon, Hydrogen and the two Orchestrator options, and updates the removal date for Claude 4.6 and GPT-OSS-120b from November 2 to November 18. `microsoft/agent-framework` returned 404 at this refresh, so [Microsoft Agent Framework](agents/microsoft-agent-framework.md) is out of star tracking until the repo returns or a new home is confirmed; the profile carries a dated note.

## 2026-11-11 — Claude Fable profile moves to 5.2; Gemini 4 Carbon and Kimi K3.1 Pro join the benchmark tables

[Claude Fable](agents/claude-fable-5.md) is updated in place to Fable 5.2 / Mythos 5.2 (November 9 2026); the profile keeps its original path so existing links hold, and current-state links across the map now name 5.2. [Benchmarks & billing](comparisons/benchmarks-and-billing.md) adds Gemini 4 Carbon, which this map missed when Google announced it on October 28, and adds Kimi K3.1 Pro to the open-weights table now that its weights are public.

## 2026-11-04 — This map no longer lists or compares prices

Price figures, price columns and cost rankings are removed from every page, including past market events and this changelog; earlier versions remain in git history. `comparisons/cost-and-benchmarks.md` is now [`comparisons/benchmarks-and-billing.md`](comparisons/benchmarks-and-billing.md), which keeps benchmark scores and how each agent bills. Billing mode (open source, subscription, metered), plan availability and regions stay.

## 2026-11-04 — Heat ranking reissued on its Wednesday date

The edition dated 2026-11-03 ran a day early, on a Tuesday, over a 6-day window. This edition replaces it with the window 2026-10-28 → 2026-11-04. The 11-03 window is removed from `history.json`'s `windows`, so the [charts](rankings/README.md) and window counts do not count it; its fetch stays in `raw`. Notes now compare on elapsed time, because fetches in the last two windows were about 6.24 and 7.45 days apart even though both read as 7 days by date.

## 2026-11-03 — Five coverage-gap repos enter tracking

Graphify, ECC, Orca, claude-mem and Paperclip, profiled on 2026-10-28, are now polled for stars, taking the tracked set from 57 to 62. They appear on the [category boards](rankings/README.md) now, with ECC third on the [skill board](rankings/skill-verticals.md); their first measured gains come next window. The profile count stays at 98. The ECC and Superpowers profiles are corrected to their current READMEs, as the 2026-11-01 entry below flagged.

## 2026-11-01 — A new comparison page: Agent Skills

**A new comparison page, [Agent Skills](comparisons/agent-skills.md)**, follows Anthropic's Oct 22 donation of the standard to the Agentic AI Foundation. The profile count stays at 98.

- **What a skill is and where it runs.** The page gives the format and its progressive-disclosure loading costs from Anthropic's docs. It sets a skill apart from a prompt, MCP, a plugin and a Project in each owner's own words, and lists the folder and invocation for each agent whose own docs document support: Claude apps, Claude Code, the Agent SDK, the API, Codex and ChatGPT, Cursor, Copilot in VS Code, Gemini CLI and OpenCode.
- **Collections are compared here, not profiled.** The existing policy holds: curated skill collections are content assets, not agent surfaces. Superpowers, mattpocock/skills, ECC, anthropics/skills and addyosmani/agent-skills share one table, with kind, skill count, covered agents, footprint, maintainer, license and 2026-10-28 stars. The "70+ platforms" and "1 million skills" figures are labelled as Anthropic's own.
- **Safety from the source.** Anthropic's guidance to use skills only from trusted sources and to audit them like software is quoted, together with Claude Code's warnings on `allowed-tools` and shell injection, and the context cost every installed skill carries.
- Found on the way, not yet corrected in the profiles (corrected 2026-11-03): ECC's README now gives 314 skills and 98 commands, against 311 and 97 in [its profile](agents/ecc.md). Superpowers' README lists 16 install targets and a seven-skill workflow, and [its profile](agents/superpowers.md) names fewer.

## 2026-10-31 — Today profiled

**[Today](agents/today-ai.md)**, a personal AI assistant built around memory and proactive help, joins the **consumer personal agent** route as the twelfth agent on the [personal agents](comparisons/personal-agents.md) page, 97 → 98. It ships as a China edition (todayai.cn, operated by 汇翮（上海）智能科技有限公司) and an international edition (today.ai, sold on the App Store by Today AI PTE. LTD.). Every fact in the profile comes from its own site, privacy policies, terms, App Store, Google Play and Chrome Web Store pages; the founder, launch date and financing are reported only by media and are marked *media*. The new-user offer follows the site's current "300 million tokens + 3 months of Pro", not the "100 million tokens + one month" media reported on Oct 22. On the capability grid, Approval controls is ◐ (only "you confirm or take over key steps" is written) and Multi-agent is **?**.

## 2026-10-30 (later) — TRAE profiled

**[TRAE](agents/trae.md)**, ByteDance's AI IDE, joins the **editor-centric** route next to Cursor, Windsurf and Google Antigravity, 96 → 97. It ships as separate international and China editions with different model lists. Its own docs say chat interactions, including code snippets and AI outputs, "may be used for analytics, product improvement, and model training" unless each signed-in user turns on Privacy Mode; the profile puts that in the Quick Read. There is no public CLI for individuals (TRAE CLI 2.0 is only on the China enterprise flagship plan); the MIT `bytedance/trae-agent` research CLI is noted in the profile but not tracked, because TRAE's docs never say the IDE uses it. TRAE gets a scored matrix row and a mention among the editor-centric exclusions on the terminal CLI comparison.

## 2026-10-30 — Google Antigravity and Tencent CodeBuddy profiled, and an accuracy audit across the map

Two coding products the map had only mentioned in passing are now profiled, 94 → 96:

- **[Google Antigravity](agents/antigravity.md)** joins the **editor-centric** route: Google's agent-first platform (desktop agent app, the `agy` CLI, the standalone IDE, six editor extensions, a Python SDK) on one harness. Writing it surfaced the largest error this audit found: **since 2026-06-18 Google has moved free-tier, Google One, AI Pro and AI Ultra users off Gemini CLI to Antigravity CLI**, while the [Gemini CLI](agents/gemini-cli.md) profile and the comparison pages still led with its free tier. Both are corrected in place with a dated note; Antigravity CLI gets its own row in the [terminal coding CLI comparison](comparisons/coding-cli-agents.md).
- **[CodeBuddy](agents/codebuddy.md)** joins **direct execution**: Tencent Cloud's coding line (plugin, CodeBuddy IDE, CodeBuddy Code CLI), which shares an account and credit balance with [WorkBuddy](agents/workbuddy.md). It is closed source (no tracked repository), so it does not enter the heat ranking.
- Both get scored rows in the [capability matrix](capabilities/matrix.md).

**The audit** re-read every profile and hub page against the 2026-10-28 snapshot, the map's own market-events record and, for the riskiest claims, the vendors' pages. Corrected in place: Opus 5 still described as Claude Code's default (Opus 5.5 since Sept 22, Sonnet 5.5 since Sept 28); GPT-5.5 still listed as running in Codex and ChatGPT (retired Oct 14); Codex's default given as GPT-5.x; stale star figures and "days old" ages; two renamed repositories (`trailhq/Trail-Code`, `openinterpreter/openinterpreter`); missing rows in the agents index (eight profiles and the observability route); lines present in English but missing in Chinese on six profiles; and an internally contradictory sentence about Gemini 4 Argon's availability.

## 2026-10-28 (later) — A coverage-gap audit: five large projects this map had never named

The weekly new-repo scan surfaced established repositories, each over 100k stars, that appeared nowhere in the map: not in a profile, the catalog, the watchlist or any table. They had been missed because the scan looks at *recently created* repos. Five are now profiled, 89 → 94:

- **[Orca](agents/orca.md)** (`stablyai/orca`, MIT) and **[Paperclip](agents/paperclip.md)** (`paperclipai/paperclip`, MIT) join the **workflow / orchestration layer**: Orca runs any CLI coding agent side by side in its own worktree; Paperclip is a self-hosted control plane that runs a team of agents with tickets, budgets, approvals and routines. Both get scored rows in the [capability matrix](capabilities/matrix.md).
- **[ECC](agents/ecc.md)** (`affaan-m/ECC`, MIT) joins **[Superpowers](agents/superpowers.md)** as an **agentic skills framework**, and like it is listed in the matrix's "does not score" section, because it runs inside a host agent.
- **[claude-mem](agents/claude-mem.md)** (`thedotmack/claude-mem`, Apache-2.0) and **[Graphify](agents/graphify.md)** (`Graphify-Labs/graphify`, Apache-2.0) join **runtime and tools**. Both get matrix rows and a place on the [memory approaches](comparisons/memory-approaches.md) page: claude-mem as bolt-on passive recall, Graphify as a third storage decision for code graphs, after CodeGraph and Graft.
- All five enter the catalog with `tracked: false` and start polling stars at the next weekly refresh. Their absence also means every "N-th largest tracked repo" statement before this date was made over a narrower set.

**Looked at and deliberately not added:** `morluto/rea` (an MCP bridge to reverse-engineering tools, about 396k stars, of which about 376k arrived in the 20 days since its own README marked 20k on Oct 8). It is a domain tool rather than an agent, its star curve has no precedent on this map and its stargazers cannot be audited, so it stays off the heat board until it has a few windows of rate data. Despite its `dsh-plugin` topic, it is not a DeepSeek Harness plugin. `Leonxlnx/taste-skill` and `tt-a1i/archify` (over 90k each) are single skills, and the map tracks curated collections, not individual skills.

## 2026-10-28 — GPT-6.1 Terra is recorded, and Claude Duet and Cue's new documentation reach the personal-agents page

- **[Benchmarks & billing](comparisons/benchmarks-and-billing.md)** adds **GPT-6.1 Terra** (Oct 26), and the "as of" date moves to Oct 28.
- **[Consumer personal agents](comparisons/personal-agents.md)**: first weekly "Recent changes" entry — Anthropic's separate **Claude Duet** app (Oct 21), **profiled as the eleventh personal agent** ([Claude Duet](agents/claude-duet.md); 88 → 89 profiles), and Cue's Scheduling and Memory cells moved from **?** to ◐ on its App Store description. Dated notes added to the [Claude (Cowork)](agents/claude-cowork.md) and [Cue](agents/manus-cue.md) profiles.
- **An update to last week:** OpenCode's Oct 17 incident now has a vendor statement on record; the dated line in the [agents timeline](agents/README.md) is updated in place.

## 2026-10-21 (later) — A fifth decision: consumer personal agents, listed and compared rather than ranked

The map gains a **fifth route group, "Hand off your day"**, with one route — **consumer personal agent** — and ten profiles: [ChatGPT dots](agents/chatgpt-dots.md), [Gemini Task](agents/gemini-task.md), [Claude (Cowork)](agents/claude-cowork.md), [Muse](agents/meta-muse.md), [Grok Bot](agents/grok-bot.md), [Cue](agents/manus-cue.md), [Doubao](agents/doubao.md), [Qwen app](agents/qwen-app.md), [AutoGLM](agents/autoglm.md) and [Yuanbao](agents/yuanbao.md). The map now holds **88 profiles in 16 routes**.

- **A new comparison page, [consumer personal agents](comparisons/personal-agents.md)**, with a fact table (form, status, where it works, model, regions), a capability grid on consumer-fit dimensions, three selection questions, and a dated "Recent changes" log refreshed with the weekly update.
- **No popularity ranking, on purpose.** These products are closed and have no public number comparable to GitHub stars; downloads and active-user figures are second-hand and inconsistently defined. Ranking on them would contradict this map's first-party-source rule. Cells the vendor does not document are marked **?** rather than guessed.
- None of these products is open source; AutoGLM is the exception in part, through its Apache-2.0 Open-AutoGLM framework. They are not tracked in the heat ranking. The [capability matrix](capabilities/matrix.md) points to the new grid instead of scoring them on columns closed products never disclose.

## 2026-10-21 — Two Meta rows are added, and a correction reaches the rows it missed

Three structural changes landed with this week's refresh, alongside the routine heat-table update.

- **Two new Meta rows in [benchmarks & billing](comparisons/benchmarks-and-billing.md).** Muse Wonder (October 12; recorded one window late) in the main table, and Muse Spark Open (October 15, 816B / 42B active, Muse Model License) in the open-weights tier. The Muse Spark rows are relabelled from 1.2 to 1.3, the model Meta now names.
- **The [GPT-5.5 profile](agents/gpt-5.5.md) records its October 14 retirement** from Codex and ChatGPT for ChatGPT sign-in. It is in [market-events](market-events.md).
- **A correction finished where it should have been made.** Last week's CodeWhale correction changed the profile but not the one-line descriptions in the home-page catalog and the [agents index](agents/README.md); those four rows (EN and zh) now say provider-neutral. The stale "205k stars" in OpenCode's catalog rows is updated to 219k.

The heat-ranking read for the window is in [agents/README.md](agents/README.md): OpenCode 2.0 broke out to #3, DeepSeek Harness passed Hermes Agent in total stars, Superpowers crossed 300k, and Pi's 20-window run — the longest on the board ever to end — is over.

## 2026-10-14 — Haiku 5.5 and Gemini 4 Argon are recorded, and two tracked repos moved

Two structural changes landed with this week's refresh, alongside the routine heat-table update.

- **Two new rows in [benchmarks & billing](comparisons/benchmarks-and-billing.md):** Claude Haiku 5.5 (October 7) and Gemini 4 Argon (opened to the paid API October 13 — the first Google row). Both are recorded in [market-events](market-events.md). The 5.5-family and GPT-6 model profiles remain the open backlog item.
- **Two upstream moves, migrated rather than papered over.** `trailhq/Graft` is now `trailhq/Trail-Code` ("Trail-code, previously graft"), with a Trail learnings layer in front of the unchanged `graft` CLI; the [profile](agents/graft.md) keeps its file name and carries a dated note. `Hmbown/CodeWhale` had moved to `codewhale-hq/Codewhale` before the October 7 fetch — this map missed it for a window — and its README is now provider-neutral with 40+ routes, so the [CodeWhale](agents/codewhale.md) profile, the [CLI comparison](comparisons/coding-cli-agents.md) row and the [landscape](comparisons/mainstream-agent-landscape.md) row are corrected in place; the old "DeepSeek + MiMo native, narrow model set" framing was out of date. Both slugs are re-keyed across `tracked-repos.txt`, `catalog.json`, `snapshot.json` and `history.json` so the gain history stays continuous.

Housekeeping: `browser-use/jev-ultrafast` (22.9k, no push since September 30) is recorded inside the [Browser Use](agents/browser-use.md) profile as a sibling repository rather than profiled. The heat-ranking read for the window is in [agents/README.md](agents/README.md): mattpocock/skills posted its largest 7-day gain on record, the skills wave rose to four seats, and the spike rule paid out on OpenHuman.

## 2026-09-30 — ZCode was open-sourced ten days before this map noticed, and both mid tiers turn over

Two structural changes landed with this week's refresh, alongside the routine heat-table update.

- **A correction made at source: [ZCode](agents/zcode.md) is open source.** Zhipu published the client, backend and agent CLI as `zai-org/ZCode` under Apache-2.0 on September 20; this map's profile, [capability matrix](capabilities/matrix.md) row note and [landscape table](comparisons/mainstream-agent-landscape.md) all still said "closed". All three are corrected in place with dated notes, the matrix score is kept (a source drop that authenticates against the vendor's service is not a self-hosted deployment), and the repo is catalogued with `tracked: false` to enter the boards next refresh. [Codex](agents/codex.md)'s model paragraph is also updated: its bundled default is no longer Astra.
- **Two new rows in [benchmarks & billing](comparisons/benchmarks-and-billing.md):** Claude Sonnet 5.5 (Sept 28) and GPT-6.1 Sol (Sept 29), both made their vendor's coding-agent default within a day. Model profiles for the 5.5 family and the GPT-6 tiers remain a follow-up.

Housekeeping: [Graft](agents/graft.md) entered tracking (56 tracked slugs), and the pending-pickup line in the weekly playbook, stale since 2026-08-27, now names the current pending entry. The heat-ranking read for the window is in [agents/README.md](agents/README.md).

## 2026-09-24 — Graft joins the map, and Opus 5.5 and GPT-6 Sol and Luna ship

Three structural changes landed with this week's refresh, alongside the routine heat-table update.

- **A 78th profile: [Graft](agents/graft.md)** (`trailhq/Graft`, MIT, TypeScript, 9.1k). It was held on 2026-08-27 for overlap with [CodeGraph](agents/codegraph.md); four weeks and +69% later the overlap resolved into a real distinction worth a page — CodeGraph serves a SQLite index over MCP, Graft writes the code graph as linked markdown the agent reads with its ordinary file tools. Wired into the route tables, the coverage tables, the capability matrix, [memory approaches](comparisons/memory-approaches.md) (now seven approaches, not six) and the route map.
- **Both vendors shipped below their own ceiling on the same day.** [Claude Opus 5.5](market-events.md#september-22-2026--opus-55-and-gpt-6-sol-and-luna-ship-on-the-same-day) and GPT-6 Sol / Luna, all on September 22. [Benchmarks & billing](comparisons/benchmarks-and-billing.md) now carries three new rows and a takeaway that `GPT-6 Sol` is not `GPT-5.6 Sol`. Model profiles for the 5.5 family and the GPT-6 lower tiers remain a follow-up.
- **A maintenance finding, fixed and stated rather than silently corrected.** The "More window notes" block on both home pages was last rewritten on 2026-09-01 and survived the 09-09 and 09-17 refreshes unchanged, still publishing that window's 5-day figures and a skills-wave count the main bullets above it already contradicted. It is regenerated from this window's fetch, and the off-board growth list is now produced from the snapshot rather than typed by hand. The market-events timeline was also out of chronological order at the top and has been resequenced.

The heat-ranking read for the window is in [agents/README.md](agents/README.md): [Open Code Review](agents/open-code-review.md) confirmed its Trending spike, [Claude Code](agents/claude-code.md) took its first top-ten seat in 23 recorded windows, and last window's confirmation of TradingAgents failed — the second failed confirmation in two windows, which is recorded as a weakness in the board's own two-window rule rather than as a one-off.

## 2026-09-06 — Audit pass: four findings, and a correction that had not been made at source

A full review of everything changed on 2026-09-06 — 76 files — covering EN/zh structural parity, cross-file number consistency, and prose. Four findings, three of them introduced the same day.

- **A corrected claim was never corrected at source.** The coverage-audit entry below said the August "Meta closes the first-party coding-CLI field" claim was wrong, but left the August entry asserting it, headline included. Now corrected in place: the headline reads "Meta **Enters** The Vendor-CLI Field", a dated note names the error, and the original paragraph stays under it rather than being silently rewritten. The July roll-call it came from had omitted [Gemini CLI](agents/gemini-cli.md) and [Qwen Code](agents/qwen-code.md), both already shipping.
- **"Three weeks" was wrong in eight places, and always in the same direction** — flattering a growth rate and shortening a scanning failure. DeepSeek Harness published Aug 13; the audit ran Sept 6. That is 24 days. Same slip on the Sonnet 5 → Opus 5 gap. Corrected to "24 days" and "three and a half weeks" in both languages.
- **A star count disagreed with the stamped snapshot** (213.8k in prose against 213,948 in `snapshot.json`, because the profile predated the refresh). Normalized.
- **Quote-style mixing introduced by a tooling workaround** in seven zh files. Normalized; two pre-existing cases left alone.

Verified clean: 32 EN/zh document pairs with identical heading counts, table rows and profile-link sets; all three profile counts at 77; benchmark figures consistent wherever they repeat.

The standing lesson, added to the weekly-update gotchas: **comparative superlatives and elapsed-time claims get recomputed from data every edition, not reasoned about** — and a correction published in a new entry is not a correction until the original text changes.

## 2026-09-06 — The capability matrix closes: 67 scored, 10 deliberately not

The matrix had drifted into describing a map that no longer existed — 49 rows against 77 profiles, with no statement of which absences were decisions.

- **Nine rows for the day's new product profiles**: OpenCode, Gemini CLI, Qwen Code and ZCode on direct execution; DeepSeek Harness on the harness route; Microsoft Agent Framework on build-your-own; WorkBuddy and Kimi Work on self-hosted; and a **new Browser Agents section** for Browser Use.
- **Nine more backfilled** from the pre-existing gap: Semantic Kernel, Haystack, Pydantic AI, DSPy, Agent Zero, Julep, GenericAgent, ml-intern, Froge Code.
- **A new section, "What This Matrix Deliberately Does Not Score"**, covering the ten that stay out and why: the eight model profiles (every column here is an agent-product property a model does not have), [Superpowers](agents/superpowers.md) (a skills framework running inside other agents — a row would measure the host), and [BabyAGI](agents/babyagi.md) (a historical and educational entry whose own profile says it is not a production tool).

The section closes the loop: *if a project is profiled and has none of those reasons, a missing row is a backlog item rather than a decision.* A script check confirms every profile without a row is named there.

The "Terminal Coding CLIs" section is renamed **"Direct-Execution Agents (Terminal & Desktop)"** to hold ZCode, which is a desktop GUI; no anchor links pointed at the old heading. Scoring took reading the profile bodies rather than mapping their own "Capability Shape" tables — those use project-specific dimensions (Pydantic AI's are type safety and dependency injection; BabyAGI's are historical influence and educational value) that do not map onto these nine columns.

## 2026-09-06 — Coverage audit: five profiles the map was already relying on

A full coverage scan rather than a weekly diff. Five new profiles (EN + zh) and a fifteenth route, taking the map to 77 — and the misses share a pattern worth naming.

- **New [OpenCode](agents/opencode.md)** (`anomalyco/opencode`, MIT, **205k stars**) — named as an integration target in five existing profiles without ever having a page. The largest vendor-neutral coding agent in existence, and the one [QM](agents/qm.md) and [Omnigent](agents/omnigent.md) drive alongside Claude Code and Codex.
- **New [Gemini CLI](agents/gemini-cli.md)** (Apache-2.0, 107k) — corrects a factual error: [market-events](market-events.md) claimed in August that Meta had "closed the first-party coding-CLI field" while Google's entry had never been in it. Also the only CLI here with a free tier you can work on, and Google Search grounding as a built-in tool.
- **New [Browser Use](agents/browser-use.md)** (MIT, 113k) — opens a **new route, Browser agent**. The map had recorded browser automation as a headline feature of [Kimi Work](agents/kimi-work.md) and per-action approval disappearing in Claude in Chrome, while having no route for the capability itself.
- **New [Microsoft Agent Framework](agents/microsoft-agent-framework.md)** (MIT) — AutoGen is in **maintenance mode** by Microsoft's own notice, so the profile goes to the successor and AutoGen is recorded inside it. New policy stated in [Naming Notes](agents/README.md): maintenance mode disqualifies a project from its own entry, because a profile reads as a current recommendation.
- **New [Qwen Code](agents/qwen-code.md)** (Apache-2.0) — completes the pair with [Qwen3-Coder](agents/qwen3-coder.md); the only first-party CLI here that is open at both the client and the weights.

The finding, recorded in [market-events](market-events.md) as a process note: **a project can become load-bearing in this map's own text without ever clearing its inclusion process.** Cross-references are not coverage.

Also: [coding CLI agents](comparisons/coding-cli-agents.md) gains three rows and a rewritten "start from your model" step; [Naming Notes](agents/README.md) now records the `sst/opencode` → `anomalyco/opencode` move, the AutoGen succession, the GLM series-in-one-repo shape, and why `claude-fable-5.md` keeps its path. Both route-map SVGs regenerate at 15 routes / 77 profiles, and all three count locations reconcile.

## 2026-09-06 — A fourteenth route: the open-weights model tier

The map's model layer had two closed vendors and nothing else, which left it unable to answer the question underneath half its own entries — [CodeWhale](agents/codewhale.md) runs on DeepSeek and MiMo, [ZCode](agents/zcode.md) runs on GLM, [Kimi Work](agents/kimi-work.md) runs on Kimi. Four new profiles (EN + zh) and a new route, taking the map to 72.

- **New route: Open-weights agentic model.** Separate from *Frontier agentic model* on purpose — "which closed ceiling" and "what can I host and licence myself" are different decisions, and the second one is decided by the licence far more often than by the benchmark.
- **New [Kimi K3](agents/kimi-k3.md)** — 2.8T parameters, the first open 3T-class model, natively multimodal, 1M context, under a bespoke licence. On Moonshot's own comparison it scores 88.3 on Terminal-Bench 2.1 against GPT-5.6 Sol's 88.8 and Fable 5's 88.0.
- **New [GLM-5.3](agents/glm-5.md)** (Apache-2.0) — the strongest open-weights coding model on vendor numbers, and the profile that had to state the map's first ungated-dual-use finding: Zhipu reports state-of-the-art vulnerability discovery on CyberGym, with exploitation-chain gains more than double GLM-5.2, under a permissive licence and a download link.
- **New [DeepSeek V4](agents/deepseek-v4.md)** (MIT) — 1.6T/49B, 1M context, SWE-bench Verified 80.6, plus a 284B/13B Flash variant.
- **New [Qwen3-Coder](agents/qwen3-coder.md)** — the entry that answers "what fits": ~3B activated of 80B on Next, 256K to 1M context, first-class support in Qwen Code, Cline, and Claude Code.

Structural consequences: [benchmarks & billing](comparisons/benchmarks-and-billing.md) gains an open-weights section that covers **hardware and licences rather than tokens**; [market-events](market-events.md) records the tier reaching the frontier alongside the cyber-capability asymmetry against [GPT-6 Astra](agents/gpt-6-astra.md) and Mythos; the [mainstream landscape](comparisons/mainstream-agent-landscape.md) carries the four rows.

Tooling: `render-route-map.py` now **derives the route count** instead of hardcoding "13 routes" in four strings, so adding a route can no longer leave the SVG title stale.

One refusal worth recording. DeepSeek quotes SWE-bench Verified, Anthropic quotes SWE-bench Pro, OpenAI quotes DeepSWE, Zhipu quotes an in-house benchmark. This release does **not** build the single sorted column those four numbers would make, because they are not the same measurement — each vendor's figure is recorded against that vendor's benchmark and left there.

## 2026-09-06 — Four backfills: the harness with no core, and China's desktop agent category

A coverage scan found gaps that were not judgment calls but misses. Four new profiles (EN + zh), taking the map to 68:

- **New [DeepSeek Harness](agents/deepseek-harness.md)** (`deepseek-ai/deepseek-harness`, MIT, TypeScript) — published August 13 2026 and at **213.9k stars / 25.1k forks 24 days later**, which makes it the largest thing this map has ever failed to notice. It is a fourth shape on the [harness route](comparisons/agent-harness-frameworks.md): not a loop you fork, not a meta-harness, not a harness behind HTTP, but **a harness with no privileged core** — the model adapter, tool registry, session log and the agent loop itself are all plugins replaceable from configuration, on the Cordis kernel. Carries `tracked: false` for one window.
- **New [ZCode](agents/zcode.md)** (Zhipu) — the tool a GLM-first developer actually opens. A desktop agentic development environment whose primary object is a task rather than a file, with long-horizon "Goal" runs and remote control from WeChat, Feishu, or Telegram. Placed on direct execution rather than the editor route for that reason.
- **New [WorkBuddy](agents/workbuddy.md)** (Tencent) and **[Kimi Work](agents/kimi-work.md)** (Moonshot) — the same agent loop aimed at desktop knowledge work. Kimi Work is the sharpest case in this directory: the vendor states its core is [Kimi Code](agents/kimi-code.md), so a coding agent's loop, strengths, and failure modes now run over your mounted folders and the browser you are logged into.

Structural consequences: [market-events](market-events.md) gains two backfilled entries (the DeepSeek release, and the March–June opening of China's desktop agent category); [agent harness frameworks](comparisons/agent-harness-frameworks.md) and [mainstream landscape](comparisons/mainstream-agent-landscape.md) carry the new rows; the route tables gain ZCode on direct execution, DeepSeek Harness on the harness route, and WorkBuddy and Kimi Work on general-purpose autonomous.

Two things this entry states rather than hides. The DeepSeek repository sat off these boards for 24 days, which is a scanning failure and is recorded as one in the market-events entry. And three of the four new profiles are **closed source with authorized access to local files** — the desktop agent category is closed by default, which is the opposite of the norm on the open side of this map, and the profiles say so.

## 2026-09-06 — The frontier model route catches up, two generations at once

The model layer had moved twice on each side since this map last wrote it down, and the route was pointing at superseded entries. Two new profiles (EN + zh), taking the map to 64:

- **New [Claude Opus 5](agents/claude-opus-5.md)** (July 24 2026) — the entry this route was missing: not the ceiling, but the model Claude-based agents actually run on. Lands within 0.5% of Fable 5 on CursorBench 3.2, with 1M context as both default *and* maximum. It replaced Opus 4.8 as Claude Code's dependable default, which several pages here still described incorrectly.
- **New [GPT-6 Astra](agents/gpt-6-astra.md)** (September 3 2026) — OpenAI's current ceiling, and the first frontier model this map has recorded whose *public* version is deliberately restricted (it refuses part of its own cybersecurity capability, with advanced access behind Daybreak Blue). Codex CLI `rust-v0.153.4` made it the bundled default the next day, so the restriction now sits under a product default.
- **[Claude Fable 5](agents/claude-fable-5.md) updated to Fable 5.1 / Mythos 5.1** (September 1 2026). The profile keeps its original path so existing links hold.
- **[GPT-5.5](agents/gpt-5.5.md) reframed as the lineage reference** — its post-launch table now runs GPT-5.5 → GPT-5.6 → Astra alongside Opus 4.8 → Fable 5 → Sonnet 5 → Opus 5 → Fable 5.1.

Structural consequences: [market-events](market-events.md) records three new entries (Opus 5, Fable 5.1, Astra); the route tables in [README](README.md) and [agents/](agents/README.md) now separate the ceiling from the default tier under it, since those are two different decisions.

Two sourcing notes the map is deliberately holding: the Artificial Analysis Coding Agent Index has no figure this map will copy for Astra, Fable 5.1, or Opus 5, so those cells stay dashed rather than filled from third-party leaderboards; and the "95% SWE-bench Verified" figure circulating for Fable 5.1 is a third-party number — Anthropic published SWE-bench Pro 81.2, which is what is recorded here.

## 2026-08-12 — The weekly refresh stops drifting

Tooling only; no content surfaces changed. The weekly flow ran two independent GitHub fetches — one in `check` (whose numbers get hand-written into the heat tables) and another in `publish` (which stamps the snapshot that drives `rankings/` and the SVGs). Stars moved between them, so every refresh ended with the tables and the generated boards disagreeing by a few stars, and a manual reconciliation pass afterwards.

- **`check` now records its fetch** to `scripts/.fetch-cache.json` (gitignored), and **`publish` reuses that same-day fetch** instead of calling the API again. The stamped snapshot and the heat tables are the same numbers by construction. Slugs added to `tracked-repos.txt` between the two calls — exactly what the playbook's pending-pickup step does — are fetched individually and merged in; a cache from an earlier date is ignored as stale. `publish "<msg>" --refetch` forces a fresh fetch.
- **`validate.py` gained a `[drift]` check** comparing the README heat gains against the fetch that was actually stamped (`history.json`'s newest `raw` entry). The existing history cross-check could never catch this, because its window is copied *from* the README and so agrees with it by construction. This is the backstop for the paths that still fetch twice (`--refetch`, or publishing on a later day than the check).
- Negative weekly gains now print as `-1,234` rather than `+-1,234`.

## 2026-08-05 — The meta-harness layer, and a dedicated review agent

Three new profiles (EN + zh), taking the map to 60:

- **New [QM](agents/qm.md)** (`yc-software/qm`, MIT) — Y Combinator's multiplayer agent harness for Slack and the web. The map's first entry designed around *many people sharing one deployment*: a scope per person and per room, each with its own memory, files, keychain, permissions, crons, and durable sandbox, over a core that runs Pi, OpenCode, Codex, or Claude Code interchangeably.
- **New [Omnigent](agents/omnigent.md)** (`omnigent-ai/omnigent`, Apache-2.0) — the same meta-harness idea scoped to one developer: several harnesses inside a single session, following you across terminal, browser, phone, and desktop, with policy and nine cloud sandbox providers. Self-declared alpha.
- **New [Open Code Review](agents/open-code-review.md)** (`alibaba/open-code-review`, Apache-2.0) — Alibaba's two-year internal review assistant, open-sourced. A deterministic pipeline wrapped around the model, trading recall for precision, with a delegation mode that runs on your existing coding agent's LLM.

Structural consequences: [agent harness frameworks](comparisons/agent-harness-frameworks.md) gains a **meta-harness** section separating layers that *run* harnesses from harnesses themselves; [market-events](market-events.md) records the pattern's arrival; the [capability matrix](capabilities/matrix.md), [mainstream landscape](comparisons/mainstream-agent-landscape.md), and [coding automation](use-cases/coding-automation.md) all carry the new rows. Grok Build was also backfilled into the mainstream landscape matrix, and the market-events entries were re-sorted into the newest-first order the page claims.

## 2026-07-22 — Route map and top-10 composition charts

Two new home-page visuals (EN + zh), same design language as the bump chart:

- **Route ecosystem map** (`assets/route-map-{en,zh}.svg`, from `scripts/render-route-map.py`) — the "First Cut" table drawn as an actual map: 12 routes as cards grouped into four decisions, each naming its flagships. Embedded at the top of the route section on both home pages; regenerated manually when routes change (playbook step 5).
- **Top-10 composition chart** (`assets/heat-composition-{en,zh}.svg`, from `scripts/render-composition.py`) — stacked bars of weekly top-10 seats by layer (agent / infra / skill), computed from `history.json` + `catalog.json`. The quantitative form of the skills-wave story; wired into `publish` so it refreshes weekly, and into `validate.py`'s SVG freshness gate.

## 2026-07-22 — Capability matrix, benchmark, and memory-approaches pages

Three additive comparison surfaces that move the map beyond popularity, without touching the existing route/coverage structure:

- **New [capability matrix](capabilities/matrix.md)** (EN + zh) — applies the nine [capability dimensions](capabilities/README.md) to ~40 projects side by side, scored core (●) / support (◐) / limited (○) / not-a-goal (—), grouped by route. Finally uses the capabilities vocabulary that had been defined but never applied at scale.
- **New [benchmarks & billing](comparisons/benchmarks-and-billing.md)** (EN + zh) — frontier-model capability (Artificial Analysis Coding Agent Index, SWE-Bench Pro), plus how each coding agent bills (open-source BYO / subscription / metered credits / managed seat). Reuses the numbers already established in the vendor profiles.
- **New [memory approaches](comparisons/memory-approaches.md)** (EN + zh) — sorts the map's memory-carrying projects by *how* they remember (self-editing, passive semantic, file/keyword, code knowledge graph, personal-data tree, long-lived runtime), tying together jcode, MiMoCode, Letta, CodeGraph, OpenHuman, Hermes, and Mercury.

Both comparison pages are linked from [comparisons/](comparisons/README.md); the matrix from [capabilities/](capabilities/README.md).

## 2026-07-22 — jcode joins the harness route

- **New [jcode](agents/jcode.md) profile** (EN + zh) — the Rust multi-session coding harness (`1jehuang/jcode`, MIT, 10.6k) graduated from the watchlist to an in-scope profile after entering the weekly gain top 10 at #7. It joins the **agent harness framework** route alongside [Pi](agents/pi.md), the [harness comparison](comparisons/agent-harness-frameworks.md) (now six), the [selection matrix](comparisons/mainstream-agent-landscape.md), and the [coding-automation guide](use-cases/coding-automation.md). Coverage is now 55 profiles; `catalog.json` marks jcode in-scope.

## 2026-07-16 — Home-page slimdown, vendor refresh, and the market-events archive

- **README restructured for density**: the two Market Event sections collapsed into a three-bullet Market Pulse; the 50-row coverage table folded into four collapsible groups; heat-table side notes folded; the harness table moved to [comparisons/agent-harness-frameworks.md](comparisons/agent-harness-frameworks.md); navigation merged with a rankings entry added.
- **Vendor profiles caught up to July 2026**: Codex (merged into the ChatGPT app July 9, GPT-5.6-powered), Claude Code (Fable 5 / Opus 4.8 model arc), Cursor, GitHub Copilot, and GPT-5.5 (post-launch landscape).
- **New [Claude Fable 5](agents/claude-fable-5.md) profile** — Anthropic's Mythos-class tier joins the Frontier agentic model route.
- **New [market-events.md](market-events.md)** (EN + zh): the durable archive of structural events, with refreshed skills-wave numbers.

## 2026-07-16 — Rankings expansion: trend chart, category boards, vertical boards

- **Weekly rank-trend bump chart** (`assets/heat-trend-{en,zh}.svg`), embedded on both home pages and in [rankings/](rankings/README.md). Every weekly top-N window since 2026-04-11 was reconstructed from git history into `scripts/history.json`; the chart re-renders on every publish.
- **New [rankings/](rankings/README.md) section** (EN + zh mirror): Agent, Agent Infra, and Skill boards sorted by current total stars — the stock view that complements the gain-sorted home-page heat table.
- **Vertical rankings**: agents split into coding / general assistant / finance ([agent-verticals](rankings/agent-verticals.md)), skills into curated collections / academic & scientific research / finance / methodology ([skill-verticals](rankings/skill-verticals.md)).
- **Tracked repos 23 → 42**: Claude Code, Aider, Cline, Continue, OpenHands, SWE-agent, mini-swe-agent, OpenHarness, Goose, AutoGPT, LangChain, LangGraph, CrewAI, LlamaIndex, n8n, Letta, Open Interpreter, LiteLLM, Flowise join the weekly star tracking, with per-repo category metadata in `scripts/catalog.json`.
- **Pipeline**: all ranking tables regenerate automatically on publish; `validate.py` now cross-checks the history file against the README heat table and rejects stale charts.

## 2026-06-17 — Automated weekly-update mechanism

`scripts/` gains the weekly toolchain: `fetch-stars.py` (star fetcher + snapshot), `validate.py` (full integrity gate: links, bilingual parity, heat-table lockstep), `weekly-update.sh` (publish gate — nothing is pushed unless validation passes), the Wednesday playbook, and CI validation on every push.

## 2026-06-11 — Terminal coding-CLI comparison

New comparison page [Terminal Coding CLI Agents](comparisons/coding-cli-agents.md); Kimi Code, MiMoCode, and CoStrict profiles added.

## 2026-05-23 — Agent harness framework route

Harness frameworks split out as a first-class route (Pi, OpenHands, SWE-agent, mini-swe-agent, OpenHarness), with a spotlight table on the home page. OpenHuman, CodeGraph, and CLI-Anything profiled the same week.

## 2026-05-19 — The `.claude/skills` wave documented

The skills wave becomes a tracked market event: curated collections tracked as watchlist entries, the framework end profiled through Superpowers.

## 2026-04-24 — Framework batch + pixel-art banner

Continue, CrewAI, AutoGPT, LlamaIndex, n8n, and MemGPT profiled; heat tables gain the update timestamp and snapshot window; new pixel-art banner.

## 2026-04-11 — Heat ranking introduced

First weekly heat snapshot: hot-agent coverage table ranked by star gain.

## 2026-04-09 — Bootstrap

Bilingual (EN + zh) agent map bootstrapped: route taxonomy, first coding-agent profiles, comparisons and use-case scaffolding.
