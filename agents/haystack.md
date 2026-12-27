# Haystack

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/haystack.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](haystack.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Haystack is deepset's production-oriented Python framework for RAG pipelines, AI agents, and semantic search — with explicit control over retrieval, routing, memory and generation.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | deepset |
| Route | Production-grade RAG and agent framework |
| Open source | Yes, Apache 2.0 |
| Best for | Teams building production RAG pipelines, search, and agents who want explicit pipeline control |
| Main cost | Smaller ecosystem than LangChain; the visual builder is only in the paid platform |
| Official website | https://haystack.deepset.ai |
| GitHub repo | https://github.com/deepset-ai/haystack |

## When To Pick It

- You want modular, production-oriented pipelines with branching, loops, and conditional routing.
- You need RAG with pluggable retrievers, document stores, and evaluation built in.
- You want agent workflows with tool calling and memory in a well-structured pipeline.
- You need to expose pipelines as HTTP or MCP endpoints via Hayhooks.

## When Not To Pick It

- You need the largest third-party ecosystem — LangChain has more community integrations.
- You want a visual builder in the free package.
- You have a simple project where Haystack's pipeline abstraction is overkill.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| RAG pipelines | Very strong | Core strength with pluggable retrievers and stores |
| Pipeline architecture | Very strong | Modular with branching, loops, conditional routing |
| Agent workflows | Strong | Tool calling, sub-agents and hooks; long-term memory through integrations |
| Human approval | Strong | [Confirm, edit or reject tool calls](https://docs.haystack.deepset.ai/docs/human-in-the-loop); web apps need their own UI |
| Evaluation | Strong | Built-in observability and evaluation |
| Model agnostic | Very strong | OpenAI, Anthropic, Mistral, Cohere, HuggingFace, Azure, Bedrock, local |
| MCP / API exposure | Medium | Hayhooks for HTTP and MCP endpoints |
| Ecosystem size | Medium | Smaller than LangChain |

## Operating Cost

Complexity is Medium. Well-documented, production-oriented, and opinionated — which can be a feature. The framework is free (Apache 2.0). deepset also sells Enterprise Starter (support, templates, deployment guides) and [Enterprise Platform](https://www.deepset.ai/products-and-services/haystack-enterprise-platform) (managed cloud or self-hosted, with a visual builder).

## Bottom Line

Haystack is the choice when you want explicit, inspectable pipelines for production RAG and agents. The trade-off is a smaller ecosystem and community.
