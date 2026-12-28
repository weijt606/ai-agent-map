# Letta (MemGPT)

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](memgpt.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/memgpt.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Letta（原名 MemGPT）是一个以记忆为核心的开源 agent harness。每个 agent 都有自己的记忆文件，会边学边改，并在每次对话里用上。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Letta, Inc. |
| 路线 | 带持久记忆的有状态 agent 平台 |
| 是否开源 | 是，Letta Code 采用 Apache 2.0；Letta Cloud 是托管服务 |
| 最适合 | 需要跨会话记住上下文的 agent：长期运行的助手、一用几个月的 coding agent、随时间积累的上下文 |
| 主要代价 | 维护记忆会多用一些模型调用；agent 要么存在 Letta Cloud，要么自己备份 |
| 官网 | https://www.letta.com |
| GitHub 仓库 | https://github.com/letta-ai/letta-code |

## 命名说明

MemGPT 是论文中的设计模式（LLM 自编辑记忆）。Letta 是基于这个模式的公司和产品，现在的产品叫 Letta Code。原始的 `cpacker/MemGPT` 仓库会跳转到 `letta-ai/letta`，而后者[现在只是指向 Letta Code](https://github.com/letta-ai/letta#historical-source)；旧的 API server 已经停用，代码留在 archive 分支。

## 什么时候选它

- 你需要 agent 跨会话记住信息，不只是一次对话内，而是跨越几天甚至几周。同一个 agent 的所有对话共用一份记忆。
- 你想让 agent 自己管理记忆。它会直接修改自己的记忆文件，还有一个叫 [dreaming](https://docs.letta.com/configuration/memory) 的后台过程，可以回看以前的对话并更新记忆。
- 你想看到并改正 agent 记住的内容。记忆是一个 Markdown 文件夹，叫 [MemFS](https://docs.letta.com/concepts/memfs)，每次改动都存进 git。
- 你想让 agent 把重复的工作整理成以后能再用的 skill。
- 你想在终端、浏览器和 Slack、Telegram 这类聊天工具里用同一个 agent，或者通过 [Agent SDK](https://docs.letta.com/agent-sdk) 放进自己的应用。

## 什么时候别选

- 你已经在用 LangGraph、CrewAI 或 AutoGen（现为 [Microsoft Agent Framework](microsoft-agent-framework.md)），只想加一层记忆。Letta 是一整套 agent harness，不是能插在旁边的部件。
- 你需要步骤固定的多步工作流。Letta 的 agent 可以启动 subagent，也能调用别的 agent，但重点还是记忆。
- 你的任务是无状态、短周期的，所有内容都能放进单个上下文窗口。
- 你想要最简单的记忆方案。Mem0 更轻量。
- 你希望不用设置就能按意思搜索记忆文件。这项功能[默认没有](https://docs.letta.com/concepts/memfs)，要另装扩展。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 持久记忆 | 很强 | 核心文件直接放进提示词，其他文件用到时再打开，以前的消息也能搜索 |
| 上下文管理 | 很强 | agent 自己修改记忆；窗口快满时，较早的消息会压缩成摘要 |
| 有状态 | 很强 | 换对话、换模型，同一个 agent 的身份和记忆都还在 |
| 技能学习 | 强 | agent 会根据以前的工作编写和更新自己的 skill |
| 记忆版本管理 | 强 | 所有 agent 的记忆都由 git 管理，改动有历史可查 |
| 多 agent 编排 | 中 | 内置 [subagent](https://docs.letta.com/configuration/subagents) 在后台运行，agent 之间也能互相调用 |
| 可视化查看 | 中 | web 应用里能看记忆文件、记忆关系图和改动历史 |

## 使用代价

复杂度 Low 到 Medium。命令行工具用 npm、uv 或 pipx 安装，不再需要 Docker 和 PostgreSQL。第一次启动时要选 agent 存在哪里：

- **Letta Cloud** 是默认选项，需要账号。好处是在网页和其他电脑上都能用同一个 agent。
- **[本地模式](https://docs.letta.com/self-hosting)** 不需要账号，消息和记忆都留在你的电脑上。但没有自动备份，也不能在 Letta 的 web 应用里打开。

不管选哪种，只要接的是远程模型，提示词还是会发给模型厂商。dreaming 会增加模型调用：默认在对话被压缩时启动，可以用 `/sleeptime` 调整或关掉。在 Windows 上直接运行时，自动 dreaming 默认是关的。

## 最后一句

如果你的 agent 需要"记住"，Letta 是本图上最认真的开源选择。你能看到、改正、回退它的记忆，agent 也会越用越好。代价是要整套换用它的 harness，多付一些模型调用，并决定 agent 是交给 Letta Cloud 保存，还是自己备份。
