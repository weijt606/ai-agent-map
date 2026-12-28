# OpenAI Agents SDK

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/openai-agents-sdk.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](openai-agents-sdk.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: OpenAI Agents SDK is a small library for building your own agents in Python or TypeScript, with hand-offs between agents, approvals and sandboxes included.

> **Runs are recorded at OpenAI by default.** [Tracing](https://openai.github.io/openai-agents-python/tracing/) is on from the start, including on your own computer (browsers are the exception), and includes prompts, replies and tool data. Set `OPENAI_AGENTS_DISABLE_TRACING=1` to turn it off. To keep tracing but leave that content out, set `OPENAI_AGENTS_TRACE_INCLUDE_SENSITIVE_DATA=false` in Python; in TypeScript, set [`traceIncludeSensitiveData: false`](https://openai.github.io/openai-agents-js/guides/tracing/) in code. In Python, voice recordings have a separate setting, `trace_include_sensitive_audio_data`. Checked 2026-12-28.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | OpenAI |
| Route | Build-your-own system: agent library |
| Open source | Yes, MIT |
| Languages | Python and [TypeScript](https://github.com/openai/openai-agents-js), as two separate packages |
| Best for | Teams already using OpenAI models that want a working agent with little framework to learn |
| Main cost | Still 0.x, so minor releases can break code; recovery after a crash needs an outside engine |
| Official website | https://openai.github.io/openai-agents-python/ |
| GitHub repo | https://github.com/openai/openai-agents-python |

## When To Pick It

- You use OpenAI models and want tools, conversation history and tracing without assembling them yourself.
- One agent should pass a conversation to another, or call another agent as a tool. [Both patterns](https://openai.github.io/openai-agents-python/multi_agent/) are built in.
- Some actions need a person's yes. A tool marked [`needs_approval`](https://openai.github.io/openai-agents-python/human_in_the_loop/) pauses the run, and you can save the paused state and continue later.
- Your agent has to work on files and run commands. [Sandbox agents](https://openai.github.io/openai-agents-python/sandbox_agents/) can run locally, in Docker or on [hosted services such as E2B and Modal](https://openai.github.io/openai-agents-python/sandbox/clients/).
- You are building a voice agent. Realtime and voice agents are part of the library.

## When Not To Pick It

- You want to draw the exact path of a long process. There is no graph here; you write the order in code. [LangGraph](langgraph.md) is built for that.
- Runs must survive a crash without extra parts. The Python documentation points to outside engines such as [Temporal, Dapr, Restate or DBOS](https://openai.github.io/openai-agents-python/running_agents/#durable-execution-integrations-and-human-in-the-loop).
- You need an API that stays put. The project says minor versions may contain [breaking changes](https://openai.github.io/openai-agents-python/release/).
- You mainly use other makers' models. [Services that follow OpenAI's API format](https://openai.github.io/openai-agents-python/models/#non-openai-models) can connect directly; others need a third-party adapter that is still in beta. OpenAI's hosted tools are not included.
- You want a finished coding agent. Use [Codex](codex.md).

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Very strong | Your own functions, MCP servers and OpenAI's hosted tools |
| Code execution | Strong | Local, Docker or hosted sandboxes; the local one gives [little or no isolation](https://openai.github.io/openai-agents-python/sandbox/clients/) |
| Memory | Medium | Sessions keep the conversation; learning from past runs is an [option for sandbox agents](https://openai.github.io/openai-agents-python/sandbox/memory/) |
| Multi-agent | Strong | Hand-offs, and agents used as tools |
| Orchestration | Medium | Decided by the model or by your code; no graph |
| Human approval | Strong | Per tool, off until you set it; also covers agents called by other agents |
| Scheduling | None | Start runs from your own scheduler |
| Deployment control | Strong | A library inside your own application |

## Operating Cost

Low to start. Three settings deserve a decision early:

- **Tracing:** on by default. It is not available to organizations with a zero data retention agreement.
- **Approval for commands:** local shell and file-edit tools [run without asking](https://openai.github.io/openai-agents-python/tools/#approval-for-local-shell-and-file-edits) until you set `needs_approval`.
- **Isolation:** the local sandbox adds no protection from the operating system on Linux, or on macOS with the TypeScript version. Python on macOS limits file access but not the network. Use Docker or a hosted sandbox for anything you do not trust.

**A different version 1 is being tested.** The [1.0 alpha](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7) for Python runs the agent through Codex's own loop and has breaking changes. The current loop stays available under the name Classic, but your imports must change. Use 0.x for real work now.

## Bottom Line

A short route to your own agent if you already build on OpenAI. Decide about tracing and approvals on the first day, and pin the version. For other options, see [AI agent frameworks compared](../comparisons/agent-frameworks.md).
