# Agent Zero

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/agent-zero.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](agent-zero.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Agent Zero is a self-hosted, general-purpose agent with its own Linux workspace, where it uses a terminal, a browser and desktop apps to get work done.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Jan Tomasek / agent0ai |
| Route | General-purpose autonomous agent framework |
| Open source | Yes, [MIT](https://github.com/agent0ai/agent-zero/blob/HEAD/LICENSE) |
| Best for | Developers who want an autonomous agent with a full Linux workspace and their own choice of model |
| Main cost | Self-hosted only, no enterprise support, requires tuning for precise outputs |
| Official website | https://www.agent-zero.ai |
| GitHub repo | https://github.com/agent0ai/agent-zero |

## When To Pick It

- You want an agent that works in its own Linux environment: it can write and run code, browse the web, and edit documents while you watch or step in.
- You need model flexibility — OpenAI, Anthropic, Groq, Ollama, and more via LiteLLM.
- You want multi-agent cooperation where the agent spawns sub-agents to divide tasks.
- You want memory that carries over between chats and can be kept separate per project, and you are willing to review and clean it up.
- You are comfortable self-hosting and tuning.

## When Not To Pick It

- You need production-grade enterprise support and SLAs.
- You want a hosted SaaS with zero setup.
- You are on low-resource hardware — local models need 8GB+ RAM.
- You want polish and predictability over autonomy and flexibility.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tools and workspace | Very strong | Terminal, browser and desktop apps in one Linux workspace; more tools through plugins or MCP |
| Autonomous execution | Strong | Multi-step, self-correcting |
| Multi-agent | Strong | Spawns sub-agents for task division |
| Persistent memory | Medium | Saves and recalls automatically by default, but the project's [memory guide](https://github.com/agent0ai/agent-zero/blob/main/docs/guides/memory.md) says people should review and clean it up |
| Model agnostic | Very strong | Any provider via LiteLLM |
| Plugin ecosystem | Medium | Plugin Hub added in recent versions |
| Enterprise readiness | Weak | No commercial backing or SLA |

## Operating Cost

Complexity is Medium to High. Setup is ~10 minutes with Docker + Ollama, but ongoing tuning of model selection and prompts is your responsibility. Costs come from LLM API tokens or from running a VPS.

## Bottom Line

Agent Zero is for developers who want an autonomous agent with a whole Linux workspace to use, and who are happy to run it themselves. The trade-off is clear: no enterprise support, no hosted option, and you own the tuning.
