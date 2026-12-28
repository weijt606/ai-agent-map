# OpenHuman

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](openhuman.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/openhuman.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：OpenHuman 是一个早期测试阶段的开源助手，能连接 100 多个应用。它运行在你的电脑上，但默认把记忆存到厂商的托管服务里，而且执行操作前不询问。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | tinyhumansai（作者 @senamakel） |
| 路线 | 个人助手兼 agent harness；自己运行，默认使用托管服务 |
| 是否开源 | 是（GPL-3.0） |
| 状态 | 早期 beta |
| 使用入口 | 桌面应用（macOS、Windows、Linux）、终端、无界面服务器、消息渠道 |
| 模型 | 厂商托管线路、自己的 provider key，或通过 Ollama、LM Studio、MLX 使用本地模型 |
| 最适合 | 想在一个助手里连接很多应用，并接受托管后端的人 |
| 主要代价 | 默认依赖托管服务，beta 阶段功能不稳，安全设置要自己打开 |
| GitHub 仓库 | https://github.com/tinyhumansai/openhuman |

## 连接账号之前先看

- **记忆会离开你的电脑。** [隐私说明](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-and-security.md)写明，工作区文件和设置留在本机，但记忆不会。记忆存在 CortexDB 里，由厂商托管，或放在你指定的地址；托管服务能读取它存储的内容。两者都不设置，记忆功能就是关闭的。语音输入也会发到线上服务转成文字。
- **审批默认关闭。** 除了少数强制情况，[操作不经询问就执行](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/approval-gate.md)，要设置 `[autonomy] enabled = true` 才会询问。
- **有仅本地模式。** 它会禁用云端模型、网页工具和应用连接，并且[需要你自己的模型服务](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-mode.md)；想用记忆，还要在同一台电脑上运行自己的 CortexDB。语音输入是例外：仍会发给线上的语音转文字服务，介意的话请关闭语音。
- **请保持更新。** 项目在 2026 年 10 月公布了 12 个[安全漏洞](https://github.com/tinyhumansai/openhuman/security/advisories)，其中 2 个为严重级别，当前发布版都已修复。

## 什么时候选它

- 你想让一个助手连上邮件、日历、笔记和聊天，并且能接受其中的托管部分。
- 你用 Rust 开发，除了应用还想要一个 agent 库。

## 什么时候别选

- 你要求记忆留在本机，又不想自己运行数据库。
- 你希望一开始就有审批，或者需要稳定的产品。
- 你需要宽松许可证。GPL-3.0 会限制在闭源产品里的使用。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 应用连接 | 很强 | 通过 Composio 连接 100 多个应用，另有 MCP 和 skills |
| 记忆 | 中 | 能记住对话、文档和经验，但要先登录或接上自己的 CortexDB 才会启用。在主分支上，[第一轮对话可能还用不上记忆](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/memory.md) |
| 人工审批 | 中 | 有，但默认关闭 |
| 本地运行 | 中 | 可以做到，但要额外配置，功能也会减少 |

## 使用代价

使用托管服务时复杂度是 Medium；全部自己运行则是 High。

## 最后一句

早期版本使用本地的 “Memory Tree”，很多文章至今还这样介绍，但这套设计[已经移除](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/overview/roadmap.md)。现在应该把 OpenHuman 看成一个代码开源、默认托管的助手。

官方文档对应的是主分支，比这次核查的最新发布版（v0.64.15，2026 年 10 月 9 日）更新，细节可能有出入。
