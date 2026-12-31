# How To Choose An Agent For Coding Automation

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/use-cases/coding-automation.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](coding-automation.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**No coding agent is best for everyone. The best one for you is the one that fits how you work.** The table below gives a starting point for six common situations, with the reason and the trade-off.

## Which One Fits You

| Your situation | Start with | Why | Trade-off | Also compare |
| --- | --- | --- | --- | --- |
| Working on code together in the terminal | [Claude Code](../agents/claude-code.md) | It works directly in your local repo, in the terminal or an IDE | Not open source; built around Claude models; recent versions start in a mode where a classifier reviews actions instead of you, so switch to Manual mode if you want to be asked | [Codex CLI](../agents/codex.md), [OpenCode](../agents/opencode.md) |
| Open source, with your choice of model | [OpenCode](../agents/opencode.md) | MIT license, and not tied to a model vendor | You choose and set up the model; its README still labels the desktop app beta | [Pi](../agents/pi.md), [Goose](../agents/goose.md) |
| Handing off well-defined tasks and reviewing later | [Codex](../agents/codex.md) | It leaves logs and test results to check | Not open source, except the CLI; its cloud tasks do not suit offline or strictly self-hosted work | [GitHub Copilot](../agents/github-copilot.md), [Devin](../agents/devin.md); both hand tasks to a cloud too |
| Handing over everything from setup to validation | [Devin](../agents/devin.md) | One managed path from environment setup to validation | Not open source; the cloud agent cannot be self-hosted; a poor fit when the goal is unclear; you still review the result | [Codex](../agents/codex.md), [OpenHands](../agents/openhands.md) (can be self-hosted) |
| Working mainly in an editor | [Grok Build desktop app (formerly Cursor)](../agents/cursor.md) | Local edits, cloud agents and code review in one product | Not open source; cloud agents and its code review need Premium or above, or an older paid plan; requests pass through its servers even with your own API key | [Devin Desktop](../agents/windsurf.md), [GitHub Copilot](../agents/github-copilot.md) |
| Approving each important action | [Cline](../agents/cline.md) | Open source, and you can set approval separately for reading, editing, commands, browser and MCP | Set it up first: by default the extension's code asks before commands but not before file edits, and the CLI approves everything. Replit acquired it in December 2026 and new Cline accounts are closed, so you need your own model key or a local model | [Claude Code](../agents/claude-code.md) in Manual mode, [Goose](../agents/goose.md) in Manual Approval mode; these also have to be switched on |

These starting points are an editorial choice: each product's profile lists the situation as a good fit. The others may suit you just as well. This is not a ranking, and we did not test the products side by side. If you are still deciding what kind of agent you need, read [Which AI agent is best?](which-ai-agent-is-best.md) first.

## Quick Start

| If your real need is... | Start with |
| --- | --- |
| Tight local collaboration in the terminal or IDE | [Claude Code](../agents/claude-code.md) |
| Open-source terminal agent with free model choice | [OpenCode](../agents/opencode.md) |
| Vendor-official Kimi-native terminal coding loop | [Kimi Code](../agents/kimi-code.md) |
| Terminal coding with project memory in files you can read | [MiMoCode](../agents/mimocode.md) |
| Claude-Code loop on DeepSeek / MiMo models | [CodeWhale](../agents/codewhale.md) |
| A fast, provider-neutral terminal harness for many parallel sessions | [jcode](../agents/jcode.md) |
| Comparing vendor terminal coding CLIs side by side | [terminal coding CLI agents](../comparisons/coding-cli-agents.md) |
| Comparing own-the-loop harness frameworks | [agent harness frameworks](../comparisons/agent-harness-frameworks.md) |
| Async delegation into cloud execution | [Codex](../agents/codex.md) |
| Strongest OpenAI model for agentic coding | [GPT-6 Astra](../agents/gpt-6-astra.md) |
| Strongest Claude model, for the tasks that justify metered credits | [Claude Fable 5.2](../agents/claude-fable-5.md) |
| One Claude model to run an agent all day without watching a credit meter (Claude Code's default is now Opus 5.6 on most plans, since Dec 21; Opus 5 was the default until Sept 22) | [Claude Opus 5](../agents/claude-opus-5.md) |
| I already use Claude Code and want teams, skills, and stronger orchestration | [oh-my-claudecode](../agents/oh-my-claudecode.md) |
| I already use Codex CLI and want teams, hooks, and persistent workflow state | [oh-my-codex](../agents/oh-my-codex.md) |
| Anthropic background / scheduled / managed path | [Claude Managed Agents](../agents/claude-managed-agents.md) |
| AI editor that spans local coding, background agents, and integrations | [Grok Build desktop app (formerly Cursor)](../agents/cursor.md) |
| Dedicated AI editor that also runs local and cloud agents (formerly Windsurf) | [Devin Desktop](../agents/windsurf.md) |
| Approval settings for each type of action, inside the editor | [Cline](../agents/cline.md) |
| Enterprise standardized AI coding with review and private deployment | [CoStrict](../agents/costrict.md) |
| Repeatable, line-accurate code review in CI, without general-agent token cost | [Open Code Review](../agents/open-code-review.md) |
| Running several harnesses under one approval and spend policy | [Omnigent](../agents/omnigent.md) |
| One flow across VS Code, GitHub, local, and cloud | [GitHub Copilot](../agents/github-copilot.md) |
| One self-hosted UI for several coding agents | [OpenHands](../agents/openhands.md) |
| Direct issue-to-execution handoff | [Devin](../agents/devin.md) |
| Plan and independent review inside Claude Code or Codex | [Automagik Genie](../agents/froge-code.md) |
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
| Local collaboration | [Claude Code](../agents/claude-code.md), [Aider](../agents/aider.md), [Kimi Code](../agents/kimi-code.md), [MiMoCode](../agents/mimocode.md), [CodeWhale](../agents/codewhale.md), [OpenCode](../agents/opencode.md), [Gemini CLI](../agents/gemini-cli.md) / [Google Antigravity](../agents/antigravity.md), [Qwen Code](../agents/qwen-code.md), [CodeBuddy](../agents/codebuddy.md), [Grok Build TUI](../agents/grok-build.md), [ZCode](../agents/zcode.md) | High interaction, fast iteration, strong operator feel |
| Workflow layer on top of a base agent | [oh-my-claudecode](../agents/oh-my-claudecode.md), [oh-my-codex](../agents/oh-my-codex.md), [Ruflo](../agents/ruflo.md), [Orca](../agents/orca.md), [Paperclip](../agents/paperclip.md) | Keep Claude Code or Codex as the execution engine and add reusable orchestration on top (Orca and Paperclip coordinate several different agents at once) |
| Editor-centric AI workflow | [Grok Build desktop app (formerly Cursor)](../agents/cursor.md), [Devin Desktop](../agents/windsurf.md), [Google Antigravity](../agents/antigravity.md) | Keep the editor central and make the IDE itself part of the agent choice |
| Cloud delegation | [Codex](../agents/codex.md), [Devin](../agents/devin.md) | Assign work, come back later, review the result |
| Managed background path | [Claude Managed Agents](../agents/claude-managed-agents.md) | Scheduled or detached Anthropic workflows |
| Review-first automation | [Cline](../agents/cline.md), [GitHub Copilot](../agents/github-copilot.md), [Automagik Genie](../agents/froge-code.md), [CoStrict](../agents/costrict.md), [Open Code Review](../agents/open-code-review.md) | Keep humans central while still using powerful agent workflows (Open Code Review is the review-only end — it comments, it never lands changes) |
| Own-the-loop harness | [Pi](../agents/pi.md), [jcode](../agents/jcode.md), [DeepSeek Harness](../agents/deepseek-harness.md), [OpenHands](../agents/openhands.md), [mini-swe-agent](../agents/mini-swe-agent.md), [OpenHarness](../agents/openharness.md) | Keep the vendor product out — you own the loop, tools, and permissions (see the [harness comparison](../comparisons/agent-harness-frameworks.md)) |
| Meta-harness over several loops | [Omnigent](../agents/omnigent.md) | You already run more than one harness and want one place for approval, spend, sandboxing, and session continuity |
| Build / self-host | [OpenHands](../agents/openhands.md), [Goose](../agents/goose.md), [Hermes Agent](../agents/hermes-agent.md), [LangChain](../agents/langchain.md), [LangGraph](../agents/langgraph.md) | More flexibility, more environment and operations cost |

## Steer In A Workbench, Or Wait For A Pull Request?

Several tools can now run coding agents in parallel, so that alone does not decide much. Ask where your team wants to give direction and do the review. For the setup and the tools, see [running several coding agents in parallel](../comparisons/parallel-coding-agents.md).

| If you want to... | Start with | What to know first |
| --- | --- | --- |
| Watch several agents work, compare their worktrees, and comment on a diff line while the session is live | [Orca](../agents/orca.md) | You bring your own agents and subscriptions, and someone has to be at the workbench. [Line comments go back to the agent](https://orca.dev/docs/review/annotate-ai-diff) |
| Hand over a GitHub issue and get a pull request back | [GitHub Copilot](../agents/github-copilot.md), [OpenHands](../agents/openhands.md) Cloud | Copilot starts when you [assign it the issue](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task); OpenHands Cloud when you [add the `openhands` label or mention `@openhands`](https://docs.openhands.dev/openhands/usage/cloud/github-installation). Each needs access to the repository |
| Pass an open pull request to an agent | [Devin](../agents/devin.md) | A PR comment that starts with [`/devin`](https://docs.devin.ai/integrations/gh) starts a session with that PR as context |

The line is not strict. [Orca Bots](https://orca.dev/bots) can also take a task from GitHub, Slack or Linear and return a pull request, but they run on your own computer or a server you have paired, and only while that machine is awake.

Choose the workbench if a developer expects to correct the agent along the way. Choose the issue route if the task can be written down clearly and the reviewer only needs to judge the result. Vague issues tend to come back as pull requests you have to redo.

Checked against vendor docs on 2026-12-23.

## Key Trade-Offs

| Project | Biggest upside | Burden you must accept |
| --- | --- | --- |
| Claude Code | Smooth local loop with MCP, instructions, and subagents | You still own permissions and local environment control |
| Aider | Terminal-first pair programming stays close to git | No commits since May 2026; you also own model setup |
| Claude Managed Agents | Better fit for scheduled and background Anthropic workflows | Product boundary is not represented by one simple public page |
| Codex | Strong isolation and review evidence | Less immediate than editor-native pair programming |
| GPT-6 Astra | OpenAI's current ceiling; agentic execution, computer and browser use | The public version refuses part of its cybersecurity capability |
| Claude Fable 5.1 | SWE-bench Pro 81.2 | Metered credits rather than bundled |
| Claude Opus 5 | 1M context as default and maximum; Claude Code's default Opus until Sept 22 (Opus 5.6 on most plans since Dec 21) | Behind Mythos on cybersecurity; fully proprietary |
| GPT-5.5 | Highest agentic coding benchmarks at its April 2026 launch, 1M context | Retired from Codex and ChatGPT for ChatGPT sign-in on Oct 14 2026; kept as the lineage reference |
| oh-my-claudecode | Claude Code gains teams, reusable skills, and richer runtime control | You add another workflow layer and still depend on Claude Code |
| oh-my-codex | Codex gets a clearer clarify-plan-execute operating model | More setup, more ceremony, and the best path usually involves tmux |
| Grok Build desktop app (formerly Cursor) | One polished surface for editor, delegation, and integrations | Broad product surface and a clearly closed-source boundary |
| GitHub Copilot | Local, CLI, and cloud workflows can live together | Best fit depends heavily on VS Code and GitHub |
| Cline | Editor-native workflow with approval settings for each type of action | The defaults do not ask before file edits, and Replit has owned it since December 2026 |
| Devin Desktop (formerly Windsurf) | An editor plus one list of local, third-party and Devin cloud agents | Closed product, usage limits, extensions from Open VSX |
| Continue | Open-source, with your choice of model | No longer maintained; acquired by Cursor |
| OpenHands | One self-hosted UI for several coding agents, plus automations | You run the backend, and the plain npm install has no isolation |
| Devin | Very direct managed execution path | Less control over system boundaries |
| Goose | Open-source local agent with extensions, MCP, and shared config | Product boundary is broader than coding-only work |
| Automagik Genie | Own worktree per task, independent review, a person merges | More steps, time and tokens per change |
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