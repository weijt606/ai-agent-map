# ChatGPT dots

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](chatgpt-dots.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/chatgpt-dots.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：dot 是 OpenAI 放在 ChatGPT 里的常驻 agent——每人一个，由 GPT-6 Astra 驱动，有自己的云端电脑和浏览器——它负责一件持续的事，自己决定什么时候跟进，在 ChatGPT、Slack、邮件或电话里找你，并把具体活儿交给 ChatGPT Work 或 [Codex](codex.md)。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenAI |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 形态 | ChatGPT 移动应用、桌面应用和桌面浏览器；也能通过 **Slack、邮件和语音通话**找到它，还有 Apple Watch；**短信**入口（iMessage 或 Android 的 RCS）向美国、加拿大和墨西哥的 Pro 用户测试。OpenAI 的 dots 页面已不再列出 Microsoft Teams（2026-12-30 核对） |
| 状态 | **2026-09-29** DevDay 发布；"逐步向符合条件的账号推出" |
| 在哪里跑 | 自己的云端电脑和浏览器；也能使用你自己的电脑（可连接多台），需在线并开着 ChatGPT 应用 |
| 模型 | **GPT-6 Astra**——OpenAI 的天花板模型（[profile](gpt-6-astra.md)）；OpenAI 的 dots 页面现在把 **GPT-6.1 Terra** 也列进"the family of frontier models that power dots"（2026-11-11 核对，未注明日期） |
| 使用条件 | **Pro** 和 **Plus**（2026-12-02 起逐步开放），须满 18 岁；**Business** Standard 与 Premium；符合条件的 Enterprise、Edu、Healthcare 工作区 |
| 地区 | ChatGPT 支持的地区，2026-12-02 起**包括欧洲经济区、英国和瑞士**（[发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）。Enterprise、Edu、Healthcare 能不能用取决于工作区；文档写的是 2026-11-18 起默认开启，除非工作区退出。数据或推理驻留在阿联酋的工作区不可用 |
| 最适合 | 需要长期跟进的事，并在 ChatGPT、Slack、邮件和电话里随时接上 |
| 主要代价 | 它会用到你的 ChatGPT 记忆和所有已启用的插件；个人方案下，不关掉相应设置，它的工作内容可能被用于训练 |
| 官方页面 | https://learn.chatgpt.com/docs/dots |

## 它和 ChatGPT 其他部分的区别

OpenAI 自己划了线：**Chat** 回答问题，**ChatGPT Work** 接一个委派任务（立即或定时），**Codex** 写软件，而**你的 dot** 长期盯着一件事，随情况变化想清下一步，并在对话之间主动跟进。dot 可以发起 Work 或 Codex 任务，用后台 agent 并行干活，还能稍后自己醒来——"不必为每次跟进都设固定日程"。

## 什么时候选它

- 你手上是一件**持续的责任**（一场活动、一个项目、一次续约），而不是一次性任务，你需要有个东西注意到变化、把需要拍板的事带给你。
- 你常驻 Slack：不管在哪儿跟它说话，都是同一个 dot、同一份记忆。
- 你已经在付 Plus 或 Pro，想让天花板模型来驱动你的 agent。

## 什么时候不选它

- 你用的是 Free 或 Go 方案，开放范围里没有这两档。
- 你想要一个范围很窄的工具。dot 会用到你的 ChatGPT 记忆、它自己的私人笔记和所有已启用的插件；这种广度正是这个产品本身。

## 权限与数据

在某个动作影响你的账号或对外分享信息之前，自动审查会决定 dot 是可以继续、需要你批准，还是必须把这一步交还给你；你的指令和自定义规则可以再加限制，但"指令和自定义规则都不能覆盖内置的安全要求"。登录通过私密的登录表单完成，不经过对话，你也可以随时 **Take over**（接管）它的云端浏览器。它的后台调研是只读的；后续动作需要相应权限。个人方案下，“Improve the model for everyone”这个设置决定 dot 的对话和工作内容能不能用于训练；Business、Enterprise、Edu 的数据默认不用于训练（[隐私 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)）。dot 可以有自己的邮箱地址（Pro 和 Business 自 2026-12-08，Plus 自 12-15 逐步开放）。在这几个方案上，它能用这个地址给别人写信；发什么、发给谁你批准过之后，这封邮件可以不再问就发。收信人可以回复，但只有你能给它下指令。

## 结论

三大助手的 agent 里野心最大的一个——天花板模型、自己的电脑、多渠道。12 月起 Plus 也能用，欧洲也开放了。如果你已经在用 Plus、Pro 或 Business，它是第一个该评估的；交给它真正的工作之前，先看一眼训练设置。

## 来源

- [Meet dots（ChatGPT 文档）](https://learn.chatgpt.com/docs/dots) · [DevDay 2026（2026-09-29）](https://learn.chatgpt.com/docs/whats-new/devday-2026) · [ChatGPT 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) · [Dots 隐私与安全 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
