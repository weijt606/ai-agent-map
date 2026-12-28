# LlamaIndex

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/llamaindex.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](llamaindex.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: LlamaIndex is the data framework for building RAG and agentic applications — strongest when your agents need to reason over your own documents and data.

> **Check the direction first.** The framework is still released, but the company says its [primary focus has shifted to LlamaParse](https://github.com/run-llama/llama_index), its document parsing and extraction platform.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | LlamaIndex, Inc. |
| Route | Data-first agent and RAG framework |
| Open source | Yes, MIT |
| Best for | Applications that need to ingest, index, and reason over documents, databases, and APIs |
| Main cost | Tuning chunking, indexing, and retrieval quality for production takes effort |
| Official website | https://www.llamaindex.ai |
| GitHub repo | https://github.com/run-llama/llama_index |

## When To Pick It

- Your agents need to reason over your own data — documents, PDFs, SQL, APIs.
- You want production-grade RAG with advanced indexing, chunking, and re-ranking.
- You want ready-made integrations: 300+ packages for models, embeddings, vector stores and data sources.
- You want agent capabilities (ReAct agents, tool calling) built on top of strong retrieval.
- You want event-driven Workflows for multi-step agent orchestration with branching and parallel execution.

## When Not To Pick It

- You need automatic checkpointing for complex stateful agents. Human confirmation is supported here, but saving and restoring workflow state is left to you. LangGraph is stronger there.
- You have no retrieval needs and just want a simple prompt chain.
- You want a visual no-code agent builder. Look at n8n or AutoGPT instead.
- You want a finished coding agent, not a framework. Look at Claude Code or Grok Build (formerly Cursor) instead.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| RAG / retrieval | Very strong | Core strength — advanced indexing, chunking, re-ranking |
| Data connectors | Very strong | Part of 300+ integration packages that also cover models, embeddings and vector stores |
| Agent framework | Strong | ReAct agents, tool calling, Agent Workflows |
| Workflow orchestration | Medium | Event-driven Workflows engine, but less control than LangGraph |
| MCP support | Strong | Use MCP tools, or expose workflows as MCP servers |
| Multi-agent orchestration | Medium | Built-in agent hand-offs and an orchestrator pattern |
| Visual builder | None | Code-first framework |

## Operating Cost

Complexity is Medium. The framework itself is free (MIT). Costs come from LLM API calls for both embedding and inference. The real effort is tuning retrieval quality — choosing the right chunking strategy, index type, and re-ranker for your data.

## Bottom Line

If your agent needs to know your data, LlamaIndex is the strongest retrieval foundation to build on. It is not a general-purpose agent orchestrator — it is the retrieval layer that makes other agents smarter.
