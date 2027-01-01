# Capability Matrix

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/capabilities/matrix.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](matrix.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

The heat ranking answers "what is popular." This page answers the harder question the map exists for: **for a given capability, who actually treats it as a core strength.**

Every column is one of the [priority dimensions](README.md). Every cell is scored on whether that capability is a *headline strength*, present but secondary, or simply not the point — because "both support it" hides most of the real difference.

## How To Read A Cell

| Mark | Meaning |
| --- | --- |
| ● | **Core strength** — a headline reason to pick it |
| ◐ | **Solid support** — real, but not the main event |
| ○ | **Limited / incidental** — possible, but you feel the seams |
| — | **Not a goal** — out of scope for this tool |

Columns, abbreviated from the [dimension vocabulary](README.md): **Tool** = tool use · **Exec** = code execution · **Mem** = memory · **Orch** = orchestration · **Multi** = multi-agent · **Appr** = human approval · **Sched** = scheduling · **Surf** = delivery surfaces · **Deploy** = deployment control.

> Scores are coarse by design — a selection aid, not a benchmark. They reflect each project's *stated* center of gravity as captured in its profile, not a lab measurement. For hard numbers on coding capability, see [benchmarks & billing](../comparisons/benchmarks-and-billing.md).

<p align="center">
  <img src="../assets/capability-heatmap-en.svg" alt="Core strengths by agent group and capability dimension (heatmap)" width="100%" />
</p>

The chart counts the ● marks in the tables below, per group.

## Evidence Behind A Mark

Most marks here are editorial judgments, read off each project's profile. Every ● for **memory** also links to an [evidence record](memory-records.md): what the project stores, how it comes back, whether it can be deleted, which code or document was read, and when. The seven projects moved from ● to ◐ on 2026-12-28 link to theirs too. A new record is added when a mark is changed or disputed; the format is explained in [evidence records](evidence-records.md). It follows a suggestion by [u/teugent](https://www.reddit.com/r/AI_Agents/comments/1v56023/).

## Direct-Execution Agents (Terminal & Desktop)

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Claude Code](../agents/claude-code.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ● | ◐ |
| [Codex](../agents/codex.md) | ● | ● | ○ | ◐ | ● | ◐ | ◐ | ● | ○ |
| [Aider](../agents/aider.md) | ◐ | ● | ○ | ○ | — | ● | — | ○ | ◐ |
| [Kimi Code](../agents/kimi-code.md) | ● | ● | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [MiMoCode](../agents/mimocode.md) | ● | ● | [◐](memory-records.md#mimocode) | ○ | — | ◐ | — | ○ | ◐ |
| [CodeWhale](../agents/codewhale.md) | ● | ● | ○ | ○ | — | ◐ | — | ○ | ◐ |
| [Grok Build TUI](../agents/grok-build.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ○ |
| [CodeBuddy](../agents/codebuddy.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ● |
| [OpenCode](../agents/opencode.md) | ● | ● | ○ | ◐ | ○ | ◐ | — | ◐ | ● |
| [oh-my-pi](../agents/oh-my-pi.md) | ● | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ● |
| [cc-haha](../agents/cc-haha.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [Gemini CLI](../agents/gemini-cli.md) | ● | ● | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [Qwen Code](../agents/qwen-code.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | — | ● | ● |
| [ZCode](../agents/zcode.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ● | ○ |

Standouts: Claude Code, Codex, [CodeBuddy](../agents/codebuddy.md), Qwen Code and ZCode take ● on **delivery surfaces** *(2026-11-27: CodeBuddy had been left out of this list)*; no entry in this group has ● on **memory** *(2026-12-28: MiMoCode moved to ◐, because its main branch now leaves memory off until you turn it on)*; Codex (parallel cloud agents) and [oh-my-pi](../agents/oh-my-pi.md) (a `task` tool that runs up to 32 subagents at once by default) are the two ● on **multi-agent**; oh-my-pi's approval is ◐ because its default mode is `yolo`; Aider leads on explicit-diff **human approval**. Grok Build TUI is the strongest **tool use** + **code execution** pairing among the vendor CLIs (MCP, skills, plugins, hooks, sandboxing, workspace checkpoints), but its **deployment control** is now ○, because the public source stops before version 2 *(2026-12-28: re-scored for version 2; memory and multi-agent moved up to ◐)*. [cc-haha](../agents/cc-haha.md), added on 2026-12-03, scores like Claude Code on the loop because its engine is built from Claude Code's leaked source; it adds ● on **delivery surfaces** (desktop, phone and eight IM apps) and ◐ on **scheduling**, and takes ○ on **deployment control** because the upstream code is Anthropic's and the current license is noncommercial — see its profile before considering it.

Four entries were added on 2026-09-06 and they split the route along **deployment control**, which is the column that actually separates them. [OpenCode](../agents/opencode.md) takes ● because it is MIT and belongs to no model vendor — the reason other harnesses build on it. [Qwen Code](../agents/qwen-code.md) also takes ●, and is the widest row here on **delivery surfaces** (terminal, IDE plugins, desktop, daemon mode, SDKs, and four IM platforms) because the client *and* the weights are open and it switches providers at runtime. [Gemini CLI](../agents/gemini-cli.md) is ◐: an Apache-2.0 client bound to one vendor's models; since 2026-06-18 it no longer serves free or Google AI Pro/Ultra users, whom Google moved to [Antigravity](../agents/antigravity.md)'s CLI. [ZCode](../agents/zcode.md) is ○ — a desktop client that authenticates against the vendor's service (its source has been Apache-2.0 since 2026-09-20, which this matrix previously described as closed; the score is unchanged because the source drop does not by itself give you a self-hosted deployment) — and is the one entry in this group that is **not a terminal CLI**: its primary object is a long-running "Goal" you check on from WeChat, Feishu, or Telegram, which is why it scores ○ on **scheduling** where most terminal loops score —.

## Own-The-Loop Harness Frameworks

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Pi](../agents/pi.md) | ● | ● | ◐ | ◐ | ○ | ◐ | ○ | ○ | ● |
| [jcode](../agents/jcode.md) | ● | ● | [◐](evidence-records.md#worked-example-jcode-memory-cell) | ◐ | ◐ | ◐ | ○ | ○ | ● |
| [OpenHands](../agents/openhands.md) | ● | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ● |
| [SWE-agent](../agents/swe-agent.md) | ● | ● | ○ | ○ | — | ○ | — | ○ | ● |
| [mini-swe-agent](../agents/mini-swe-agent.md) | ◐ | ● | — | ○ | — | ○ | — | ○ | ● |
| [OpenHarness](../agents/openharness.md) | ● | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ● |
| [QM](../agents/qm.md) | ◐ | ● | [◐](memory-records.md#qm) | ● | ◐ | ● | ● | ● | ● |
| [Omnigent](../agents/omnigent.md) | ● | ● | ○ | ● | ● | ● | ○ | ● | ● |
| [TrueForge](../agents/trueforge.md) | ● | ● | ○ | ● | ◐ | ● | — | ◐ | ● |
| [DeepSeek Harness](../agents/deepseek-harness.md) | ● | ● | ○ | ● | ◐ | ● | — | ● | ● |

Standouts: the whole route is defined by **deployment control** (you own the loop). jcode's **memory** goes from ● to ◐ *(2026-12-27)* because automatic recall now depends on a remote service (see [memory approaches](../comparisons/memory-approaches.md)); among the single-loop harnesses, OpenHands and OpenHarness carry the most **orchestration**.

QM and Omnigent score wide because they add the layer the single-loop harnesses deliberately leave out — and they split cleanly. *(2026-12-28: only Omnigent is a meta-harness now; QM runs Pi alone.)* [QM](../agents/qm.md) is the only entry on this route with both **scheduling** and **delivery surfaces** as core, because each scope owns its own crons and Slack/web presence. Its **memory** is ◐ *(2026-12-28: was ●)*: each scope has its own and it works by default, but it is not what the project leads with; its **tool use** is deliberately ◐ (a small fixed tool surface, extended through skills rather than breadth). [Omnigent](../agents/omnigent.md) instead leads on **multi-agent** — mixing several harnesses in one session, including having one review another — and both make **human approval** core through policy engines rather than per-edit prompts. Read both marks with their maturity in mind: QM has been public since July 2026 and Omnigent is self-declared alpha, so these reflect stated design centers, not field-proven behavior.

[TrueForge](../agents/trueforge.md) is a third shape: one loop, but run as a server behind an HTTP API. It scores like a single-loop harness on **tool use** and **code execution**, like a meta-harness on **orchestration** and **human approval** (both are product surfaces here, not debug prompts), and takes the route's usual ● on **deployment control** — it is MIT and self-hosted by design. The two blanks are the shape: **no scheduling primitive at all**, and **delivery surfaces** stop at a chat UI, an API, and an embeddable widget rather than channel adapters. Its **memory** ○ is deliberate: persisted sessions and compaction are durability and context engineering, not learning across sessions. Same maturity caveat — six weeks public, still on 0.x release candidates.

[DeepSeek Harness](../agents/deepseek-harness.md) is a fourth shape again, and its row reads oddly until you know why: it scores ● on **orchestration**, **human approval**, and **delivery surfaces** not because it ships more features than the loops above it, but because all three are *plugins in the base layer* rather than product decisions — the agent loop itself is replaceable from configuration, approval and sandbox policy live in the shared `dsh-base` bundle, and one codebase emits a web UI, a headless runner, a JSON-RPC SDK, and an ACP server. Its **memory** ○ is the same call made for TrueForge: an append-only session log is durability, not learning. **Scheduling** is blank because there is no scheduling primitive. Read every mark against the project's own label — developer preview, with compatibility-breaking changes promised.

## Editor-Centric & Review-First

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Grok Build desktop app (formerly Cursor)](../agents/cursor.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [Devin Desktop](../agents/windsurf.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ○ | ◐ | ○ |
| [Google Antigravity](../agents/antigravity.md) | ● | ● | ○ | ● | ● | ◐ | ● | ● | ○ |
| [TRAE](../agents/trae.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ● | ○ |
| [Continue](../agents/continue.md) | ◐ | ○ | ○ | ○ | — | ◐ | — | ◐ | ◐ |
| [Cline](../agents/cline.md) | ● | ● | ○ | ○ | — | ● | — | ◐ | ◐ |
| [GitHub Copilot](../agents/github-copilot.md) | ● | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| [CoStrict](../agents/costrict.md) | ● | ● | ○ | ● | ◐ | ● | ○ | ◐ | ● |
| [Open Code Review](../agents/open-code-review.md) | ● | — | — | ● | ◐ | ◐ | ○ | ● | ● |
| [Automagik Genie](../agents/froge-code.md) | ● | ● | ○ | ● | ◐ | ● | — | ○ | ◐ |

Standouts: Cline and CoStrict take ● on **human approval** (Cline for its separate approval settings, which you have to set up: by default it does not ask before file edits); Continue is no longer maintained *(both checked 2026-12-31)*; CoStrict and Open Code Review are the two ● on **deployment control** (private, on-prem for CoStrict); CoStrict, Open Code Review and Automagik Genie take ● on **orchestration** (for CoStrict, a standardized requirement→review workflow).

[Open Code Review](../agents/open-code-review.md) is the odd shape in this group and worth reading carefully: it scores **—** on code execution and memory because it never runs your code and keeps no state beyond a resumable session, and only **◐** on human approval — not because humans are sidelined, but because it has no approval gate to offer: it comments and stops. Its **orchestration** ● is unusual for a review tool and is the actual product — deterministic file selection, bundling into concurrent sub-agents, and rule matching wrapped around the model. Its **delivery surfaces** ● covers a CLI, four CI systems, and plugins for Claude Code, Codex, Cursor, and OpenCode.

[Automagik Genie](../agents/froge-code.md) fits this group on **human approval**: an agent that did not write the code reviews it, and only a person merges. Worktree isolation is behind its **code execution** ●. *(2026-12-27: this row was called "Froge Code", a name for which no product was found.)*

## Managed & Cloud Delegation

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Devin](../agents/devin.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | — |
| [Jules](../agents/jules.md) | ● | ● | ○ | ◐ | ◐ | ◐ | ◐ | ◐ | — |
| [Claude Managed Agents](../agents/claude-managed-agents.md) | ● | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | — |

*Jules shuts down on December 31, 2026; its row is kept for reference.*

Standouts: the trade of this route is on the last column — you give up **deployment control** in exchange for **scheduling** and background execution that the foreground CLIs do not offer.

## Orchestration Layers On Top

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [oh-my-claudecode](../agents/oh-my-claudecode.md) | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ |
| [oh-my-codex](../agents/oh-my-codex.md) | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ |
| [Ruflo](../agents/ruflo.md) | ◐ | ◐ | ◐ | ● | ● | ○ | ◐ | ◐ | ◐ |
| [Orca](../agents/orca.md) | ◐ | ● | ◐ | ● | ● | ◐ | ● | ● | ● |
| [T3 Code](../agents/t3-code.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ● |
| [Paseo](../agents/paseo.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ● |
| [herdr](../agents/herdr.md) | ○ | ◐ | ○ | ● | ● | ○ | ○ | ◐ | ● |
| [Paradev](../agents/paradev.md) | ◐ | ● | ○ | ● | ● | ◐ | ◐ | ● | ◐ |
| [Alma](../agents/alma.md) | ● | ● | ◐ | ● | ● | ◐ | ◐ | ● | ● |
| [Paperclip](../agents/paperclip.md) | ◐ | ◐ | ○ | ● | ● | ◐ | ● | ◐ | ● |

Standouts: **orchestration** is the reason these exist. oh-my-claudecode, oh-my-codex and Ruflo add teams, skills and durable workflow to a base agent, and Ruflo goes furthest on multi-machine federation. Orca and Paperclip sit across many different agents instead: Orca as a parallel-worktree workbench whose bots, now the lead feature in its README, add **scheduling** (●) and a memory of their own (◐); its approval is ◐ because it launches agents with permission prompts off by default *(re-scored 2026-12-23)*, Paperclip as a governed org with tickets, budgets and routines (● on **scheduling**; its approval is ◐ because the harnesses it drives default to full auto). [T3 Code](../agents/t3-code.md), [Paseo](../agents/paseo.md) and [herdr](../agents/herdr.md) also drive agents you already have. T3 Code and Paseo do it from one server or daemon with desktop, web and phone clients; T3 Code's approval is ◐ because new threads default to Full access, and Paseo's because the policy is each provider's own mode. herdr is the terminal end: a tmux-like workspace with a CLI and socket API, ○ on approval because the decision stays in each agent's own UI, and ○ on scheduling. [Paradev](../agents/paradev.md) (formerly Superset) has the same parallel-worktree desktop shape as Orca. Its approval is ◐ because the built-in Claude Code and Codex presets launch with their permission-skipping flags and chat starts in Full access, and its deployment control is ◐ because remote access, mobile, automations and cloud workspaces run through the vendor's paid plans. [Alma](../agents/alma.md) shows agents running in herdr's software as chats on desktop and phone, and has an agent of its own, which is why **tool use** is ●. Its approval is ◐: on the desktop its own agent asks before risky commands, but file edits, browser and MCP tools, subagents and scheduled tasks skip the question, and on Alma Server it asks nothing by default. Its memory is ◐ because it belongs only to Alma's own agent.

## Build-Your-Own Frameworks

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [LangChain](../agents/langchain.md) | ● | ◐ | ◐ | ● | ◐ | ◐ | ○ | — | ● |
| [LangGraph](../agents/langgraph.md) | ● | ◐ | [◐](memory-records.md#langgraph) | ● | ● | ◐ | ◐ | — | ● |
| [CrewAI](../agents/crewai.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | — | ● |
| [LlamaIndex](../agents/llamaindex.md) | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ○ | — | ● |
| [eve](../agents/eve.md) | ● | ● | ◐ | ● | ● | ● | ● | ● | ● |
| [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | — | ● |
| [Semantic Kernel](../agents/semantic-kernel.md) | ● | ◐ | ◐ | ● | ● | ○ | ○ | — | ● |
| [Haystack](../agents/haystack.md) | ● | ○ | ◐ | ● | ◐ | ◐ | — | ◐ | ● |
| [Pydantic AI](../agents/pydantic-ai.md) | ● | ○ | ○ | ◐ | ◐ | ◐ | ○ | — | ● |
| [DSPy](../agents/dspy.md) | ◐ | ○ | ○ | ● | ○ | ○ | — | — | ● |
| [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | ● | ● | ◐ | ◐ | ● | ◐ | — | — | ● |
| [Google ADK](../agents/google-adk.md) | ● | ◐ | ◐ | ● | ● | ◐ | ○ | ◐ | ● |
| [Mastra](../agents/mastra.md) | ● | ◐ | [●](memory-records.md#mastra) | ● | ◐ | ◐ | ◐ | ● | ● |

Standouts: LangGraph is the strongest of the libraries on saved state and **multi-agent** work. Its **memory** is ◐ *(2026-12-28: was ●)*, because you write the code that extracts and recalls long-term facts, while Mastra ships that part ready to configure; LlamaIndex's memory is data/retrieval, not conversation. LangChain, CrewAI, LlamaIndex, Haystack and Pydantic AI are ◐ on **human approval** *(2026-12-28: were ○)*: each now documents a built-in way to pause for a person, off until you set it. For a fuller comparison, see [AI agent frameworks compared](../comparisons/agent-frameworks.md).

[eve](../agents/eve.md) is the row that breaks this group's shape and is worth reading as a contrast. Everything above it scores **—** on delivery surfaces, because a library does not decide where the agent shows up; eve ships eight-plus channel adapters, so it is the only entry here with **delivery surfaces**, **scheduling**, and **human approval** all core (`approval` on a tool pauses the run until a person answers; it is off by default). Its **code execution** ● is a per-agent sandbox rather than a helper tool, and its **memory** is ◐: durable sessions survive a redeploy, and cross-session memory is an optional add-on. **Deployment control** is ● *(2026-12-27: was ◐)* because self-hosting on your own Node server is now documented beside Vercel.

[Microsoft Agent Framework](../agents/microsoft-agent-framework.md) sits with the libraries rather than with eve: **delivery surfaces** is blank for the same reason LangChain's is — it hands you SDKs, not channels. What separates it inside the group is **orchestration** and **multi-agent** as named graph patterns (sequential, concurrent, handoff, group collaboration) across Python, .NET, and Go, plus **human approval** as a first-class production concern rather than an afterthought. Its **scheduling** ○ reflects durability and restartability, which is not the same as a scheduler. Note the succession: this row replaces the AutoGen row this matrix never had, because Microsoft has archived AutoGen.

The four libraries backfilled on 2026-09-06 sharpen what this group's blank **delivery surfaces** column actually means. [Semantic Kernel](../agents/semantic-kernel.md) scores like LangGraph on **orchestration** and **multi-agent** (function calling plus an agent framework), but Microsoft now builds its successor, Agent Framework; it is mainly for applications that already use it. [Haystack](../agents/haystack.md) is the exception on **delivery surfaces** — Hayhooks exposes pipelines over HTTP and MCP, which none of the libraries above it do — while its **code execution** stays ○ because it retrieves and routes rather than runs. [Pydantic AI](../agents/pydantic-ai.md) reads narrow on purpose: its differentiators (type safety, structured outputs, dependency injection) are not columns in this matrix, and its **multi-agent** is ◐ *(2026-12-28: was ○)* for documented delegation, hand-offs and graphs. [DSPy](../agents/dspy.md) is the least agent-shaped row in the group — **orchestration** ● for composable modules, ◐ on **tool use**, and blanks below, because it is a prompt compiler you point at a pipeline, not a runtime.

Three rows were added on 2026-12-28. [Mastra](../agents/mastra.md) is the closest to eve: chat channels are core and memory is stronger, but its timed runs can be skipped, so **scheduling** is ◐. [Google ADK](../agents/google-adk.md) is ◐ on **memory** because its fuller memory services run on Google Cloud and the local one is a simple text search, and ◐ on **delivery surfaces** for a built-in API server and a Slack runner. [OpenAI Agents SDK](../agents/openai-agents-sdk.md) is ● on **code execution** for its sandbox agents and ◐ on **orchestration** because it has no graph. Approval is ◐ for all three: built in, and off until you set it.

## Runtime, Gateways & Context Infrastructure

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [n8n](../agents/n8n.md) | ● | ◐ | ○ | ● | ◐ | ◐ | ● | ◐ | ● |
| [Letta (MemGPT)](../agents/memgpt.md) | ◐ | ○ | [●](memory-records.md#letta-memgpt) | ◐ | ◐ | ○ | ○ | — | ● |
| [Open Interpreter](../agents/open-interpreter.md) | ● | ● | ○ | ○ | ◐ | ◐ | ○ | ◐ | ● |
| [Flowise](../agents/flowise.md) | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [RocketRide](../agents/rocketride.md) | ● | ◐ | ○ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [LiteLLM](../agents/litellm.md) | — | — | — | ○ | — | — | — | — | ● |
| [Claude Code Router](../agents/claude-code-router.md) | ◐ | — | — | ○ | ○ | ○ | — | ◐ | ● |
| [CC Switch](../agents/cc-switch.md) | ○ | — | — | ○ | — | — | — | ○ | ● |
| [Langfuse](../agents/langfuse.md) | — | ○ | ○ | — | — | ◐ | ○ | ◐ | ● |
| [CodeGraph](../agents/codegraph.md) | ◐ | — | [●](memory-records.md#codegraph) | — | — | — | — | ◐ | ● |
| [Graft](../agents/graft.md) | ◐ | — | [●](memory-records.md#graft) | — | ○ | — | — | ◐ | ● |
| [claude-mem](../agents/claude-mem.md) | ◐ | — | [●](memory-records.md#claude-mem) | — | — | — | — | ◐ | ◐ |
| [Graphify](../agents/graphify.md) | ◐ | — | [●](memory-records.md#graphify) | — | ○ | — | — | ◐ | ● |
| [Understand Anything](../agents/understand-anything.md) | ◐ | — | [◐](memory-records.md#understand-anything) | — | ○ | — | — | ● | ● |
| [CLI-Anything](../agents/cli-anything.md) | ● | ◐ | — | — | — | — | — | ◐ | ● |

Standouts: this group is glue, so the shape is lopsided. n8n leads on **scheduling** (event/cron triggers); Letta is the reference for self-editing **memory**; the "memory" of CodeGraph, Graft and Graphify is mainly a map of the code (context, not conversation) — they differ on storage, not on what they remember: CodeGraph serves a SQLite index over MCP, Graft writes linked markdown the agent reads as files and also keeps short notes on past decisions, and Graphify writes one `graph.json` a team can commit with a union merge driver, reaching docs and media through an optional semantic pass; claude-mem remembers session history rather than code, and scores ◐ on deployment because the step that writes its notes needs a model, by default a remote one; LiteLLM is a pure gateway — its only real column is **deployment control**. [Langfuse](../agents/langfuse.md) scores almost nothing here by design: it *watches* agents rather than acting, so its real columns are **deployment control** (free unlimited self-host) and **human approval** (annotation queues, LLM-as-a-judge review) — see [observability & evals](../comparisons/observability-and-evals.md). Of the rows added on 2026-12-03, [Understand Anything](../agents/understand-anything.md) is the one context layer whose headline is a dashboard for people (● on **delivery surfaces**), with the graph written by the host agent's own model; [Claude Code Router](../agents/claude-code-router.md) is the agent-aware counterpart to LiteLLM, a local desktop gateway that launches named agents with profiles and routes their requests across providers; [CC Switch](../agents/cc-switch.md) rewrites each coding CLI's provider config from one desktop app and, like LiteLLM, scores mainly on **deployment control**. [RocketRide](../agents/rocketride.md), added on 2027-01-01, has a shape close to Flowise's: it is ● on **orchestration** for its pipelines, ○ on **human approval** because a run cannot pause for a person, and ○ on **memory** because it has no built-in conversation store.

## Self-Hosted, Multi-Channel & Autonomous

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Hermes Agent](../agents/hermes-agent.md) | ● | ● | [●](memory-records.md#hermes-agent) | ● | ● | ◐ | ◐ | ● | ● |
| [OpenClaw](../agents/openclaw.md) | ● | ● | ◐ | ● | ● | ◐ | ◐ | ● | ● |
| [Mercury Agent](../agents/mercury-agent.md) | ● | ◐ | [●](memory-records.md#mercury-agent) | ◐ | ◐ | ● | ● | ● | ● |
| [Goose](../agents/goose.md) | ● | ● | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ● |
| [OpenHuman](../agents/openhuman.md) | ● | ○ | [◐](memory-records.md#openhuman) | ◐ | — | ◐ | ● | ● | ◐ |
| [AutoGPT](../agents/autogpt.md) | ● | ◐ | ◐ | ● | ◐ | ○ | ◐ | ◐ | ● |
| [AI Edge Gallery](../agents/ai-edge-gallery.md) | ◐ | ○ | ○ | — | — | ◐ | — | ◐ | ● |
| [WorkBuddy](../agents/workbuddy.md) | ● | ◐ | ○ | ● | ● | ○ | ● | ● | ○ |
| [Kimi Work](../agents/kimi-work.md) | ● | ◐ | ◐ | ● | ● | ◐ | ● | ◐ | ○ |
| [Agent Zero](../agents/agent-zero.md) | ● | ● | [◐](memory-records.md#agent-zero) | ◐ | ● | ○ | — | ○ | ● |
| [Julep](../agents/julep.md) | ● | ◐ | ◐ | ● | ◐ | ● | ◐ | ○ | ● |
| [GenericAgent](../agents/generic-agent.md) | ● | ● | [●](memory-records.md#genericagent) | ○ | — | ○ | — | ○ | ● |
| [ml-intern](../agents/ml-intern.md) | ● | ● | ○ | ◐ | — | ○ | — | ○ | ● |
| [DeerFlow](../agents/deer-flow.md) | ● | ● | [●](memory-records.md#deerflow) | ● | ● | ◐ | ◐ | ● | ● |
| [nanobot](../agents/nanobot.md) | ● | ◐ | [◐](memory-records.md#nanobot) | ◐ | ◐ | ○ | ● | ● | ● |
| [CowAgent](../agents/cowagent.md) | ● | ◐ | [●](memory-records.md#cowagent) | ◐ | ● | ○ | ◐ | ● | ● |
| [QwenPaw](../agents/qwenpaw.md) | ● | ◐ | [●](memory-records.md#qwenpaw) | ◐ | ● | ◐ | ◐ | ● | ● |
| [ZeroClaw](../agents/zeroclaw.md) | ● | ● | ◐ | ◐ | ◐ | ● | ◐ | ● | ● |
| [NanoClaw](../agents/nanoclaw.md) | ● | ● | ◐ | ◐ | ● | ◐ | ◐ | ● | ● |
| [Rakazo](../agents/rakazo.md) | ● | ● | ◐ | ◐ | ● | ● | ● | ● | ● |
| [Nod](../agents/nod.md) | ● | ◐ | [●](memory-records.md#nod) | ◐ | ◐ | ● | ● | ◐ | ● |

Standouts: [eve](../agents/eve.md) is now the broadest single profile on this map (eight ●, after deployment control went to ● on 2026-12-27). Hermes, [Omnigent](../agents/omnigent.md), [DeerFlow](../agents/deer-flow.md) and [Rakazo](../agents/rakazo.md) follow with seven ● each — strong on nearly every dimension. *(2026-11-18: Omnigent had been left out of this sentence; DeerFlow is new and scores exactly as Hermes does, with approval and scheduling off until the operator enables them.)* [nanobot](../agents/nanobot.md) is the other new row: ● on **scheduling** because its heartbeat runs by default, ◐ on **memory** *(2026-12-28: was ●; Dream runs by default, but older notes have no ranked search and memory is not what the project leads with)*, ○ on approval because it has access pairing but no per-action approval. Of the four rows added on 2026-11-27, [ZeroClaw](../agents/zeroclaw.md) joins Mercury on ● for **human approval** *(2026-12-03: this said "the only ●", which no longer holds after Rakazo and Nod were added)* (its default `supervised` autonomy holds medium-risk actions for approval in the channel that asked); [CowAgent](../agents/cowagent.md) and [QwenPaw](../agents/qwenpaw.md) take ● on **memory**, and CowAgent's approval is ○ because its permission modes allow or refuse an action without asking you first. Both are ◐ on **scheduling**, not ● as nanobot is: their nightly memory jobs run by default, but user-facing scheduling is a tool in CowAgent and QwenPaw's heartbeat is off by default; [NanoClaw](../agents/nanoclaw.md) runs each agent session in its own Docker container. Mercury pairs headline **human approval** with **scheduling** (permission-hardened, always-on); OpenHuman pairs **scheduling** with a memory that is off until you sign in or connect your own store (◐, 2026-12-28). Of the two rows added on 2026-12-03, [Rakazo](../agents/rakazo.md) gives each bot its own Linux computer, lets bots in a group chat delegate to each other, and starts every space in Auto approval with approval cards, block rules and a spending limit on top; its memory is ◐ because recall by meaning needs an outside provider. [Nod](../agents/nod.md) takes ● on **human approval** and **memory** for the same reason: a server-side trust check holds any action your own words do not cover, and notes are written from the owner's own messages, apart from one writing-style note learned from sent Gmail.

[WorkBuddy](../agents/workbuddy.md) and [Kimi Work](../agents/kimi-work.md) are the first desktop knowledge-work agents in this matrix, and they score almost identically for a reason: they are the same loop pointed at documents instead of repositories. Both take ● on **orchestration**, **multi-agent**, and **scheduling** — parallel specialists on one goal, running on a cron or in the vendor's cloud around the clock — and both take ○ on **deployment control**, which is the honest cost. These are closed clients holding authorized access to your filesystem, and in Kimi Work's case a browser you are already logged into. On **human approval** Kimi Work is ◐ *(2026-12-27: was ○)*: by default it asks before changing files or running code, and its fully automatic level never asks. WorkBuddy stays ○.

The four backfilled on 2026-09-06 split into two shapes. [Agent Zero](../agents/agent-zero.md) and [GenericAgent](../agents/generic-agent.md) both save what worked and reuse it later. GenericAgent is ● on **memory** because saved procedures are how it improves; Agent Zero is ◐ *(2026-12-28: was ●)*, because its recall is automatic but the project now leads with its Linux workspace. [ml-intern](../agents/ml-intern.md) scores like a narrow autonomous coder (● on tool use and execution, — on multi-agent) and should be read with its own framing: the whole design is ML engineering, not general work. [Julep](../agents/julep.md) is the odd row and the most useful one — a Temporal-backed workflow engine, so **scheduling** and **memory** are core in a way no other entry in this group manages, at the cost of ○ on delivery surfaces and a **managed-hosting option that no longer exists**.

## Browser Agents

| Project | Tool | Exec | Mem | Orch | Multi | Appr | Sched | Surf | Deploy |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Browser Use](../agents/browser-use.md) | ● | ○ | ○ | ○ | — | ○ | — | ◐ | ● |

Standouts: this row is deliberately narrow, because Browser Use is a **capability you give an agent**, not an agent that replaces one. **Tool use** is ● — driving a real browser is the entire product — and **deployment control** is ● (MIT, self-hostable, model-agnostic, with a hosted cloud as an option rather than a requirement). Everything else is thin on purpose: it does not orchestrate, schedule, or remember across runs; you bring the harness that does. The mark worth arguing about is **human approval** at ○. The library can be scoped, but the default posture is an autonomous loop acting inside your live sessions, and this map scores stated defaults rather than what a careful operator could configure. Compare Stagehand (MIT, TypeScript, SDK-shaped) and Skyvern (AGPL-3.0, workflow-shaped), both on the watchlist.

## What This Matrix Deliberately Does Not Score

Coverage here is a judgment, not an oversight, and the gaps are worth stating so nobody reads a missing row as a missing project.

- **Consumer personal agents** — [ChatGPT dots](../agents/chatgpt-dots.md), [Gemini Task](../agents/gemini-task.md), [Claude (Cowork)](../agents/claude-cowork.md), [Claude Duet](../agents/claude-duet.md), [Muse](../agents/meta-muse.md), [Instinct](../agents/instinct.md), [Grok Bot](../agents/grok-bot.md), [Cue](../agents/manus-cue.md), [Doubao](../agents/doubao.md), [Qwen app](../agents/qwen-app.md), [AutoGLM](../agents/autoglm.md), [Yuanbao](../agents/yuanbao.md), [Today](../agents/today-ai.md) — scored on their own grid in [personal agents](../comparisons/personal-agents.md), on dimensions that fit a consumer product (errands, deliverables, your device, approval controls) and with a **?** for anything the vendor does not document. Forcing them onto this grid would mean guessing at deployment and orchestration columns a closed product never discloses.
- **Models** — [Fable 5.2](../agents/claude-fable-5.md), [Opus 5](../agents/claude-opus-5.md), [GPT-6 Astra](../agents/gpt-6-astra.md), [GPT-5.5](../agents/gpt-5.5.md), [Kimi K3](../agents/kimi-k3.md), [GLM-5.3](../agents/glm-5.md), [DeepSeek V4](../agents/deepseek-v4.md), [Qwen3-Coder](../agents/qwen3-coder.md). Every column here is a property of an agent *product* — approval gates, scheduling, delivery surfaces, deployment control. A model has none of them. Compare models in [benchmarks & billing](../comparisons/benchmarks-and-billing.md) instead.
- **[Superpowers](../agents/superpowers.md)** — a skills framework that runs *inside* other agents rather than having a loop of its own. Its capabilities are whichever agent you attach it to, so a row would measure the host, not the tool.
- **[ECC](../agents/ecc.md)** — like Superpowers, a plugin that runs *inside* a host agent (Claude Code first; Codex and Qoder native; others beta or experimental). Its hooks, memory vault and subagents are real, but their reach is set by the host harness and differs per harness by its own support table, so a row would score the host, not ECC.
- **[gstack](../agents/gstack.md)** — like Superpowers and ECC, skills and hooks that run *inside* a host agent. Its guard and contract hooks block only on Claude Code and Codex CLI and are advisory everywhere else, so a row would score the host, not gstack.
- **[BabyAGI](../agents/babyagi.md)** — kept in this map as a historical and educational entry; its own profile says it is not a production tool, and its capability table is scored on influence and educational value rather than on capability. A row in this matrix would imply it is a live candidate, which would be the wrong signal.

If a project is profiled and has none of the above reasons, a missing row is a backlog item rather than a decision.

## Using This For Selection

1. **Circle the columns that are mandatory** for your workflow — not the ones that sound nice.
2. Keep only the rows that score **●** on those columns. A ◐ or ○ where you need a ● is where projects quietly fail you later.
3. For the survivors, flip to the other side of the ledger: [benchmarks & billing](../comparisons/benchmarks-and-billing.md) for coding capability and billing mode, and the profile's own "Operating Cost" section for the operational burden each strength carries.

For the full route view see [agents/](../agents/README.md); for popularity over time see [rankings/](../rankings/README.md).
