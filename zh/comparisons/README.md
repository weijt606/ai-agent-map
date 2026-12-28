# Comparisons

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](README.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/README.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这个目录只做一件事：把会被放在同一张 shortlist 里的项目放在一起比。

不做排行榜，不给总分，也不写“宇宙最强 agent”。

## 比较原则

- 只比较解决同一类问题的项目。
- 一定写出 trade-off，而不是只写功能表。
- 优先回答“为什么选 A，不选 B”。
- framework 和成品 agent 不放在同一根尺子上硬比。

## 当前已写

- [主流 agent 选型矩阵](mainstream-agent-landscape.md)
- [终端编码 CLI Agent](coding-cli-agents.md)
- [怎样同时运行多个编码 agent](parallel-coding-agents.md)——git worktree 的用法，以及 Orca、T3 Code、Paseo、herdr、Paradev 对比
- [AI Agent 框架对比](agent-frameworks.md)——LangChain、LangGraph、CrewAI、Pydantic AI 等，用来自己搭 agent
- [Agent Harness 框架对比](agent-harness-frameworks.md)
- [Agent 记忆方案对比](memory-approaches.md) —— 项目在*怎么*记这件事上的差异
- [Agent 观测与评估](observability-and-evals.md) —— 上线之后你怎么知道 agent 还正常
- [消费级个人 agent](personal-agents.md) —— 你把日常交出去的闭源 agent，按事实和控制力比较；不做热度排名
- [基准与计费](benchmarks-and-billing.md) —— 编码能力，以及 agent 怎么收费
- [Agent Skills](agent-skills.md) —— skill 是什么、在哪里能用，以及主要 skill 集合与框架的对比

另见[能力矩阵](../capabilities/matrix.md) —— 每个项目在统一能力维度上的打分。