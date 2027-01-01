# OpenHands

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](openhands.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/openhands.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：OpenHands 现在的主产品是 Agent Canvas：一个自托管的控制台，既能跑它自己的开源 agent，也能跑 Claude Code、Codex 等，并支持自动化任务。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenHands |
| 路线 | 自托管的 coding agent 控制台，自带一个开源 agent |
| 是否开源 | 是，[MIT](https://github.com/OpenHands/OpenHands/blob/HEAD/LICENSE) |
| 最适合 | 想用一个自托管网页界面管理多个 coding agent，并按时间或事件自动触发任务的人 |
| 主要代价 | 后端要自己运行，模型要自己配置，agent 和本机文件隔离到什么程度也要自己决定 |
| 官网 | https://openhands.dev/ |
| GitHub 仓库 | https://github.com/OpenHands/OpenHands |

## 什么时候选它

- 你想在一个地方运行 OpenHands、Claude Code、Codex、Gemini、Pi、OpenCode 或其他支持 ACP 的 agent，后端可以在本地、远程或云端。
- 你想让 agent 按时间表启动，或由 GitHub、Slack 等工具里的事件触发。
- 你想自托管，同时保留改用托管版（OpenHands Cloud）的余地。

## 什么时候别选

- 你要终端优先的 agent。单独的 [OpenHands CLI](https://github.com/OpenHands/OpenHands-CLI) 已不再积极维护，它的 README 建议改用 Agent Canvas。
- 你只想要编辑器里的轻量 agent。
- 你不想运行和更新一个服务。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 自托管 | 强 | 可用 npm、Docker 或源码安装；后端可在本地、远程或云端 |
| 运行其他 agent | 强 | 支持任何兼容 Agent Client Protocol（ACP）的 agent |
| 自动化 | 强 | 定时和事件触发是主打功能 |
| 隔离 | 中 | 取决于安装方式，见下文 |
| CLI 工作流 | 弱 | 单独的 CLI 已不再维护 |

## 使用代价

复杂度是 Medium。`npm install -g @openhands/agent-canvas` 需要 Node.js 24 以上和 `uv`。

**隔离程度由你决定，最简单的装法没有隔离。** README 提醒，直接安装会在本机上运行，agent 可以访问整个文件系统。用 Docker 可以把它限制在你挂载的文件夹里，设置 `OH_CONVERSATION_RUNTIME=docker` 则让每个对话用单独的容器。审批方式在设置的 Verification 里调整。

## 最后一句

现在应该把 OpenHands 看成在自己的基础设施上运行多个 coding agent、并让它们自动干活的地方。如果你印象里它是带 CLI 的单个软件工程 agent，那个产品已经变了。

## 来源

- [OpenHands README](https://github.com/OpenHands/OpenHands) · [OpenHands CLI（已不再维护）](https://github.com/OpenHands/OpenHands-CLI) · [文档](https://docs.openhands.dev/overview/introduction) · [Agent Canvas 设置](https://docs.openhands.dev/openhands/usage/agent-canvas/customize-and-settings)
