# CrewAI

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/crewai.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](crewai.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: CrewAI is a Python framework for orchestrating role-based AI agents that collaborate on complex tasks as a crew.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | CrewAI Inc. |
| Route | Multi-agent orchestration framework |
| Open source | Yes, MIT |
| Best for | Teams that want role-based agent collaboration — researcher, writer, reviewer — with fast prototyping |
| Main cost | Token spend grows with each agent; you have two ways to structure work (Crews and Flows) and need to learn when to use which |
| Official website | https://crewai.com |
| GitHub repo | https://github.com/crewAIInc/crewAI |

## When To Pick It

- You want to define agents by role, goal, and backstory, then have them collaborate in a crew.
- You need sequential, hierarchical, or parallel task pipelines with delegation between agents.
- You want fast multi-agent prototyping without a steep learning curve.
- You want to mix free collaboration with fixed steps: [Flows](https://docs.crewai.com/en/concepts/flows) add state, branches and routing around your crews.
- You need runs that can [resume from a checkpoint](https://docs.crewai.com/en/concepts/checkpointing).
- You need MCP and A2A protocol support for interoperability.
- You are model-agnostic and want to wire in OpenAI, Anthropic, or local LLMs.

## When Not To Pick It

- You want every step drawn as an explicit graph you can pause anywhere. [LangGraph](langgraph.md) is built around that.
- You want one approval setting that works the same everywhere. CrewAI's [`tools_requiring_approval`](https://docs.crewai.com/en/guides/agents/standalone-agent-projects) pauses only in conversations; crews and flows need a [tool hook](https://docs.crewai.com/en/learn/tool-hooks) or a [feedback step](https://docs.crewai.com/en/learn/human-feedback-in-flows).
- You need production-grade observability out of the box without paying for the Enterprise tier.
- You want a finished agent product, not a framework to build your own.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Role-based agents | Very strong | Core design pattern — each agent has role, goal, backstory |
| Task pipelines | Strong | Sequential, hierarchical, and parallel |
| Agent delegation | Strong | Agents can delegate tasks to other agents |
| Memory | Medium | Built-in short and long-term memory |
| Tool use | Strong | Agents can use tools and call APIs |
| MCP / A2A | Medium | Supported as of 2026 |
| Visual builder | Medium | Available on paid Enterprise platform |
| Workflow control | Strong | Flows: state, branching, routing and event triggers |
| Save and resume | Strong | Checkpoints for crews, flows and agents; automatic writes are best-effort |
| Human review | Medium | Feedback steps in flows; per-tool approval in conversations; tool hooks elsewhere; webhook-based review on the paid platform |

## Operating Cost

Complexity is Medium. The open-source core is free and quick to start with — define roles, wire up a crew, run it. The real cost is LLM API tokens: every agent call is a model call, and multi-agent crews multiply spend proportionally. A commercial platform, CrewAI AMP, adds hosting and monitoring. The library sends [anonymous usage data](https://docs.crewai.com/en/telemetry) by default; set `CREWAI_DISABLE_TELEMETRY=true` to turn it off.

## Bottom Line

CrewAI is the fastest path to multi-agent prototyping with role-based collaboration. Start with a crew, and put a Flow around it once the order of steps matters. For how it compares, see [AI agent frameworks compared](../comparisons/agent-frameworks.md).
