# RocketRide

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/rocketride.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](rocketride.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: RocketRide is an open-source engine for AI pipelines and agents. You draw the steps in VS Code or write them as JSON, the engine runs them on your machine, your server or its maker's cloud, and your application calls the result.

> **Checked 2027-01-01:** this profile was written from the documentation, the security advisories and the source code of server 3.7.0. We did not install or run it. Someone who makes RocketRide or works for its maker suggested it for this map. We found no independent test of it, so its speed and production claims are the maker's own.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Aparavi Software AG, named in the licence |
| Route | Runtime and tools: a pipeline and agent engine with a visual builder |
| Repository | [`rocketride-org/rocketride-server`](https://github.com/rocketride-org/rocketride-server): 19,761 stars on 2027-01-01, created in February 2026 |
| Open source | Yes, MIT, for the engine, the nodes and the SDKs. Bundled third-party parts keep [their own licences](https://github.com/rocketride-org/rocketride-server/blob/develop/NOTICE) |
| Version | Server 3.7.0 is the latest stable release (December 2026). 4.0.0 is a prerelease |
| Where it runs | Linux (x64), macOS on Apple silicon, Windows (x64), Docker (amd64 image only), Kubernetes, or the paid RocketRide Cloud |
| Models | Nodes for OpenAI, Anthropic, Google, DeepSeek, Qwen, Mistral and others, local models through Ollama, and any OpenAI-compatible API |
| Best for | Developers who want document processing, search and agent steps in one service that several applications can call |
| Main cost | A separate engine to run and update. A run cannot pause for a person or resume after the engine stops |
| Official website | https://rocketride.ai |
| GitHub repo | https://github.com/rocketride-org/rocketride-server |

## When To Pick It

- Your work has several steps, such as reading documents, extracting text from images, removing personal data, searching and then asking a model.
- You want one engine to serve several callers: a webhook, a Python or TypeScript application, or a coding agent over MCP.
- You want a visual builder whose result is a JSON file you can keep in git and review.
- You need to run it yourself. The local engine needs no account, and the example that cleans personal data from a document uses local models.

## When Not To Pick It

- One script calls one model once. RocketRide's [own guide](https://docs.rocketride.ai/guides/when-to-use-rocketride) says to call the model directly.
- A run must wait for a person, or continue after a crash. Neither is built in: if the engine stops, the run is lost. [LangGraph](langgraph.md) saves state and can pause.
- You have working CrewAI, LangChain or LlamaIndex code to keep. RocketRide has nodes for these frameworks, but you [rebuild the agent](https://docs.rocketride.ai/guides/framework-agents) in node settings; your code is not imported.
- You mainly want to connect everyday business applications. [n8n](n8n.md) has more ready-made connections.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Pipelines | Very strong | Typed steps for models, search databases, text recognition and personal-data removal. The graph itself cannot loop; loops happen inside an agent |
| Agents | Medium | RocketRide's own agent node plans, calls tools in parallel and can call other agents, but the project marks it experimental. CrewAI, LangChain, LlamaIndex and Deep Agents run as separate nodes |
| Memory | Limited | No built-in conversation store. Your application sends the history, or you attach a memory tool such as Mem0 |
| Human approval | Limited | No approval step inside a run. Your application can approve between runs or, with some model nodes, approve each tool call. You can also call an [n8n](n8n.md) workflow that waits |
| Tools and access | Strong | Tool nodes include GitHub, Slack, HTTP and MCP. Callers use webhooks, the SDKs, a chat page or MCP |
| Code execution | Medium | A restricted Python tool with no file or network access by default |
| Scheduling | Medium | Deployed pipelines can run on a cron schedule |
| Deployment control | Very strong | Self-hosted and cloud engines use the same file format. A few nodes work on only one side |

## Security

**Use server 3.7.0 or later.** Before 3.7.0, an engine started without an API key [accepted any key as full administrator](https://github.com/rocketride-org/rocketride-server/security/advisories/GHSA-xvjc-5h4m-48v8). The official Docker image listened on all network addresses, and the supplied Docker Compose and Helm files did not set a key. The project rated this critical and fixed it in 3.7.0. Engines that set a key or listened only on the same machine were not affected, and neither was the cloud service. If you use the VS Code extension's Docker mode, update the extension too.

**Check the name of the key setting.** Version 4.0 renames it on the engine from `ROCKETRIDE_APIKEY` to `RR_APIKEY`. On 2027-01-01 the [Docker guide](https://docs.rocketride.ai/operate/self-hosting/docker) already used the new name, while the image tagged `latest` was still 3.7.0, whose source reads only the old one. Going by the code, 3.7.0 started with the guide's command should refuse to start. Set `ROCKETRIDE_APIKEY` for 3.7.0 and `RR_APIKEY` for 4.0. Use a long random value, and start it with `rr_` if you will connect over MCP.

Keep port 5565 on your own machine unless you have set a key and put encryption (TLS) in front of it.

## Operating Cost

Medium. The VS Code extension can download and start a local engine for you. On a server you also look after the key, updates and storage. Two open issues are worth reading first. [Several nodes report success when the work failed](https://github.com/rocketride-org/rocketride-server/issues/3860); part of this is already fixed for 4.0. Some nodes, including the one that removes personal data, [install GPU software even on Linux machines without a GPU](https://github.com/rocketride-org/rocketride-server/issues/1697); the maker measured 6.6 GB on one of its own cloud servers.

The project moves quickly, and its website may describe the next version rather than the one you installed. Pin a version and read the [changelog](https://github.com/rocketride-org/rocketride-server/blob/develop/CHANGELOG.md) before you upgrade, because the pipeline format can change.

## Bottom Line

Consider RocketRide when document processing and agents belong in one service you can host yourself. Test it on your own documents, and check that failures are reported, before you rely on it. Choose [LangGraph](langgraph.md) for work that must pause and resume, [Haystack](haystack.md) for search pipelines in Python, or [n8n](n8n.md) for connecting business applications.
