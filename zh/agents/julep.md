# Julep

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](julep.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/julep.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Julep 3 是一个 Python 框架，用来写可持久化、可审计、强制审批的 agent 流程。它是对旧版托管 Julep 的彻底重写，仍是候选版本，主分支自 2026 年 7 月起没有新提交。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Julep AI, Inc. |
| 路线 | Python 的持久化 agent 框架 |
| 是否开源 | 是，Apache 2.0 |
| 状态 | 候选版本；主分支最近一次提交在 2026 年 7 月 29 日（2026 年 12 月 27 日核查） |
| 最适合 | 想要可重放的流程、部署时就检查审批环节，并能接受预发布软件的 Python 团队 |
| 主要代价 | 仍是预发布版本，五个月没有更新，而且一切都要自己运行 |
| GitHub 仓库 | https://github.com/julep-ai/julep |

## 同一个名字，两个产品

较早的文章介绍的是 **Julep v1**：一个带 REST API 和 YAML 任务的托管平台，代码已冻结在 `v1` 分支。**Julep 3** 是另一个产品：自己安装、自己运行的框架。项目方说两者之间[没有迁移路径](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/coming-from-v1.mdx)。直接 `pip install julep` 装到的仍是 2.x；第 3 版要用 `pip install --pre julep`。旧官网 julep.ai 现在会跳转到另一个产品。

## 什么时候选它

- 你想用 Python 代码（`@flow`）写 agent 流程，并让它能崩溃后恢复、能重试。
- 你想要漏不掉的审批：如果危险工具前面没有人工确认，严格部署会直接拒绝。
- 你已经在用 Temporal，或者有 Postgres 可以给 DBOS 用。

## 什么时候别选

- 你需要稳定版本，或者活跃的维护。
- 你想要托管服务。Julep 3 没有人替你托管。
- 你不写 Python。同样思路的成熟选择，可以看 [LangGraph](langgraph.md) 或 [Pydantic AI](pydantic-ai.md)。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 持久化工作流 | 强 | 可在本地、Temporal 或 DBOS（用自己的 Postgres）上运行 |
| 人工审批 | 很强 | 部署之前就检查审批环节 |
| 记忆 | 中 | 会话能跨轮次保留状态；生产环境需要自备持久化的会话存储 |
| 部署控制 | 强 | 只能自己运行，另有可选的自托管控制面 |
| 成熟度 | 弱 | 候选版本，近期没有提交 |

## 使用代价

本地试用复杂度是 Medium，生产环境是 High：Temporal 或 Postgres 要自己运维，用到控制面时也要自己运行。

## 最后一句

如果你看重审批和审计，它的设计值得一读。如果系统现在就要上生产，请选有稳定版本、仍在维护的框架。

## 来源

- [Julep README](https://github.com/julep-ai/julep) · [从 Julep v1 过来](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/coming-from-v1.mdx) · [能力与安全](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/guides/capabilities-and-safety.md) · [PyPI](https://pypi.org/project/julep/)
