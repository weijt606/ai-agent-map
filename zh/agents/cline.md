# Cline

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](cline.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/cline.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Cline 适合那种想让 agent 很能干，但又不想把控制权完全交出去的人。

> **已被 Replit 收购（2026-12-16）：** Replit 宣布收购 Cline，团队全员加入 Replit。Cline 说代码继续以 Apache 2.0 开源。Cline 账号当天停止新注册，订阅不再续费，Cline 额度和 ClinePass 只能用到 **2027 年 1 月 15 日**。公告没提到用自己的 provider key 跑 Cline 会有变化。来源：[Replit](https://replit.com/news/replit-acquires-cline)、[Cline](https://cline.bot/announcement)。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Cline（2026-12-16 起归 Replit） |
| 路线 | approval-first 编辑器内 coding agent |
| 是否开源 | 是 |
| 最适合 | 强控制、本地编辑器工作流 |
| 主要代价 | 高频审批会带来摩擦 |
| 官网 | https://docs.cline.bot/ |
| GitHub 仓库 | https://github.com/cline/cline |

## 什么时候选它

- 你希望每一步关键动作都先看一眼再放行。
- 你想在编辑器里同时改代码、跑命令、调浏览器。
- 你准备把 MCP 接进来，扩展专用工具能力。

## 什么时候别选

- 你想把任务完全后台化，自己尽量少参与。
- 你不接受审批打断工作节奏。
- 你要的是面向团队统一管理的云端代理平台。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| File editing | 强 | 在编辑器里动手能力很完整 |
| Terminal execution | 强 | 适合边跑边看输出 |
| Browser use | 强 | 做前端和 UI 调试时很有价值 |
| MCP | 强 | 工具扩展能力是亮点之一 |
| Human approval | 很强 | 它最核心的差异化就在这里 |

## 使用代价

复杂度是 Medium。装上不难，真正的成本是你愿不愿意接受“强能力 + 强审批”这种操作节奏。

## 最后一句

Cline 不是在追求完全自治，它是在追求“agent 很强，但人始终握着方向盘”。