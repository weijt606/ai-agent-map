# Continue

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](continue.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/continue.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Continue 是一个开源编码助手，可在 VS Code、JetBrains 和终端里使用，模型自己选。它已经停止维护：被 Cursor 收购，仓库只读，所以不建议现在开始用。

> **已停止维护（2026-12-31 核对）**：[README](https://github.com/continuedev/continue) 写明仓库“is no longer actively maintained and is read-only for all users”（不再积极维护，对所有用户只读），2.0.0 是最后一个版本。[官网](https://continue.dev)写明 Continue 已被 Cursor 收购。Cursor 后来改名为 [Grok Build 桌面版](cursor.md)。下面的能力表描述的是停止维护之前的产品。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Continue Dev, Inc.，已被 Cursor 收购 |
| 状态 | 已停止维护，2.0.0 是最后一个版本 |
| 路线 | 开源编辑器中心 AI 助手 |
| 是否开源 | 是，Apache 2.0 |
| 最适合 | 已经在用、并接受它不再更新的人 |
| 主要代价 | 项目不再提供修复和安全更新，模型也要自己配置 |
| 官网 | https://continue.dev |
| GitHub 仓库 | https://github.com/continuedev/continue |

## 什么时候选它

- 你已经在用，它还能满足需要，并且你接受没有人再维护它。
- 你想自己 fork：代码以 Apache 2.0 开源。

## 什么时候别选

- 你现在正要选工具。想要编辑器里的开源助手，可以比较 [Cline](cline.md)，也先看看它自己换了东家的情况。
- 你需要安全修复或对新模型的支持。
- 你想要团队服务。依赖它的托管部分之前，先确认还在不在运行。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 自动补全 | 强 | Tab 补全，支持任意模型 |
| 对话 | 强 | 编辑器内 inline chat |
| 代码编辑 | 强 | inline 编辑和重构 |
| Agent 模式 | 中 | agentic 工作流可用，但成熟度不及 Grok Build（原 Cursor）或 Cline |
| 模型灵活性 | 很强 | 云端、本地、自托管——任意 provider |
| 团队配置 | 强 | Hub 和 Mission Control 统一分发 assistant 设置 |
| CI 集成 | 中 | 通过 markdown 规则做 PR 检查 |
| 独立 runtime | 有限 | 有 CLI，主要形态是 VS Code 和 JetBrains 扩展 |

## 使用代价

选 provider、管 key 或本地 GPU、配置 assistant 都由你负责。项目已经停止，编辑器或模型变化导致它不能用的风险也由你承担。

## 最后一句

Continue 曾让人用自选模型搭配开源助手。代码还在，但项目已经结束，现在不适合作为起点。
