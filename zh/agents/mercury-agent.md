# Mercury Agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](mercury-agent.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/mercury-agent.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Mercury Agent 是一个自托管的个人 agent，以一个后台服务运行，可以在桌面、终端和聊天应用之间接着用，并带有权限模式和每日 token 预算。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | cosmicstack-labs |
| 路线 | 自托管多通道 agent，带权限控制 |
| 是否开源 | 是（MIT，TypeScript） |
| 使用入口 | 桌面应用（macOS、Windows、Linux）、终端、网页面板、Telegram、Discord、Slack、Signal；WhatsApp 通过插件接入 |
| 手机 | iPhone 和 Android 应用要自己从源码构建，还没有上架应用商店 |
| 模型 | 15 家以上 provider，支持自动回退，包括 Anthropic、OpenAI 和本地模型；另有可选的托管服务 Mercury Cloud |
| 最适合 | 想要一个跨设备常驻的助手，并限制它能做什么、能花多少的人 |
| 主要代价 | 你要一直运行一个能接触文件和账号的服务，并及时更新 |
| 官网 | https://mercuryagent.sh/ |
| GitHub 仓库 | https://github.com/cosmicstack-labs/mercury-agent |

## 什么时候选它

- 你想在电脑上开始任务，再从聊天应用里接着做，并共用同一份记忆。
- 你想决定它能自主到什么程度：**Ask Me**（先问你）、**Auto**（由审查模型判断，1.5.6 起）或 **Allow All**（全部放行）。命令黑名单和文件夹限制在每种模式下都有效。
- 你想要每日 token 预算。
- 你还想用同一个 agent 写代码（`mercury code .`）。

## 什么时候别选

- 你只想要一个做单次任务的 coding agent。
- 你不想运行和更新后台服务。
- 你需要有支持承诺的厂商托管产品。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 权限 | 很强 | 三种模式，另有命令黑名单和文件夹限制 |
| 记忆 | 强 | “Second Brain”，存在本地 SQLite 文件里 |
| 调度 | 强 | 后台常驻，支持定时任务 |
| 渠道 | 很强 | 桌面、终端、网页和多个聊天应用 |
| 模型选择 | 强 | 15 家以上 provider 和本地模型 |

## 使用代价

复杂度是 Medium。**请使用 1.3.0 或更高版本。** 项目在 2026 年 10 月公布了[六个安全漏洞](https://github.com/cosmicstack-labs/mercury-agent/security/advisories)，其中一个为严重级别，到 1.3.0 已全部修复。接入聊天应用之前先选好权限模式，慎用 Allow All。

## 和同类相比

- [Hermes Agent](hermes-agent.md) 更看重 skills、记忆和把任务委派给子 agent。
- [OpenClaw](openclaw.md) 是覆盖更多渠道和设备的网关，默认设置更宽松。
- [Goose](goose.md) 以扩展和本机工作为中心，而不是从聊天应用随时联系。

## 最后一句

想要一个限制清楚、入口又多的个人 agent，它值得认真考虑。只是写代码，请先看 coding agent。
