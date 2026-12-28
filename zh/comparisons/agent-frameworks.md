# AI Agent 框架对比

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](agent-frameworks.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/agent-frameworks.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这里比的是用来自己搭 agent 的代码库。想要一个现成的、能替你写代码的 agent，请看[怎么选编码 agent](../use-cases/coding-automation.md)。想要一个可以 fork 来改的小型 agent 循环，请看 [Agent harness 框架对比](agent-harness-frameworks.md)。

内容于 2026-12-28 对照各项目的官方文档和代码仓库核实。我们读了资料，没有把这些框架逐个跑起来对比。

## 先看结论

| 你的情况 | 从它开始 | 理由 |
| --- | --- | --- |
| 想尽快做出第一个 agent | [LangChain](../agents/langchain.md) | agent 循环现成，集成多；底层就是 LangGraph，以后可以往下深入 |
| 任务要跑几小时、崩溃后要能接着跑，或必须按固定路径走 | [LangGraph](../agents/langgraph.md) | 步骤由你自己画，每一步都能保存和恢复 |
| Python 团队，要求输出有类型、能校验 | [Pydantic AI](../agents/pydantic-ai.md) | 错误在编辑器和测试里就能发现，不用等到上线 |
| 几个 agent 分角色干活，比如研究员加写手 | [CrewAI](../agents/crewai.md) | 角色和任务就是它的基本单位 |
| 用 .NET，或公司以微软技术为主 | [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | .NET 和 Python 用同一套框架，微软承诺长期支持 |
| 答案必须来自你自己的文档 | [LlamaIndex](../agents/llamaindex.md) 或 [Haystack](../agents/haystack.md) | 检索你的数据是它们的核心，不是附加功能。LlamaIndex 公司目前的重心在文档解析上 |
| 用 TypeScript 做产品，要接聊天渠道、定时和审批 | [eve](../agents/eve.md) | 这些部分框架自带 |
| 用 TypeScript 做网页产品，需要工作流和记忆 | [Mastra](../agents/mastra.md) | 两者都是它的核心，能放进现有的网页应用 |
| 已经在用 OpenAI 模型，想少学点东西 | [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | 基本概念很少：agent、工具、交接、审批 |
| 用 Google Cloud，或后端是 Java、Go、Kotlin | [Google ADK](../agents/google-adk.md) | 支持五种语言，并有 Google Cloud 部署指南 |

**你也可能不需要框架。** Anthropic 的[构建 agent 指南](https://www.anthropic.com/research/building-effective-agents)建议先直接调用模型 API，因为很多做法几行代码就能实现。等你需要保存进度、等人确认，或追查运行过程时，框架才值得用。

## 逐项对比

| 框架 | 语言 | 许可证 | 保存进度并恢复 | 停下来等人确认 |
| --- | --- | --- | --- | --- |
| [LangChain](../agents/langchain.md) | Python、TypeScript | MIT | 通过 LangGraph 实现 | 对你指定的工具，可以[批准、修改、拒绝或直接回复](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) |
| [LangGraph](../agents/langgraph.md) | Python、TypeScript | MIT | [自带](https://docs.langchain.com/oss/python/langgraph/persistence)，接上 checkpointer（检查点存储）即可；要扛住重启，得用数据库存储 | [任意位置暂停](https://docs.langchain.com/oss/python/langgraph/interrupts)，之后再恢复 |
| [CrewAI](../agents/crewai.md) | Python | MIT | crew、flow 和 agent 都有[检查点](https://docs.crewai.com/en/concepts/checkpointing) | [在 flow 里加反馈步骤](https://docs.crewai.com/en/learn/human-feedback-in-flows)；对话中可[按工具设置](https://docs.crewai.com/en/guides/agents/standalone-agent-projects) |
| [Pydantic AI](../agents/pydantic-ai.md) | Python | MIT | [按步保存快照](https://pydantic.dev/docs/ai/harness/step-persistence/)；要完整恢复，可接[十种外部引擎](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/) | [按工具设置](https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/) |
| [Microsoft Agent Framework](../agents/microsoft-agent-framework.md) | .NET、Python；Go 为预览版 | MIT | [工作流检查点](https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints)；[持久化扩展](https://learn.microsoft.com/en-us/agent-framework/integrations/durable-extension)也支持 agent | [按工具设置](https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval)，或写在工作流里 |
| [LlamaIndex](../agents/llamaindex.md) | Python | MIT | [自己写保存步骤](https://developers.llamaindex.ai/python/llamaagents/workflows/durable_workflows/)，或接入它的 DBOS 插件 | [通过工作流事件](https://developers.llamaindex.ai/python/framework/understanding/agent/human_in_the_loop/) |
| [Haystack](../agents/haystack.md) | Python | Apache-2.0 | 在断点处和运行失败时生成[快照](https://docs.haystack.deepset.ai/docs/pipeline-breakpoints)；默认不写入磁盘 | [确认、修改或拒绝](https://docs.haystack.deepset.ai/docs/human-in-the-loop)工具调用 |
| [eve](../agents/eve.md) | TypeScript | Apache-2.0 | 每个会话都[自带](https://eve.dev/docs/guides/deployment/self-hosting) | 按工具设置 |
| [Mastra](../agents/mastra.md) | TypeScript | Apache-2.0；`ee/` 目录为商业许可 | 接上存储后，[暂停的工作流](https://mastra.ai/docs/workflows/suspend-and-resume)可以恢复；[agent 的崩溃恢复](https://mastra.ai/docs/harness/durable-agents)在测试阶段，默认关闭 | [按工具或按单次运行设置](https://mastra.ai/docs/agents/human-in-the-loop) |
| [OpenAI Agents SDK](../agents/openai-agents-sdk.md) | Python、TypeScript | MIT | 等待审批的运行可以存下来；崩溃恢复要接[外部引擎](https://openai.github.io/openai-agents-python/running_agents/#durable-execution-integrations-and-human-in-the-loop) | [按工具设置](https://openai.github.io/openai-agents-python/human_in_the_loop/) |
| [Google ADK](../agents/google-adk.md) | Python、TypeScript、Java、Go、Kotlin | Apache-2.0 | 开启后可以[恢复运行](https://adk.dev/runtime/resume/)；文档只列了 Python、Java（实验性质）和 Kotlin | [按工具设置](https://adk.dev/tools-custom/confirmation/)，但不支持它的数据库和 Google Cloud 会话存储 |

以上所有框架，你自己写的工具默认都会直接执行，除非你设置了审批。少数内置工具默认会先询问，比如 Microsoft Agent Framework 的文件访问工具。启用每个工具前都要确认一下。

## 大家常比的几组

### LangChain 还是 LangGraph？

它们是上下两层，不是对手。LangChain 给你一个现成的 agent，[底层运行在 LangGraph 上](https://docs.langchain.com/oss/python/concepts/products)。先用 LangChain；等你要自己决定步骤顺序、分支和循环时，再往下用 LangGraph。同一团队还有更上层的 Deep Agents，规划、子 agent 和文件工具都已备好。

### LangGraph 还是 CrewAI？

看你习惯怎么描述工作。用 CrewAI，你描述的是人：角色、目标、任务。用 LangGraph，你描述的是路径：先走这步，再走那步，或者退回去。CrewAI 更好懂，上手更快；LangGraph 更容易看清一次运行为什么走到了那里。

“CrewAI 不能分支、不能恢复”的说法已经过时。它的 [Flows](https://docs.crewai.com/en/concepts/flows) 支持状态、分支和路由，现在也有检查点。没变的是成本：每多一个 agent，就多一批模型调用。

### Pydantic AI 还是 LangChain？

想要严格的类型、少一些隐藏行为，选 Pydantic AI。想要更多现成的连接，选 LangChain。Pydantic AI 第 2 版（2026 年 6 月）改了接口，照教程做之前先看它用的是哪一版。

### LlamaIndex 还是 Haystack？

两个都适合需要检索文档的 agent。LlamaIndex 的数据连接更多，但公司说[重心已转向 LlamaParse](https://github.com/run-llama/llama_index)，也就是它的文档解析服务。Haystack 让检索流程的每一步都看得见、换得掉。

### eve 还是 Mastra？

两个都是 TypeScript 框架，都带渠道、定时和审批。eve 用一个文件夹来描述 agent，每个会话都自动保存；它由 Vercel 开发，在 Vercel 上最顺。Mastra 有工作流、更多种记忆和测试界面，数据库要自己接。Mastra 有一部分功能需要商业许可，比如按角色管理权限。

### OpenAI Agents SDK 还是 LangGraph？

agent 主要是对话、用工具、互相交接，选 OpenAI Agents SDK。流程步骤多、必须按固定路径走，或崩溃后要接着跑，选 LangGraph。

## 新项目不要选

- **AutoGen：** 微软已把它[归档](https://github.com/microsoft/autogen)，不再提供安全修复。继任者是 [Microsoft Agent Framework](../agents/microsoft-agent-framework.md)。
- **[Semantic Kernel](../agents/semantic-kernel.md)：** 仍在发版，但微软称 Agent Framework 是它的[继任者](https://github.com/microsoft/semantic-kernel)，并提供[迁移指南](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/)。Agent Framework 没有 Java 版。Semantic Kernel 的 [Java 版](https://github.com/microsoft/semantic-kernel-java)还在，但最近一次发版是 2026 年 4 月；新项目动手前，先和 [Google ADK](../agents/google-adk.md) 的 [Java 版](https://github.com/google/adk-java)比较一下。

## 决定之前

- **测一次重启。** “崩溃后能恢复”往往意味着某一步可能执行两次。确认重复执行不会多发一封邮件或多扣一次款。
- **自己设置审批。** 先从会发送、删除、付款或发布的操作开始。
- **看默认会往外发什么。** CrewAI 默认发送[匿名使用数据](https://docs.crewai.com/en/telemetry)，设置 `CREWAI_DISABLE_TELEMETRY=true` 可以关闭。Haystack [也一样](https://docs.haystack.deepset.ai/docs/telemetry)，关闭方法是设置 `HAYSTACK_TELEMETRY_ENABLED=False`。[eve](https://eve.dev/docs/reference/telemetry)（`EVE_TELEMETRY_DISABLED=1`）和 LangGraph（`LANGGRAPH_CLI_NO_ANALYTICS=1`）的命令行工具默认也会上报使用情况。[Mastra](https://mastra.ai/reference/cli/mastra#telemetry) 在服务器上也会上报，设置 `MASTRA_TELEMETRY_DISABLED=1` 可以关闭。OpenAI Agents SDK 会把[运行记录](https://openai.github.io/openai-agents-python/tracing/)（含提示词和回复）发给 OpenAI，设置 `OPENAI_AGENTS_DISABLE_TRACING=1` 可以关闭。这份清单不一定完整。
- **锁定版本。** 这些项目变化很快，教程容易过时。
- **找到收费的边界。** 代码库是开源的（Mastra 的 `ee/` 目录除外），但托管、监控面板和可视化构建器往往是同一家公司的商业产品。
- **把工具单独写。** 用普通函数或 [MCP](https://modelcontextprotocol.io) 服务来写工具。以后换框架，能带走的就是这部分。

## 也值得一看

[DSPy](../agents/dspy.md) 解决的是另一个问题：用你的样例反复测试，自动改进提示词。它是 Python 库，可以和本页的 Python 框架搭配使用。

## 下一步

拿一个真实任务，用两个候选各做一遍。重点比较出错之后好不好查原因，而不是第一个演示跑得有多快。想横向看能力打分，用[能力矩阵](../capabilities/matrix.md#自建框架)。上线后怎么监控，看 [Agent 观测与评估](observability-and-evals.md)。
