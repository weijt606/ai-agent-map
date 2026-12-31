# Gemini Task（原 Spark）

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](gemini-task.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/gemini-task.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Task 是 Gemini 应用的 agent 模式——在 I/O 上以 **Gemini Spark** 之名发布，是跑在 Gemini 3.5 与 [Antigravity](antigravity.md) harness 上的云端 agent——在 Google Workspace、Chrome 和已连接应用之间执行定时任务，并公开列出了它动手前会先请你确认哪些事。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Google |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 形态 | Gemini 移动应用、Mac 版 Gemini 应用和 gemini.google.com 里的 **Chat / Task 切换**；在美国还可以给 Gemini 发短信、把邮件转发到 gemini@google.com（2026-11-17 起） |
| 状态 | **2026-05-19** 以 Spark 之名发布，随后向订阅用户 beta；之后改名为 **Task**（改名日期未公布） |
| 在哪里跑 | 带**远程浏览器和远程电脑**的云端 agent；也能驱动你本地的 Chrome |
| 模型 | I/O 发布时是 Gemini 3.5 加 [Antigravity](antigravity.md) harness；Gemini 4 Argon 于 2026 年 10 月 13 日进入 Pro 和 Ultra 用户的 Gemini 应用。帮助页现在把 Flash 和 Argon 列为 AI Pro、Ultra 的 Task 模型，并说明 Task 模式下可以手动切换（[帮助页](https://support.google.com/gemini/answer/18648722?hl=en)，2026-11-03 核对）。2026-11-11 同一页面列出 AI Ultra 为 **Flash、Argon、Carbon**，AI Pro 为 Flash 和 Argon；Google 说 Gemini 4 Carbon 正向所有 Ultra 订阅用户的 Gemini 应用推送（11 月 10 日）。2026-11-19 该页面列出：无套餐和 AI Plus 为 **Hydrogen**，AI Pro 为 **Hydrogen 或 Neon**，AI Ultra 为 **Hydrogen、Neon 或 Carbon**；Flash 和 Argon 已不再列出。免费的 Task 跑在 Gemini 4 Hydrogen 上（[Google，11 月 17 日](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)）。**2026-12-30 该页面列出：无套餐和 AI Plus 为 Helium，AI Pro 为 Helium 或 Neon，AI Ultra 为 Helium、Neon 或 Carbon**；Hydrogen 已不再列出 |
| 使用条件 | **在 190 多个国家免费**（[Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)，2026-12-14）。11 月 17 日最先在美国、日本、韩国、加拿大、澳大利亚、印度免费（[Google，11 月 17 日](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)）。付费套餐的用量上限更高，AI Pro 和 Ultra 可选模型更多 |
| 前提条件 | 个人 Google 账号（不支持工作或学校账号）、开启"History"（帮助页至少到 2026-11-19 还叫"保留活动记录"/Keep Activity）、加入 Personal Intelligence |
| 地区 | Gemini 应用支持的地区均可，**欧洲经济区、尼日利亚、瑞士和英国除外** |
| 最适合 | 日常已经在用 Gmail、Docs 等 Google Workspace 工具，并需要定时任务的人 |
| 主要代价 | 必须开启 History；欧洲经济区、英国、瑞士和尼日利亚用不了 |
| 官方页面 | https://support.google.com/gemini/answer/17094507 |

**Gemini agent（2026-12-14）。**Google 推出新的 Gemini agent：Gemini 应用里的"Agent"标签页，把随口的问题、进行中的计划和后台跑腿放进"one continuous conversation"（同一段持续的对话）。它在美国、加拿大、澳大利亚和韩国面向符合条件的用户免费推出，"ramping up over the coming days"（未来几天逐步扩大），覆盖 Android、iOS、网页、macOS 和 Windows，"expanding to more countries early next year"（明年初扩展到更多国家）。它每天早上根据收件箱和日历给你一份简报，平时"unless something is worth the nudge"不打扰你；发送消息、完成购买等重要操作前会请你"a quick voice or 1-tap approval"（语音或一键确认）；后台网页任务跑在 Google Cloud Agent Compute Engine 提供的"hardware-isolated virtual machines"（硬件隔离虚拟机）里。单独的聊天会保留，Google 说"Chat and Tasks will come together there too"（Chat 与 Tasks 也会在那里合并），"so Gemini automatically knows what to do from your prompt without you having to flip a toggle"：也就是下面说的 Chat/Task 切换会在聊天里消失，而 Agent 标签页是另一个处理持续跑腿的入口。下面的 Task 信息仍描述 Task 模式（[Google，2026-12-14](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)）。

## 什么时候选它

- 你的生活已经跑在 **Gmail、Docs、Slides 和 Google Workspace 的其他工具**上：Google 把它做成了与这些工具第一方集成。
- 你需要**定时**：任务可以按计划运行，你可以在对话里暂停和恢复某个计划。最多同时运行 15 个任务。
- 你想看着它干活：它会展示计划、进度，以及用到的文件和已连接应用。

## 什么时候不选它

- 你在欧洲经济区、瑞士、英国或尼日利亚，或者用的是工作账号。
- 你不希望活动记录被保留：必须开启 History。Google 还写明部分对话会由人工审阅（[隐私说明](https://support.google.com/gemini/answer/13594961)）；对话是否用于训练模型，另有单独的控制。
- 你想让它无人值守地完成付款或填写支付信息。它的设计就是把这些步骤交还给你。

## 权限与数据

Google 的帮助页面列出了它会先请你确认的事：发送消息、修改你的数据、购物、提交网页表单，以及用 Google 账号登录。遇到密码或支付信息，它会暂停并请你**接管**浏览器。7 月 30 日起，它可以"在你允许的情况下"使用你已登录的账号和保存的密码，先从美国开始。Google 自己的风险说明写得很直白：Gemini 可能把你聊天、已连接应用和 Personal Intelligence 里的信息**分享给它访问的网站**；使用本地 Chrome 时，它能访问你已登录的所有网站。远程浏览器数据和代码执行记录可以在 Task 设置里删除。

## 结论

以 Google 为中心的生活里最稳妥的默认选择——确认清单清楚、计划可见、第一方 Workspace 接入——但对欧洲关闭，而且依赖于要求保留活动记录的设置。

## 来源

- [Tasks in Gemini（Google 帮助）](https://support.google.com/gemini/answer/17094507?hl=en)
- [The next evolution of the Gemini app（Google I/O，2026-05-19）](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [Gemini Spark 更新（2026-07-30）](https://blog.google/innovation-and-ai/products/gemini-app/gemini-spark-updates-july-2026/)
- [Google AI 套餐（美国）](https://gemini.google/us/subscriptions/?hl=en)
