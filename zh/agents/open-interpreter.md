# Open Interpreter

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](open-interpreter.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/open-interpreter.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> *2026-12-27：* 本页已重写。Open Interpreter 原来是一个 Python 工具，让模型写的代码不经沙盒直接在你的机器上运行。现在这个仓库里是另一个程序：基于 OpenAI Codex、用 Rust 写的编码 agent。README 把原版用户指向社区分支 [endolith/open-interpreter](https://github.com/endolith/open-interpreter)。

一句话：Open Interpreter 是从 Codex 分出来的终端编码 agent，面向低成本模型和开放模型，可以切换成其他 agent 的 harness 风格来配合你用的模型。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Open Interpreter |
| 路线 | 面向低成本模型和开放模型的终端编码 agent |
| 是否开源 | 是（Apache-2.0） |
| 最适合 | 想用 Kimi K3、DeepSeek、GLM 这类模型，又喜欢 Codex 式终端操作的开发者 |
| 主要代价 | 代码库还年轻，跟着 Codex 上游走；模型用量由你接入的厂商计费 |
| 官网 | https://www.openinterpreter.com |
| GitHub 仓库 | https://github.com/openinterpreter/openinterpreter |

## 什么时候选它

- 你喜欢 Codex 的终端用法，但想跑其他厂商的模型。`/model` 切换厂商和模型，兼容 OpenAI 的接口可以走 Chat Completions。
- 你想让 harness 配合模型。`/harness` 提供 `claude-code`、`kimi-code`、`qwen-code`、`zcode`、`minimal` 等风格。
- 你想在编辑器里用它：`interpreter acp` 让它作为 Agent Client Protocol agent 运行。
- 你已经在用 Codex SDK 开发。它使用同一套 exec 协议，README 写明改一行可执行文件路径即可接入。

## 什么时候别选

- 你要的是原来的 Python 工具。写着 `pip install open-interpreter` 的教程讲的是那个版本，请看社区分支。
- 你主要用 OpenAI 的模型。[Codex](codex.md) 是它的上游。
- 你要一个经过长期检验的工具。GitHub 上列出的 Rust 版首个发布在 2026 年 6 月。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 模型灵活性 | 强 | 支持多家托管厂商，以及兼容 OpenAI 的接口 |
| harness 切换 | 强 | README 列出十种风格 |
| 安全 / 沙盒 | 强 | macOS、Linux、Windows 上有只读、工作区可写、完全访问三种模式，审批策略单独设置 |
| 可扩展性 | 强 | MCP、skills、hooks 和 `AGENTS.md`；共用 `.agents/skills` 目录 |
| 多 agent | 中 | 默认开启 subagent，文档中的设置为最多 6 个线程并行 |
| 界面测试 | 中 | 自带 QA skill，用 agent-browser 操作网页应用，用 Cua 操作原生应用 |
| 成熟度 | 中 | 版本号仍是 0.0.x |

## 使用代价

复杂度 Low 到 Medium。一条命令安装，用过 Codex 的人会很熟悉。先读[沙盒与审批页](https://www.openinterpreter.com/docs/terminal/sandbox)：`--yolo` 会同时去掉审批提示和沙盒。

## 最后一句

把它当成给非 OpenAI 模型用的 Codex 式 agent，和 [opencode](opencode.md)、[Kimi Code](kimi-code.md)、[Qwen Code](qwen-code.md) 放在一起比。2026 年 6 月以前写 Open Interpreter 的文章，讲的多半是原来那个程序。

## 来源

- [README](https://github.com/openinterpreter/openinterpreter/blob/main/README.md) · [LICENSE](https://github.com/openinterpreter/openinterpreter/blob/main/LICENSE) · [Releases](https://github.com/openinterpreter/openinterpreter/releases)
- [沙盒与审批](https://www.openinterpreter.com/docs/terminal/sandbox) · [Subagents](https://www.openinterpreter.com/docs/terminal/subagents) · [迁移](https://www.openinterpreter.com/docs/terminal/migrate)，2026-12-27 读取
