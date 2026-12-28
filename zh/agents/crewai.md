# CrewAI

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](crewai.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/crewai.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：CrewAI 是一个 Python 框架，用来编排基于角色的 AI agent 团队协作完成复杂任务。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | CrewAI Inc. |
| 路线 | 多 agent 编排框架 |
| 是否开源 | 是，MIT |
| 最适合 | 想让多个 agent 按角色分工协作——研究员、写手、审稿人——快速搭原型 |
| 主要代价 | 每多一个 agent，token 花费就更高；有 Crews 和 Flows 两种组织方式，要学会什么时候用哪种 |
| 官网 | https://crewai.com |
| GitHub 仓库 | https://github.com/crewAIInc/crewAI |

## 什么时候选它

- 你想按角色、目标和背景定义 agent，然后让它们作为 crew 协作。
- 你需要顺序、层级或并行的任务管线，agent 之间可以互相委派。
- 你想快速搭多 agent 原型，不想一上来就面对陡峭学习曲线。
- 你想把自由协作和固定步骤结合起来：[Flows](https://docs.crewai.com/en/concepts/flows) 能在 crew 外面加上状态、分支和路由。
- 你需要任务能[从检查点恢复](https://docs.crewai.com/en/concepts/checkpointing)。
- 你需要 MCP 和 A2A 协议支持。
- 你想自由选模型——OpenAI、Anthropic、本地 LLM 都行。

## 什么时候别选

- 你想把每一步都画成明确的图，并能在任意位置暂停。[LangGraph](langgraph.md) 就是为此设计的。
- 你想要一个在所有场景都通用的审批开关。CrewAI 的 [`tools_requiring_approval`](https://docs.crewai.com/en/guides/agents/standalone-agent-projects) 只在对话中会暂停等人；crew 和 flow 里要用[工具钩子](https://docs.crewai.com/en/learn/tool-hooks)或[反馈步骤](https://docs.crewai.com/en/learn/human-feedback-in-flows)。
- 你需要开箱即用的生产级可观测性（需要付费 Enterprise）。
- 你要的是一个成品 agent 产品，不是搭建用的框架。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 角色型 agent | 很强 | 核心设计模式——每个 agent 有 role、goal、backstory |
| 任务管线 | 强 | 支持顺序、层级、并行 |
| Agent 委派 | 强 | Agent 可以将任务委派给其他 agent |
| 记忆 | 中 | 内置短期和长期记忆 |
| 工具调用 | 强 | Agent 可调用工具和 API |
| MCP / A2A | 中 | 2026 年已支持 |
| 可视化构建器 | 中 | 付费 Enterprise 平台提供 |
| 流程控制 | 强 | Flows：状态、分支、路由和事件触发 |
| 保存与恢复 | 强 | crew、flow 和 agent 都有检查点；自动写入失败时只记日志，不会中断运行 |
| 人工审阅 | 中 | flow 里的反馈步骤；对话中可按工具审批；其他场景用工具钩子；付费平台上有基于 webhook 的审阅 |

## 使用代价

复杂度 Medium。开源核心免费，上手快——定义角色、组建 crew、运行。真实成本在 LLM API token 上：每次 agent 调用就是一次模型调用，多 agent crew 的花费成倍增长。商业平台 CrewAI AMP 另外提供托管和监控。这个库默认发送[匿名使用数据](https://docs.crewai.com/en/telemetry)，设置 `CREWAI_DISABLE_TELEMETRY=true` 可以关闭。

## 最后一句

CrewAI 是角色协作型多 agent 原型的最快路径。先用一个 crew 起步，等步骤顺序变得重要时，再用 Flow 把它包起来。和其他框架的比较，见 [AI Agent 框架对比](../comparisons/agent-frameworks.md)。
