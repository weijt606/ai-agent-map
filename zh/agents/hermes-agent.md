# Hermes Agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](hermes-agent.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/hermes-agent.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Hermes Agent 是 Nous Research 的开源个人 agent，可以自己部署，也可以用官方付费的 Hermes Cloud 托管。重点是长期记忆、技能和任务委派，也能接聊天软件和定时任务。它适合长期使用，不适合只跑一次任务；权限、工具和记忆需要持续打理。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Nous Research |
| 路线 | 自托管多 agent / 长期工作环境 |
| 是否开源 | 是，[MIT](https://github.com/NousResearch/hermes-agent/blob/HEAD/LICENSE) |
| 最适合 | 需要 memory、skills、delegation、消息渠道 |
| 主要代价 | 需要持续管理权限、工具和记忆 |
| 官网 | https://hermesagent.com/ |
| GitHub 仓库 | https://github.com/NousResearch/hermes-agent |

## 什么时候选它

- 你想要一个长期使用的自托管 agent，而不是一次性执行器。
- 你要把 CLI、消息渠道、MCP、skills 和 memory 串起来。
- 你确实需要 subagents、调度和长期上下文。

## 什么时候别选

- 你只想快速扔一个 coding task 进去。
- 你不想碰模型、权限、toolsets 和后端配置。
- 你想要完全不用自己打理的 agent。[Hermes Cloud](https://hermesagent.com/cloud) 可以代为托管，但权限、工具和记忆仍由你自己决定。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| Tool use | 强 | 工具面很宽 |
| Code execution | 强 | 支持多种终端和运行后端 |
| Memory | 强 | 是它的重要差异化之一 |
| Scheduling | 强 | 适合长期自动化任务 |
| Multi-agent delegation | 强 | 很适合分工和并行工作 |

## 使用代价

复杂度是 Medium。安装不一定最难，真正的成本在于它不是“一次性对话工具”，而是一个需要长期整理和维护的环境。

## 最后一句

如果你想要的是一个能长期陪你工作的自托管 agent 环境，Hermes 很值得排进 shortlist。