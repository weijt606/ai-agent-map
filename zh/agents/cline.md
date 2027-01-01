# Cline

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](cline.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/cline.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Cline 是装在编辑器里的开源编码 agent。哪些操作要你批准由你决定，但要先检查设置：按当前扩展的代码，默认改文件前不会询问。

> **已被 Replit 收购（2026-12-16）：** Replit 宣布收购 Cline，团队全员加入 Replit。Cline 说代码继续以 Apache 2.0 开源。Cline 账号当天停止新注册，订阅不再续费，Cline 额度和 ClinePass 只能用到 **2027 年 1 月 15 日**。公告没提到用自己的 provider key 跑 Cline 会有变化。来源：[Replit](https://replit.com/news/replit-acquires-cline)、[Cline](https://cline.bot/announcement)。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Cline（2026-12-16 起归 Replit） |
| 路线 | 编辑器内 coding agent，可设置批准 |
| 是否开源 | 是，[Apache-2.0](https://github.com/cline/cline/blob/HEAD/LICENSE) |
| 最适合 | 强控制、本地编辑器工作流 |
| 主要代价 | 要自己设置哪些操作需要批准，每次批准都会打断工作 |
| 官网 | https://docs.cline.bot/ |
| GitHub 仓库 | https://github.com/cline/cline |

## 什么时候选它

- 你想自己决定哪些类型的操作要先批准。
- 你想在编辑器里同时改代码、跑命令、调浏览器。
- 你准备把 MCP 接进来，扩展专用工具能力。

## 什么时候别选

- 你想以后台执行为主。Cline 可以[按计划运行 agent](https://docs.cline.bot/cli/scheduling)，但这类运行会自行批准工具调用。
- 你希望不用设置，它就在每次改动前询问。默认情况见下面的“批准的默认设置”。
- 你要的是面向团队统一管理的云端代理平台。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| File editing | 强 | 在编辑器里动手能力很完整 |
| Terminal execution | 强 | 适合边跑边看输出 |
| Browser use | 强 | 做前端和 UI 调试时很有价值 |
| MCP | 强 | 工具扩展能力是亮点之一 |
| Human approval | 设置后强 | 读取、编辑、命令、浏览器和 MCP 各有开关 |

## 批准的默认设置

2026-12-31 核对，方法是读代码，没有实际运行。扩展 v4.1.30 的[默认设置](https://github.com/cline/cline/blob/v4.1.30/apps/vscode/src/shared/AutoApprovalSettings.ts)会自动批准读取、编辑、浏览器和 MCP 操作，跑命令前才会询问。CLI [默认自动批准所有工具](https://docs.cline.bot/cli/cli-reference)。Cline 的[入门指南](https://docs.cline.bot/usage/ide)仍写着每次改文件、跑命令都要你批准，与代码不一致。交给它真实工作之前，先检查自动批准设置。

## 使用代价

复杂度是 Medium。安装不难，更费心思的是决定哪些操作要等你批准，以及能不能接受被打断。

## 最后一句

Cline 让你按操作类型决定哪里必须由人同意。请自己设置好，不要依赖默认值，也要留意它换了东家。
