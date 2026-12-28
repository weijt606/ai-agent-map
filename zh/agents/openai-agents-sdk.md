# OpenAI Agents SDK

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](openai-agents-sdk.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/openai-agents-sdk.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：OpenAI Agents SDK 是一个轻量的库，用 Python 或 TypeScript 搭自己的 agent，自带 agent 之间的交接、审批和沙箱。

> **运行记录默认会发给 OpenAI。** [运行追踪](https://openai.github.io/openai-agents-python/tracing/)一开始就是打开的，在自己电脑上运行也一样（浏览器除外），内容包括提示词、回复和工具数据。设置 `OPENAI_AGENTS_DISABLE_TRACING=1` 可以关闭。如果想保留追踪、但不发送这些内容：Python 版设置 `OPENAI_AGENTS_TRACE_INCLUDE_SENSITIVE_DATA=false`；TypeScript 版要在代码里设置 [`traceIncludeSensitiveData: false`](https://openai.github.io/openai-agents-js/guides/tracing/)。Python 版的语音录音另有单独的开关 `trace_include_sensitive_audio_data`。核实日期：2026-12-28。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenAI |
| 路线 | 自建系统：agent 开发库 |
| 是否开源 | 是，MIT |
| 语言 | Python 和 [TypeScript](https://github.com/openai/openai-agents-js)，是两个独立的包 |
| 最适合 | 已经在用 OpenAI 模型、想少学框架就做出 agent 的团队 |
| 主要代价 | 仍是 0.x 版，小版本升级也可能不兼容；崩溃后恢复要接外部引擎 |
| 官网 | https://openai.github.io/openai-agents-python/ |
| GitHub 仓库 | https://github.com/openai/openai-agents-python |

## 什么时候选它

- 你用 OpenAI 的模型，想直接有工具调用、对话记录和运行追踪，不想自己拼。
- 需要一个 agent 把对话交给另一个，或者把另一个 agent 当工具来调用。[两种方式](https://openai.github.io/openai-agents-python/multi_agent/)都内置。
- 有些操作要人点头。给工具标上 [`needs_approval`](https://openai.github.io/openai-agents-python/human_in_the_loop/)，运行就会暂停；暂停的状态可以存下来，以后再继续。
- agent 要处理文件、执行命令。[沙箱 agent](https://openai.github.io/openai-agents-python/sandbox_agents/) 可以跑在本地、Docker，或 [E2B、Modal 这类托管服务](https://openai.github.io/openai-agents-python/sandbox/clients/)上。
- 你要做语音 agent。实时对话和语音 agent 都在这个库里。

## 什么时候别选

- 你想画出长流程的确切路径。它没有流程图，顺序要自己用代码写。[LangGraph](langgraph.md) 就是为这个设计的。
- 你要求崩溃后能恢复，又不想加别的组件。Python 版文档给的办法是接外部引擎，例如 [Temporal、Dapr、Restate 或 DBOS](https://openai.github.io/openai-agents-python/running_agents/#durable-execution-integrations-and-human-in-the-loop)。
- 你需要稳定的接口。项目写明小版本可能包含[不兼容的改动](https://openai.github.io/openai-agents-python/release/)。
- 你主要用其他厂商的模型。[兼容 OpenAI 接口的服务](https://openai.github.io/openai-agents-python/models/#non-openai-models)可以直接接；其他的要用仍在测试阶段的第三方适配器。OpenAI 托管的工具用不了。
- 你要的是现成的编码 agent。请用 [Codex](codex.md)。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 工具调用 | 很强 | 自己写的函数、MCP 服务器，以及 OpenAI 托管的工具 |
| 代码执行 | 强 | 本地、Docker 或托管沙箱；本地沙箱[几乎没有隔离](https://openai.github.io/openai-agents-python/sandbox/clients/) |
| 记忆 | 中 | 会话保存对话记录；从过往运行中学习是[沙箱 agent 的可选功能](https://openai.github.io/openai-agents-python/sandbox/memory/) |
| 多 agent | 强 | 支持交接，也能把 agent 当工具用 |
| 编排 | 中 | 由模型或你的代码决定顺序；没有流程图 |
| 人工审批 | 强 | 按工具设置，默认关闭；被其他 agent 调用的 agent 也管得到 |
| 定时运行 | 无 | 用你自己的调度器来启动 |
| 部署控制 | 强 | 就是你应用里的一个库 |

## 使用代价

上手成本低。有三项设置要尽早决定：

- **运行追踪：** 默认打开。签了零数据保留协议的组织用不了这个功能。
- **命令审批：** 本地 shell 和改文件的工具[默认直接执行](https://openai.github.io/openai-agents-python/tools/#approval-for-local-shell-and-file-edits)，设置 `needs_approval` 后才会询问。
- **隔离：** 在 Linux 上，本地沙箱不提供操作系统层面的保护；TypeScript 版在 macOS 上也一样。Python 版在 macOS 上只限制文件访问，不限制网络。跑不信任的内容，请用 Docker 或托管沙箱。

**第 1 版正在测试，改动很大。** Python 的 [1.0 测试版](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)改用 Codex 自己的循环来运行 agent，与现有版本不兼容。现在的循环会以 Classic 的名字保留，但导入代码要改。目前正式使用请选 0.x。

## 最后一句

如果你已经在用 OpenAI，用它做自己的 agent 上手很快。第一天就定好追踪和审批怎么设，并锁定版本。其他选择见 [AI Agent 框架对比](../comparisons/agent-frameworks.md)。
