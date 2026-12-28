# Instinct

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](instinct.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/instinct.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Instinct 是一个发消息或打电话就能用的消费级个人 agent，替你预订、下单、付账单、改行程，并称购买前会先问你。你的信息默认会用于训练，要自己退出；它的条款也不保证确认步骤能拦住每一次出错。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Spear Street Technology, Inc.（旧金山）。独立公司，不属于 Meta |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 最适合 | 想在常用的聊天软件里发条消息或打个电话，就把跑腿、预订和出行交出去的人 |
| 主要代价 | 你的信息默认用于训练，要自己退出；条款要求你自己检查它的每一个操作 |
| 形态 | iMessage、RCS（先在美国推出，*媒体*）、Telegram、Signal 和电话；iPhone 应用（2026-12-16 首次发布，需要 iOS 17）和 Android 应用 |
| WhatsApp | 官网首页的提示说，现在只在英国、欧洲经济区、以色列、土耳其和巴西可用。Meta 的新限制定于 2026-12-14 生效（*媒体*） |
| 状态 | 截至 2026-12-11 仍需邀请（*媒体*）。我们没有找到全面开放的公告，注册时请以官方页面为准 |
| 地区 | iPhone 应用已在美国、英国、加拿大、印度、日本、澳大利亚等地的 App Store 上架。2026-12-28 查询时，中国大陆区和我们查的八个欧盟国家区（包括德国、法国）没有找到 |
| 在哪里跑 | 厂商说它“能像你一样使用手机和电脑办事”，没有说明这台电脑在哪里 |
| 模型 | 没有公布。条款提到会用第三方大语言模型 |
| 使用条件 | 条款写明“目前免费提供”，同时保留以后收费的权利 |
| 商业模式 | CEO 对彭博社表示，公司已开始与商业伙伴签订分成协议（*媒体*，MacRumors，2026-12-11） |
| 官方页面 | https://instinct.com/ |

别和 [Muse](meta-muse.md) 混淆，那是 Meta 的个人 agent，两者是直接的竞争对手。另有一些同名应用与它无关。

## 什么时候选它

- 你想在聊天里把杂事交出去，比如订餐厅、买火车票、买菜、付账单，或者航班晚点时改接送时间。
- 你不想再多装一个应用。它能在 iMessage、RCS、Telegram 和 Signal 里用，也可以打电话。
- 你想和同样在用它的人一起安排事情。**Trusted Network** 让你的助手和亲友的助手互相协调。

## 什么时候不选它

- 你要知道是哪个模型在处理数据，要自己选模型，或者要自己部署。
- 你打算接入工作账号或他人的机密资料。我们在它的隐私政策和条款里没有找到任何安全认证。
- 你主要用 WhatsApp，又不在英国、欧洲经济区、以色列、土耳其或巴西。
- 你需要“每个操作都先经你批准”的明确承诺。见下一节。

## 权限与数据

- **操作权限。** App Store 页面说它“在执行敏感操作或完成购买前总会先问你”。通用条款的说法更谨慎：Instinct“可能会采用保护措施、确认要求或其他控制”，但“不声明或保证这些措施能防止意外或错误的操作”。针对印度用户，条款写明只有在你明确确认后才会完成购买。条款还要求你对所有操作保持“切实的人工监督”，并称它代你接受的第三方条款对你有约束力，视同你直接订立。是否有效，可能取决于你所在地的法律。
- **训练。** 默认开启，可以在网页版设置里退出。退出只对之后的使用生效；被标记去做安全审查的信息仍可能用于训练。
- **不用于训练的部分。** 隐私政策说，你存在 **Vault** 里的内容（登录信息和银行卡）以及从 Google Workspace 收到的数据不用于训练。
- **断开账号。** 隐私政策说，断开 Google 会删除你在 Instinct 的全部账号数据并重置账号，要先下载备份；断开其他多数服务时，已经收集的数据会保留。
- **记忆与提醒。** 隐私政策说它会记住过往的上下文，用来协助处理请求。我们没有找到逐条查看或修改记忆的说明。iPhone 应用有按地点触发的提醒。
- **位置。** 如果你允许，它会在后台收集精确位置，应用关闭时也会。
- **删除。** 可以在设置里删除数据或账号。隐私政策说删除账号最长可能需要 90 天，还列出了部分数据会保留更久的情况，例如法律义务和防欺诈。
- **出售。** 隐私政策的美国部分说，按美国各州隐私法的定义，它不出售个人信息，也不用于定向广告。它仍可能给你发营销信息，可以退订。

## 报道过的问题

- **2026 年 8 月**（*媒体*）：据 TechCrunch 报道，Instinct 当时还在非公开测试，有用户称它没有先问就发出了一封邮件，另一位称断开 Google 之后它仍在总结收件箱。报道还说，一位测试者给它发了带指令的邮件，认为它很容易被钓鱼。我们没有核实这些说法。据 TechCrunch，公司在报道发布前没有回应询问，之后对《华尔街日报》表示正在认真对待这些安全担忧。现行隐私政策写明，断开 Google 会删除你在 Instinct 的账号数据。
- **2026 年 9 月**（*媒体*）：TechCrunch 报道，有用户抱怨收到了自己没要的商品推荐。公司介绍说，这项名为 Instinct Selections 的功能由真人挑选推荐内容，没有说明是否从中获利。

## 结论

如果你想在常用的聊天软件里把杂事交出去，可以考虑它。如果介意训练，先退出；账号一个一个接；办完的事自己核对，不要只靠确认步骤。

## 来源

2026-12-28 核对。我们读了它的公开页面，没有实测产品。

- [官网](https://instinct.com/) · [服务条款（2026-11-17 修订）](https://instinct.com/terms) · [隐私政策（2026-12-23 修订）](https://instinct.com/privacy-policy) · [App Store 页面](https://apps.apple.com/us/app/instinct-personal-assistant/id6759595676) · [Google Play 页面](https://play.google.com/store/apps/details?id=co.instinct.mobile)
- 媒体：[WhatsApp 下线与 Android 应用（TechCrunch，2026-12-10）](https://techcrunch.com/2026/12/10/ai-agent-instinct-rolls-out-its-own-app-ahead-of-whatsapp-removal/) · [仍需邀请（MacRumors，2026-12-11）](https://www.macrumors.com/2026/12/11/ai-assistant-instinct-expand-imessage-own-app) · [隐私与安全担忧（TechCrunch，2026-08-24）](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/) · [商品推荐（TechCrunch，2026-09-30）](https://techcrunch.com/2026/09/30/instincts-new-product-recommendations-are-giving-some-users-the-ick/)
