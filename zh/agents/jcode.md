# jcode

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](jcode.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/jcode.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：jcode 是一个用 Rust 写的快速终端 coding agent，适合用你已有的模型账号同时跑很多会话。它的自动记忆召回现在依赖远程服务。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Jcode，[Y Combinator 孵化的公司](https://www.ycombinator.com/companies/jcode)（`1jehuang/jcode`） |
| 路线 | Agent harness 框架，终端优先的 coding harness |
| 是否开源 | 是（MIT，Rust） |
| 使用入口 | macOS、Linux、Windows 终端；桌面端和 iPhone 应用在测试中 |
| 模型 | 用 Claude、OpenAI、Gemini、Copilot 账号登录，或接任何 OpenAI 兼容端点，包括本地模型 |
| 计费方式 | 客户端免费，使用你自己的模型账号；另有可选的 Jcode 订阅 |
| 最适合 | 在一台机器上并行跑很多会话的开发者 |
| 主要代价 | 变化很快，而且隔离要自己做 |
| GitHub 仓库 | https://github.com/1jehuang/jcode |

## 什么时候选它

- 你要并排跑很多会话，在意内存占用和启动速度。项目公布了自己的测试数据，本站没有重复测试。
- 你想用一个工具接入已经付费的各家模型账号。
- 你想让几个 agent 在同一个仓库里工作，并在别的 agent 改了它读过的文件时收到提醒。

## 什么时候别选

- 你希望记忆召回完全留在本机。
- 你需要内置沙箱。文档说明它的工具限制不等于文件系统沙箱。
- 你想要变化慢的工具，或模型厂商自己调校的产品，例如 [Claude Code](claude-code.md) 或 [Codex](codex.md)。

## 记忆现在怎么工作

较早的介绍（包括本页旧版）写的是用 embedding 检索的本地记忆图谱。这套设计在 [2026 年已被替换](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md)。记忆仍存在本地文件里，但挑选相关记忆这一步交给名为 Jev 的远程模型，通过 Jcode 订阅、OpenRouter、TypeSafe 或 AI/ML API 接入，存下的记忆会分批发送过去。没有接入其中任何一个时，只能列出记忆和按关键词搜索。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 多会话 | 很强 | 多个会话共用一个后台进程 |
| 模型选择 | 很强 | 主流厂商账号登录，另支持兼容端点 |
| 多 agent 协作 | 强 | 同一仓库内的 swarm 模式 |
| 记忆 | 中 | 自动召回需要远程服务 |
| 安全控制 | 中 | hook 可以拦截工具；hook 目前还没有审批提示 |

## 使用代价

复杂度是 Low 到 Medium。安装只要一条命令。如果代码或任务不可信，请放在容器或单独的系统账号里运行。

## 最后一句

看重速度和多会话，选 jcode。想要一个更小、方便自己改的循环，看 [Pi](pi.md)。更多选择见 [agent harness 框架对比](../comparisons/agent-harness-frameworks.md)。

## 来源

- [README](https://github.com/1jehuang/jcode) · [记忆架构](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md) · [Hooks](https://github.com/1jehuang/jcode/blob/master/docs/HOOKS.md) · [文档](https://jcode.sh/docs)
