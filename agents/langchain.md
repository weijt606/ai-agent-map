# LangChain

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/langchain.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](langchain.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: LangChain is not a ready-made agent. It is a higher-level assembly layer for building custom agents quickly.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | LangChain |
| Route | High-level agent framework |
| Open source | Yes, [MIT](https://github.com/langchain-ai/langchain/blob/HEAD/LICENSE) |
| Best for | Fast prototyping of custom agents |
| Main cost | Complex workflows often still push downward into lower-level orchestration |
| Official website | https://docs.langchain.com/oss/python/langchain/overview |
| GitHub repo | https://github.com/langchain-ai/langchain |

## When To Pick It

- You want to build a custom agent or autonomous app quickly.
- You want high-level abstractions rather than starting with state-machine design.
- You want to validate a direction before committing to heavier platform work.

## When Not To Pick It

- You actually want a ready-to-run coding agent.
- You need to design the state graph yourself. LangChain agents already include checkpointing and tool approval through [LangGraph](langgraph.md), but not step-by-step graph control.
- You want planning, subagents and file tools ready-made. Look at Deep Agents, a higher-level package from the same team.
- You only need a small script and not an agent framework.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Agent abstraction | Strong | Fast to get moving |
| Tool use | Strong | Good tool integration story |
| Model integrations | Strong | Convenient across providers |
| Speed to prototype | Strong | One of the most practical reasons to use it |
| Durable orchestration | Medium | Built on LangGraph; go there for explicit graph control |

## Operating Cost

Complexity is Medium. It is lighter than LangGraph, but it is still a framework, which means you still own prompts, tools, evals, and deployment boundaries.

## Bottom Line

If your goal is “get a custom agent standing up quickly,” LangChain is usually the cleaner first step.