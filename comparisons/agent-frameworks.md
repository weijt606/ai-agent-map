# AI Agent Frameworks Compared

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/comparisons/agent-frameworks.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](agent-frameworks.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

These are code libraries for building your own agent. If you want a finished agent that writes code for you, start with [how to choose a coding agent](../use-cases/coding-automation.md). If you want a small agent loop you can fork and change, see [agent harness frameworks](agent-harness-frameworks.md).

Checked against each project's documentation and repository on 2026-12-28. We read the sources and did not run the frameworks side by side.

## Short Answer

| Your situation | Start with | Why |
| --- | --- | --- |
| You want a first agent working soon | [LangChain](../agents/langchain.md) | Ready agent loop and many integrations; it runs on LangGraph, so you can go deeper later |
| Runs last for hours, must survive a crash, or follow an exact path | [LangGraph](../agents/langgraph.md) | You draw the steps yourself, and each one can be saved and resumed |
| Python team that wants typed, checked output | [Pydantic AI](../agents/pydantic-ai.md) | Errors show up in the editor and in tests, not only in production |
| Several agents with roles, such as researcher and writer | [CrewAI](../agents/crewai.md) | Roles and tasks are its basic building blocks |
| .NET, or a company built on Microsoft | [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | The same framework for .NET and Python, with a long-term support commitment |
| Answers must come from your own documents | [LlamaIndex](../agents/llamaindex.md) or [Haystack](../agents/haystack.md) | Search over your data is their core, not an add-on. LlamaIndex's company now focuses mainly on document parsing |
| TypeScript product with chat channels, schedules and approvals | [eve](../agents/eve.md) | Those parts come with the framework |
| TypeScript web product that needs workflows and memory | [Mastra](../agents/mastra.md) | Both are core parts, and it fits into an existing web app |
| You already use OpenAI models and want little to learn | [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | A few building blocks: agents, tools, hand-offs, approvals |
| Google Cloud, or a backend in Java, Go or Kotlin | [Google ADK](../agents/google-adk.md) | Five languages, and deployment guides for Google Cloud |

**You may not need a framework.** Anthropic's [guide to building agents](https://www.anthropic.com/research/building-effective-agents) suggests starting with the model API directly, because many patterns take only a few lines of code. A framework earns its place once you need to save progress, wait for a person, or trace what happened.

## Side By Side

| Framework | Languages | Licence | Saves and resumes a run | Waits for a person |
| --- | --- | --- | --- | --- |
| [LangChain](../agents/langchain.md) | Python, TypeScript | MIT | Through LangGraph | [Approve, edit, reject or reply](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) for the tools you choose |
| [LangGraph](../agents/langgraph.md) | Python, TypeScript | MIT | [Built in](https://docs.langchain.com/oss/python/langgraph/persistence), once you attach a checkpointer; use a database-backed one to survive restarts | [Pause anywhere](https://docs.langchain.com/oss/python/langgraph/interrupts) and resume later |
| [CrewAI](../agents/crewai.md) | Python | MIT | [Checkpoints](https://docs.crewai.com/en/concepts/checkpointing) for crews, flows and agents | [Feedback steps in flows](https://docs.crewai.com/en/learn/human-feedback-in-flows); [per tool](https://docs.crewai.com/en/guides/agents/standalone-agent-projects) in conversations |
| [Pydantic AI](../agents/pydantic-ai.md) | Python | MIT | [Step snapshots](https://pydantic.dev/docs/ai/harness/step-persistence/), or [ten outside engines](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) for full recovery | [Per tool](https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/) |
| [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | .NET, Python; Go in preview | MIT | [Workflow checkpoints](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints); a [durable extension](https://learn.microsoft.com/en-us/agent-framework/integrations/durable-extension) covers agents too | [Per tool](https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval) or inside a workflow |
| [LlamaIndex](../agents/llamaindex.md) | Python | MIT | [You write the save step](https://developers.llamaindex.ai/python/llamaagents/workflows/durable_workflows/), or add its DBOS plugin | [Through workflow events](https://developers.llamaindex.ai/python/framework/understanding/agent/human_in_the_loop/) |
| [Haystack](../agents/haystack.md) | Python | Apache-2.0 | [Snapshots](https://docs.haystack.deepset.ai/docs/pipeline-breakpoints) at breakpoints and when a run fails; saving them to disk is off by default | [Confirm, change or reject](https://docs.haystack.deepset.ai/docs/human-in-the-loop) a tool call |
| [eve](../agents/eve.md) | TypeScript | Apache-2.0 | [Built in](https://eve.dev/docs/guides/deployment/self-hosting) for every session | Per tool |
| [Mastra](../agents/mastra.md) | TypeScript | Apache-2.0; `ee/` folders commercial | [Paused workflows](https://mastra.ai/docs/workflows/suspend-and-resume), once you attach storage; [crash recovery for agents](https://mastra.ai/docs/harness/durable-agents) is in beta and off by default | [Per tool or per run](https://mastra.ai/docs/agents/human-in-the-loop) |
| [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | Python, TypeScript | MIT | You can save a run that waits for approval; crash recovery needs an [outside engine](https://openai.github.io/openai-agents-python/running_agents/#durable-execution-integrations-and-human-in-the-loop) | [Per tool](https://openai.github.io/openai-agents-python/human_in_the_loop/) |
| [Google ADK](../agents/google-adk.md) | Python, TypeScript, Java, Go, Kotlin | Apache-2.0 | [Resume](https://adk.dev/runtime/resume/), once you turn it on; documented for Python, Java (experimental) and Kotlin | [Per tool](https://adk.dev/tools-custom/confirmation/), but not with its database or Google Cloud session stores |

In all of them, tools you write yourself run without asking until you require approval. A few built-in tools do ask by default, such as file access in Microsoft Agent Framework. Check each tool you turn on.

## The Pairs People Compare

### LangChain or LangGraph?

They are layers, not rivals. LangChain gives you a ready agent; [LangGraph is what it runs on](https://docs.langchain.com/oss/python/concepts/products). Start with LangChain. Move down to LangGraph when you need to decide the order of steps, branches and loops yourself. The same team also makes Deep Agents, a higher layer with planning, subagents and file tools ready-made.

### LangGraph or CrewAI?

Choose by how you think about the work. In CrewAI you describe people: a role, a goal, a task. In LangGraph you describe a path: this step, then that one, or back again. CrewAI is quicker to read and to try. LangGraph makes it clearer why a run went where it did.

The old advice that CrewAI cannot branch or resume is out of date. Its [Flows](https://docs.crewai.com/en/concepts/flows) handle state, branches and routing, and it now has checkpoints. What remains is cost: every extra agent means more model calls.

### Pydantic AI or LangChain?

Pydantic AI if you want strict types and little hidden behaviour. LangChain if you want the larger set of ready connections. Version 2 of Pydantic AI (June 2026) changed the API, so check the version of any tutorial you follow.

### LlamaIndex or Haystack?

Both suit agents that search your documents. LlamaIndex has the wider set of data connections, but the company says its [main focus has moved to LlamaParse](https://github.com/run-llama/llama_index), its document parsing service. Haystack makes every step of the search pipeline visible and replaceable.

### eve or Mastra?

Both are TypeScript frameworks with channels, schedules and approvals. eve describes an agent as a folder of files and saves every session for you; Vercel makes it, and it runs most smoothly there. Mastra gives you workflows, more kinds of memory and a test screen, and you connect the database yourself. Part of Mastra needs a commercial licence, such as role-based access.

### OpenAI Agents SDK or LangGraph?

OpenAI Agents SDK if your agents mostly talk, use tools and pass work to each other. LangGraph if the process has many steps, must follow a set path, or has to continue after a crash.

## Not For New Projects

- **AutoGen:** Microsoft [archived it](https://github.com/microsoft/autogen) and no longer ships security fixes. Its successor is [Microsoft Agent Framework](../agents/microsoft-agent-framework.md).
- **[Semantic Kernel](../agents/semantic-kernel.md):** still released, but Microsoft calls Agent Framework its [successor](https://github.com/microsoft/semantic-kernel) and offers a [migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/). Agent Framework has no Java version. Semantic Kernel's [Java edition](https://github.com/microsoft/semantic-kernel-java) still exists, but its last release was in April 2026, so compare it with [Google ADK](../agents/google-adk.md), which has a [Java version](https://github.com/google/adk-java), before starting something new.

## Before You Commit

- **Test a restart.** "Resumes after a crash" often means a step can run twice. Make sure a repeated step does not send a second email or charge a card again.
- **Set approvals yourself.** Begin with anything that sends, deletes, pays or publishes.
- **Check what is sent out by default.** CrewAI sends [anonymous usage data](https://docs.crewai.com/en/telemetry) unless you set `CREWAI_DISABLE_TELEMETRY=true`. Haystack [does too](https://docs.haystack.deepset.ai/docs/telemetry), unless you set `HAYSTACK_TELEMETRY_ENABLED=False`. The command-line tools of [eve](https://eve.dev/docs/reference/telemetry) (`EVE_TELEMETRY_DISABLED=1`) and LangGraph (`LANGGRAPH_CLI_NO_ANALYTICS=1`) also report usage by default. [Mastra](https://mastra.ai/reference/cli/mastra#telemetry) does so on servers too, unless you set `MASTRA_TELEMETRY_DISABLED=1`. OpenAI Agents SDK sends [run records](https://openai.github.io/openai-agents-python/tracing/), including prompts and replies, to OpenAI unless you set `OPENAI_AGENTS_DISABLE_TRACING=1`. This list may not be complete.
- **Pin the version.** These projects change fast, and tutorials age quickly.
- **Find the paid edge.** The libraries are open source, apart from Mastra's `ee/` folders. Hosting, monitoring dashboards and visual builders are often separate commercial products from the same company.
- **Keep your tools separate.** Write tools as plain functions or [MCP](https://modelcontextprotocol.io) servers. They are the part you can carry to another framework.

## Also Worth A Look

[DSPy](../agents/dspy.md) solves a different problem: it improves prompts by testing them against your examples. It is a Python library, so you can use it alongside the Python frameworks on this page.

## Next Step

Take one real task and build it in two candidates. Compare how you find out why a run failed, not how quickly the first demo works. To score capabilities across projects, use the [capability matrix](../capabilities/matrix.md#build-your-own-frameworks). For monitoring after launch, see [observability and evaluation](observability-and-evals.md).
