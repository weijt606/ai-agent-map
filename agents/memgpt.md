# Letta (MemGPT)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/memgpt.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](memgpt.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Letta, formerly MemGPT, is an open-source agent harness built around memory. Each agent keeps its own memory files, rewrites them as it learns, and uses them in every conversation.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Letta, Inc. |
| Route | Stateful agent platform with persistent memory |
| Open source | Yes, Apache 2.0 for the Letta Code harness; Letta Cloud is a hosted service |
| Best for | Agents that need to remember across sessions: long-running assistants, a coding agent you keep for months, context that grows over time |
| Main cost | Upkeep of memory uses extra model calls; you choose between storing agents with Letta Cloud and backing them up yourself |
| Official website | https://www.letta.com |
| GitHub repo | https://github.com/letta-ai/letta-code |

## Naming

MemGPT is the research-paper design pattern (self-editing memory for LLMs). Letta is the company and product built on that pattern. The current product is Letta Code. The original `cpacker/MemGPT` repo redirects to `letta-ai/letta`, which [now only points to Letta Code](https://github.com/letta-ai/letta#historical-source); the old API server is retired and kept on an archive branch.

## When To Pick It

- You need agents that remember across sessions, not just within a conversation, but across days and weeks. All conversations with one agent share the same memory.
- You want the agent to manage its own memory. It edits its memory files, and a background process called [dreaming](https://docs.letta.com/configuration/memory) can review past conversations and update them.
- You want to see and correct what the agent remembers. Memory is a folder of Markdown files, called [MemFS](https://docs.letta.com/concepts/memfs), and every change is saved in git.
- You want agents that turn repeated work into reusable skills.
- You want the same agent in the terminal, the browser and chat apps such as Slack or Telegram, or inside your own app through the [Agent SDK](https://docs.letta.com/agent-sdk).

## When Not To Pick It

- You already use LangGraph, CrewAI, or AutoGen (now [Microsoft Agent Framework](microsoft-agent-framework.md)) and want to add a memory layer. Letta is a complete agent harness, not a part you slot in beside another one.
- You need fixed multi-step workflows. Letta agents can start subagents and call other agents, but memory is the main focus.
- Your tasks are stateless and short-lived, and everything fits in a single context window.
- You want the simplest possible memory solution. Mem0 is lighter.
- You need search by meaning over memory files without setup. It is [not included by default](https://docs.letta.com/concepts/memfs); an add-on provides it.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Persistent memory | Very strong | Core files are loaded into the prompt, other files are opened when needed, and past messages can be searched |
| Context management | Very strong | The agent edits its own memory; older messages are summarised when the window fills |
| Statefulness | Very strong | One agent keeps its identity and memory across conversations and models |
| Skill learning | Strong | Agents write and update their own skills from past work |
| Memory versioning | Strong | All agents use git-backed memory, so changes have a history |
| Multi-agent orchestration | Medium | Built-in [subagents](https://docs.letta.com/configuration/subagents) run in the background; agents can call other agents |
| Visual inspection | Medium | The web app shows memory files, a memory graph and the change history |

## Operating Cost

Complexity is Low to Medium. Install the command-line tool with npm, uv or pipx; Docker and PostgreSQL are no longer needed. On first launch you choose where agents live:

- **Letta Cloud** is the default and needs an account. It lets you reach the same agent from the web and from other computers.
- **[Local mode](https://docs.letta.com/self-hosting)** needs no account and keeps messages and memory on your machine. These agents are not backed up for you and cannot be opened in Letta's web app.

If you connect a remote model, your prompts still go to that provider in either mode. Dreaming adds model calls: by default it starts when a conversation is compacted, and you can change or turn that off with `/sleeptime`. On native Windows, automatic dreaming is off by default.

## Bottom Line

If your agent needs to remember, Letta is the most serious open-source option on this map. You get memory you can read, correct and roll back, and agents that improve with use. In return you adopt its whole harness, pay for some extra model calls, and decide whether Letta Cloud or your own backups will keep the agent safe.
