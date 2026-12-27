# Automagik Genie

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](froge-code.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/froge-code.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Automagik Genie 是一组 skill 加一个小型 CLI，在 Claude Code 或 Codex 里把一个任务从规划、写代码、独立评审一路做到 PR，合并由你来做。

> **本页在 2026-12-27 之前叫 “Froge Code”。** 没有查到叫这个名字的产品。旧页面还把 Genie 和 Automagik Forge 混在一起；后者是另一个任务板产品，[仓库已归档](https://github.com/automagik-si/forge)（最后更新在 2025 年 12 月，2026 年 10 月归档）。现在本页只介绍 Genie。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Automagik（`automagik-si`） |
| 路线 | review-first 自动化 |
| 是否开源 | 是（Apache-2.0） |
| 在哪里用 | Claude Code（`/wish`）、Codex（`$wish`），其他 agent 直接叫名字 |
| 最适合 | 值得先规划、再让第二个 agent 评审的改动 |
| 主要代价 | 每次改动都要多花步骤、时间和 token |
| 官网 | https://docs.automagik.si/genie |
| GitHub 仓库 | https://github.com/automagik-si/genie |

## 什么时候选它

- 你想让每个任务在单独的 worktree 里完成，用仓库自己的测试检查，再由没写这段代码的 agent 评审。
- 你想把计划和评审结论以 markdown 形式留在仓库里。
- 你想把合并留给人来做。

## 什么时候别选

- 改动很小、很明显。
- 项目测试薄弱，或者除了 `main` 没有集成分支。
- 你用的是 Intel Mac。Windows 只能通过 WSL 使用，而且项目方没有测试过。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 编排 | 强 | 构思、规划、编写、评审是分开的步骤 |
| 代码执行 | 强 | 每个任务在自己的 worktree 里运行 |
| 人工把关 | 很强 | 只开 PR，不合并 |
| 任务视图 | 中 | `genie board` 从本地数据库显示任务状态 |
| 模型 | 没有自己的模型 | 用的是所在 agent 的模型 |

## 使用代价

复杂度是 Medium。以前用来拦截危险操作（例如直接推送到 main）的 hook [已经移除](https://docs.automagik.si/genie/commands-and-hooks-genie-removed)，所以请在 GitHub 上给主分支加保护。

**不要从 npm 安装。** 2026 年 4 月，攻击者[发布了几个会窃取凭据的 npm 版本](https://github.com/automagik-si/genie/blob/main/SECURITY.md)，现已下架，项目也不再通过 npm 分发。请用文档里的安装方式。

## 最后一句

想让现有的 coding agent 按固定的“规划加评审”流程干活，可以选 Genie。小改动直接用 agent 就行。

## 来源

- [Genie README](https://github.com/automagik-si/genie) · [Genie 是什么](https://docs.automagik.si/genie/what-genie-is) · [安装](https://docs.automagik.si/genie/install-genie) · [安全记录](https://github.com/automagik-si/genie/blob/main/SECURITY.md)
