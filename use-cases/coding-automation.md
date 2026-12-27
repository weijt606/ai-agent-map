# How To Choose An Agent For Coding Automation

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/use-cases/coding-automation.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](coding-automation.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

This page does not answer whether agents can write code.

That question is no longer the useful one. The better question is: which operating model fits your coding workflow?

## Quick Start

| If your real need is... | Start with |
| --- | --- |
| Tight local collaboration in the terminal or IDE | [Claude Code](../agents/claude-code.md) |
| Terminal-first local coding with a strong git loop | [Aider](../agents/aider.md) |
| Vendor-official Kimi-native terminal coding loop | [Kimi Code](../agents/kimi-code.md) |
| Terminal coding with built-in cross-session memory | [MiMoCode](../agents/mimocode.md) |
| Claude-Code loop on DeepSeek / MiMo models | [CodeWhale](../agents/codewhale.md) |
| A fast, provider-neutral harness you own, with passive memory across many sessions | [jcode](../agents/jcode.md) |
| Comparing vendor terminal coding CLIs side by side | [terminal coding CLI agents](../comparisons/coding-cli-agents.md) |
| Comparing own-the-loop harness frameworks | [agent harness frameworks](../comparisons/agent-harness-frameworks.md) |
| Async delegation into cloud execution | [Codex](../agents/codex.md) |
| Strongest OpenAI model for agentic coding | [GPT-6 Astra](../agents/gpt-6-astra.md) |
| Strongest Claude model, for the tasks that justify metered credits | [Claude Fable 5.2](../agents/claude-fable-5.md) |
| One Claude model to run an agent all day without watching a credit meter (Claude Code's default is now Opus 5.6 on most plans, since Dec 21; Opus 5 was the default until Sept 22) | [Claude Opus 5](../agents/claude-opus-5.md) |
| I already use Claude Code and want teams, skills, and stronger orchestration | [oh-my-claudecode](../agents/oh-my-claudecode.md) |
| I already use Codex CLI and want teams, hooks, and persistent workflow state | [oh-my-codex](../agents/oh-my-codex.md) |
| Google-managed GitHub-connected cloud delegation | [Jules](../agents/jules.md) |
| Anthropic background / scheduled / managed path | [Claude Managed Agents](../agents/claude-managed-agents.md) |
| AI editor that spans local coding, background agents, and integrations | [Cursor](../agents/cursor.md) |
| Dedicated AI editor that also runs local and cloud agents (formerly Windsurf) | [Devin Desktop](../agents/windsurf.md) |
| Open-source editor extension with full model freedom | [Continue](../agents/continue.md) |
| Strong approval and strong control inside the editor | [Cline](../agents/cline.md) |
| Enterprise standardized AI coding with review and private deployment | [CoStrict](../agents/costrict.md) |
| Repeatable, line-accurate code review in CI, without general-agent token cost | [Open Code Review](../agents/open-code-review.md) |
| Running several harnesses under one approval and spend policy | [Omnigent](../agents/omnigent.md) (one developer) · [QM](../agents/qm.md) (a whole team) |
| One flow across VS Code, GitHub, local, and cloud | [GitHub Copilot](../agents/github-copilot.md) |
| Open-source software engineering agent close to the Devin route | [OpenHands](../agents/openhands.md) |
| Direct issue-to-execution handoff | [Devin](../agents/devin.md) |
| Review-first task board with multiple attempts | [Froge Code](../agents/froge-code.md) |
| Open-source local agent with desktop, CLI, and extensions | [Goose](../agents/goose.md) |
| Long-lived self-hosted environment with memory and messaging | [Hermes Agent](../agents/hermes-agent.md) |
| Runtime, channels, devices, and deeper control plane | [OpenClaw](../agents/openclaw.md) |
| Build your own agent fast instead of buying one | [LangChain](../agents/langchain.md) |
| Build a durable stateful workflow platform | [LangGraph](../agents/langgraph.md) |

## Three-Step Decision Path

<p align="center">
  <img src="../assets/decision-en.svg" alt="Decision chart: use an agent or build one, where it runs, how you work, and which coding agents to start with. The same picks are linked in the coding automation guide" width="100%" />
</p>

1. Decide whether you want to use an agent directly or build a system.
2. Decide where it runs: on your machine, in the vendor's cloud (least to operate), or in an environment you host (most control).
3. Decide how you work: side by side in the terminal or editor, handing off and checking later, or approving each change before it lands.

## The Most Common Routes

| Route | Representative projects | What it feels like |
| --- | --- | --- |
| Local collaboration | [Claude Code](../agents/claude-code.md), [Aider](../agents/aider.md), [Kimi Code](../agents/kimi-code.md), [MiMoCode](../agents/mimocode.md), [CodeWhale](../agents/codewhale.md), [OpenCode](../agents/opencode.md), [Gemini CLI](../agents/gemini-cli.md) / [Google Antigravity](../agents/antigravity.md), [Qwen Code](../agents/qwen-code.md), [CodeBuddy](../agents/codebuddy.md), [Grok Build](../agents/grok-build.md), [ZCode](../agents/zcode.md) | High interaction, fast iteration, strong operator feel |
| Workflow layer on top of a base agent | [oh-my-claudecode](../agents/oh-my-claudecode.md), [oh-my-codex](../agents/oh-my-codex.md), [Ruflo](../agents/ruflo.md), [Orca](../agents/orca.md), [Paperclip](../agents/paperclip.md) | Keep Claude Code or Codex as the execution engine and add reusable orchestration on top (Orca and Paperclip coordinate several different agents at once) |
| Editor-centric AI workflow | [Cursor](../agents/cursor.md), [Devin Desktop](../agents/windsurf.md), [Continue](../agents/continue.md), [Google Antigravity](../agents/antigravity.md) | Keep the editor central and make the IDE itself part of the agent choice |
| Cloud delegation | [Codex](../agents/codex.md), [Devin](../agents/devin.md), [Jules](../agents/jules.md) | Assign work, come back later, review the result |
| Managed background path | [Claude Managed Agents](../agents/claude-managed-agents.md) | Scheduled or detached Anthropic workflows |
| Review-first automation | [Cline](../agents/cline.md), [GitHub Copilot](../agents/github-copilot.md), [Froge Code](../agents/froge-code.md), [CoStrict](../agents/costrict.md), [Open Code Review](../agents/open-code-review.md) | Keep humans central while still using powerful agent workflows (Open Code Review is the review-only end — it comments, it never lands changes) |
| Own-the-loop harness | [Pi](../agents/pi.md), [jcode](../agents/jcode.md), [DeepSeek Harness](../agents/deepseek-harness.md), [OpenHands](../agents/openhands.md), [mini-swe-agent](../agents/mini-swe-agent.md), [OpenHarness](../agents/openharness.md) | Keep the vendor product out — you own the loop, tools, and permissions (see the [harness comparison](../comparisons/agent-harness-frameworks.md)) |
| Meta-harness over several loops | [Omnigent](../agents/omnigent.md), [QM](../agents/qm.md) | You already run more than one harness and want one place for approval, spend, sandboxing, and session continuity |
| Build / self-host | [OpenHands](../agents/openhands.md), [Goose](../agents/goose.md), [Hermes Agent](../agents/hermes-agent.md), [LangChain](../agents/langchain.md), [LangGraph](../agents/langgraph.md) | More flexibility, more environment and operations cost |

## Steer In A Workbench, Or Wait For A Pull Request?

Several tools can now run coding agents in parallel, so that alone does not decide much. Ask where your team wants to give direction and do the review.

| If you want to... | Start with | What to know first |
| --- | --- | --- |
| Watch several agents work, compare their worktrees, and comment on a diff line while the session is live | [Orca](../agents/orca.md) | You bring your own agents and subscriptions, and someone has to be at the workbench. [Line comments go back to the agent](https://orca.dev/docs/review/annotate-ai-diff) |
| Hand over a GitHub issue and get a pull request back | [Jules](../agents/jules.md), [GitHub Copilot](../agents/github-copilot.md), [OpenHands](../agents/openhands.md) Cloud | Jules starts when you [add the `jules` label](https://jules.google/docs/running-tasks/); Copilot when you [assign it the issue](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task); OpenHands Cloud when you [add the `openhands` label or mention `@openhands`](https://docs.openhands.dev/openhands/usage/cloud/github-installation). Each needs access to the repository |
| Pass an open pull request to an agent | [Devin](../agents/devin.md) | A PR comment that starts with [`/devin`](https://docs.devin.ai/integrations/gh) starts a session with that PR as context |

The line is not strict. [Orca Bots](https://orca.dev/bots) can also take a task from GitHub, Slack or Linear and return a pull request, but they run on your own computer or a server you have paired, and only while that machine is awake.

Choose the workbench if a developer expects to correct the agent along the way. Choose the issue route if the task can be written down clearly and the reviewer only needs to judge the result. Vague issues tend to come back as pull requests you have to redo.

Checked against vendor docs on 2026-12-23.

## Key Trade-Offs

| Project | Biggest upside | Burden you must accept |
| --- | --- | --- |
| Claude Code | Smooth local loop with MCP, instructions, and subagents | You still own permissions and local environment control |
| Aider | Terminal-first pair programming stays close to git | You still own model setup and terminal ergonomics |
| Claude Managed Agents | Better fit for scheduled and background Anthropic workflows | Product boundary is not represented by one simple public page |
| Codex | Strong isolation and review evidence | Less immediate than editor-native pair programming |
| GPT-6 Astra | OpenAI's current ceiling; agentic execution, computer and browser use | The public version refuses part of its cybersecurity capability |
| Claude Fable 5.1 | SWE-bench Pro 81.2 | Metered credits rather than bundled |
| Claude Opus 5 | 1M context as default and maximum; Claude Code's default Opus until Sept 22 (Opus 5.6 on most plans since Dec 21) | Behind Mythos on cybersecurity; fully proprietary |
| GPT-5.5 | Highest agentic coding benchmarks at its April 2026 launch, 1M context | Retired from Codex and ChatGPT for ChatGPT sign-in on Oct 14 2026; kept as the lineage reference |
| oh-my-claudecode | Claude Code gains teams, reusable skills, and richer runtime control | You add another workflow layer and still depend on Claude Code |
| oh-my-codex | Codex gets a clearer clarify-plan-execute operating model | More setup, more ceremony, and the best path usually involves tmux |
| Cursor | One polished surface for editor, delegation, and integrations | Broad product surface and a clearly closed-source boundary |
| GitHub Copilot | Local, CLI, and cloud workflows can live together | Best fit depends heavily on VS Code and GitHub |
| Cline | Powerful editor-native workflow with explicit approvals | Approval friction is real |
| Devin Desktop (formerly Windsurf) | An editor plus one list of local, third-party and Devin cloud agents | Closed product, usage limits, extensions from Open VSX |
| Continue | Open-source, full model freedom, team config sharing | You own model setup — more configuration than turnkey alternatives |
| OpenHands | Real open-source runnable system with multiple operating modes | Docker and runtime setup are heavier |
| Devin | Very direct managed execution path | Less control over system boundaries |
| Jules | Managed GitHub-connected cloud execution with PR flow | Cloud-first delivery and an API surface that is still evolving |
| Goose | Open-source local agent with extensions, MCP, and shared config | Product boundary is broader than coding-only work |
| Froge Code | Strong task visibility, multiple attempts, isolated worktrees | The workflow is heavier and provider-dependent |
| Hermes Agent | Long-lived self-hosted environment with memory and delegation | Needs ongoing curation |
| OpenClaw | Strong runtime, channels, and device control | Usually too heavy for pure coding-only work |
| LangChain | Fastest path to custom agent assembly | Complex workflows often still push you down into LangGraph |
| LangGraph | Strong durable state, approval, and recovery model | Highest engineering and ops burden |

## Common Failure Modes

- Choosing a framework when what you really need is a ready-to-run agent.
- Choosing an autonomy-first executor when your real need is review-first control.
- Choosing a broad runtime platform when you only need coding automation.
- Ignoring permissions, secrets, code exposure, and validation responsibility.

## One Rule That Usually Works

Pick the smallest agent surface that solves your current problem.

Do not adopt a full runtime, platform, and orchestration stack on day one just because you might want those capabilities later.