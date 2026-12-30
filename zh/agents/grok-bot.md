# Grok Bot

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](grok-bot.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/grok-bot.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Grok Bot 是 SpaceX 的一组常驻 agent——好几个有名字的 Bot 共用一台云端电脑，登录你的工具，各自保留记忆，并按计划重跑保存下来的技能——包含在 X Subscription 里，运行在 Grok Build（原 Cursor）的基础设施上。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | SpaceX，品牌名 SpaceXSI（之前叫 xAI） |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 形态 | 桌面应用（macOS、Windows、Linux）、移动应用（iPhone、iPad、Apple Watch、Android）；也能在 Slack 里用，在 Microsoft Teams 里要通过共享的 Team Bot；可在 X 上 `@bot`，但尚未覆盖所有地区 |
| 状态 | **2026-08-11** 起 beta；9 月 3 日推出企业版 |
| 在哪里跑 | **你所有的 Bot 共用一台云端电脑**（文件、浏览器会话、应用登录都共享），**在 Grok Build（原 Cursor）的云上**，位于**美国**。只有你允许，Bot 才会在你自己的电脑上运行命令 |
| 模型 | 不由你选——"Grok Bot manages model selection"，没有模型选择器；每个请求发往"a first-party SpaceXSI model or a third-party model"（安全页，2026-11-11 核对；原先写的是 Cursor 负责模型选择） |
| 使用条件 | 2026-10-12 起包含在 X Subscription 的 **Premium、Super、Ultra**，Plus 不含 |
| 最适合 | 需要几个各管一摊、能在群聊里协作的常驻 agent |
| 主要代价 | 看不到也选不了模型，而且不是每个副作用都会被审查 |
| 官方页面 | https://x.ai/news/introducing-grok-bot |

## 为什么收录

它是按"把 agent 当同事"来设计的：多个有名字的 Bot 共用一台电脑，互相发消息，在群聊里协作，并能把任务的负责权交给彼此。它的电脑和 [Grok Build 桌面版（原 Cursor）](cursor.md)跑在同一套云上，后者在本地图另有档案。

## 什么时候选它

- 你想要**几个各管一摊的常驻 agent**（外联、营销活动、运营），而不是一个助手，并希望它们在共享聊天里协作。
- 工作跨越没有 API 的工具：有连接器就用连接器，没有就用浏览器；你可以**带它走一遍流程**，它会存成技能并按计划重跑。
- 你已经在付 SuperGrok、Grok Build（原 Cursor）或 X Premium，希望 agent 跟它们共用一张账单、一个用量池。

## 什么时候不选它

- 你需要知道或选择模型。模型组合由厂商决定，并且"会随时间变化"。
- 你需要数据在美国以外，或者不经销售就拿到书面的数据驻留承诺。
- 你希望每一个副作用都被审查。按厂商自己的文档，它的"Auto Review"模型会检查有风险的动作，但不会审查每一个副作用。

## 权限与数据

个人 Bot 以登录成员的身份行事，除了一个邮箱地址，没有自己的账号（[安全页](https://docs.grok.com/grok-bot/security.md)）。共享的 Team Bot 是例外，还能用所有者或管理者添加的连接器和密钥。需要审批的动作会展示拟执行的操作及其输入，你可以选 **Allow once**（允许一次）、**Always allow**（保存为匹配规则）或 **Deny**（拒绝）。训练方面："开启 Privacy Mode 时，客户数据不会用于训练"——这个承诺绑定在 Privacy Mode 上，不是无条件的。

## 结论

一个按"团队"搭起来的个人 agent——好几个 Bot、一台真实的共享电脑、定时技能——但你看不到也选不了干活的是哪个模型。看中委派的广度就选它；把真实账号交给它之前，先打开 Privacy Mode、收紧审批。

## 来源

- [Introducing Grok Bot（2026-08-11）](https://x.ai/news/introducing-grok-bot) · [Grok Bot for Enterprise（2026-09-03）](https://x.ai/news/grok-bot-for-enterprise) · [Introducing The X Subscription（2026-10-12）](https://x.ai/news/x-subscription)
- [Grok Bot 概览](https://docs.x.ai/grok-bot/overview) · [审批、安全与隐私](https://docs.x.ai/grok-bot/security) · [X Subscription 里的 Grok Bot](https://docs.x.ai/x-subscription/grok-bot)
