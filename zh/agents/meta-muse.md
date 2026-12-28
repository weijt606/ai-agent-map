# Muse（Meta）

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](meta-muse.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/meta-muse.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Muse 是 Meta 的消费级个人 agent。你在它自己的应用或 WhatsApp 里发消息，它在一台专属云端电脑上替你办事，每次付款前都会先问你。默认设置下 Meta 仍能接触你的数据，对话也会用于训练，除非你手动关闭。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Meta |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 最适合 | 想把预订、购物、账单、邮件等日常杂事交出去，在应用或 WhatsApp 里吩咐一声就行的人 |
| 主要代价 | 默认设置下，Meta 在运营服务需要时能访问你的数据；对话默认用于训练，要自己关闭 |
| 形态 | iPhone 和 Android 应用、Mac 应用、muse.ai 网页、WhatsApp、Apple Watch 和 Wear OS；Meta 的下载页还列出 Windows 应用。Meta 帮助中心说，AI 眼镜上的 Muse 在美国处于测试阶段。**Muse Charm**（2026-12-03，美国）是专为 Muse 做的小设备 |
| 状态 | **2026-09-08** 在美国发布，之后开放加拿大、日本（10 月 23 日）、新加坡（10 月 27 日）、澳大利亚（11 月 17 日）、英国（11 月 24 日）、欧盟（12 月 7 日）和印度（12 月 16 日，先上 iPhone）。Meta 的商业页面还列出瑞士、挪威、冰岛、韩国、台湾、香港、新西兰、巴西、墨西哥和几个海湾国家。须年满 18 岁。Meta 的订阅帮助页仍写着“正在小范围测试” |
| 在哪里跑 | **Muse Secure VM**：每人一台带独立浏览器的专属云端电脑。经你允许，也能操作你的 Mac，前提是 Mac 开着、应用也开着 |
| 模型 | **Muse Spark**，以及“用前沿模型 Muse Wonder 训练的专用模型”（Meta，2026-12-18） |
| 使用条件 | 免费（有用量限制）；据 Meta 帮助中心，付费套餐叫 **Power** 和 **Maximum** |
| 官方页面 | https://muse.ai/ |

别和这几样混淆：Meta 的聊天助手 Meta AI；Meta 的 Muse *模型*（Muse Spark、Muse Wonder），本地图在[成本与 benchmark](../comparisons/benchmarks-and-billing.md) 里跟踪；以及 Meta 的编码 agent Muse Code。

## 什么时候选它

- 你想要一个办**生活杂事**的 agent，比如填表、预订、账单和购物，而且更愿意像跟人聊天一样发消息，包括在 WhatsApp 里。
- 你希望购物时不交出自己的卡。结账走 **Link by Stripe**，生成一次性卡号；Meta 说每次购买都要你批准。
- 你有重复要做的事：它能按计划执行，也能对事件作出反应，还能交回文档、PDF 和网页。
- 你希望厂商公开了 agent 是怎么被约束的，而不只是它能做什么。

## 什么时候不选它

- 你既要 Meta 看不到你的数据，又要全部功能。默认设置下，Meta 在“支持、保护或运营服务所必需时”可以访问数据。Meta 帮助中心现在介绍了可以切换的 **Muse Confidential VM**，但它不支持语音、打电话以及生成图片和视频。Meta 的其他页面仍说它尚未推出，请以你应用里的选项为准。
- 你不想花心思管数据设置。训练默认开启；新用户的 **Interests** 也默认开启，会把根据你的 Muse 对话整理出的摘要提供给 Instagram 和 Facebook。
- 你要自己选模型，或者自己部署 agent。
- 你未满 18 岁，或者所在国家还没有开放。

## 权限与数据

- **操作权限。** 在 agent 自己的电脑之外有一个 **Sentinel**，agent 无法绕过，它是“连接器动作和网络出口的唯一权限决定方”。agent 看不到你的真实凭证。授权可以是一次性、限本次会话或任务、限时，也可以永久。
- **训练。** Meta 说可以在 Muse 设置里用一个开关退出，也说不会用包含你私人消息（例如邮件或 Instagram 私信）的互动来训练。
- **广告。** Meta 说 2027-03-31 之前不会用 Interests 做广告个性化。
- **记忆。** 你可以查看、修改和删除它记住的内容，也可以直接叫它忘掉。
- **登录信息。** 1Password 已支持 iPhone、Android 和网页，限个人和家庭账户。Shop Pay 结账在英国已可用，Meta 的美国发布文章仍写着“即将推出”。
- **安全。** 漏洞奖励最高 30 万美元，提示词注入类的上限更低。

## 结论

它是开放地区最多的个人 agent 之一，付款有实在的把关，约束设计也公开。代价是要信任 Meta：不想参与的话，先关掉训练和 Interests；连接敏感账号之前，先看看有没有 Confidential VM 选项。

## 来源

2026-12-28 核对。帮助中心的页面是通过搜索摘录读到的，没有读到全文。

- [Introducing Muse（Meta，2026-09-08）](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [安全设计说明](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) · [How we designed Muse](https://muse.ai/blog/how-we-designed-muse) · [隐私政策](https://muse.ai/privacy)
- 开放地区：[日本](https://about.fb.com/ja/news/2026/10/muse-personal-ai-agent-launches-in-japan/) · [澳大利亚](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/) · [加拿大](https://about.fb.com/news/2026/11/meta-welcomes-loblaw-as-first-canadian-retail-partner-to-muse/) · [英国](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) · [欧盟](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) · [印度](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/) · [更完整的名单（Meta for Business）](https://business.meta.com/news/more-ways-to-grow-your-small-business-with-muse/)
- 数据与控制：[你始终掌握控制权（Meta，2026-11-24）](https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/) · [Interests](https://muse.ai/blog/muse-interests-connector) · [Confidential VM（帮助中心）](https://www.meta.com/help/superintelligence/947796291517569/) · [操作你的 Mac（帮助中心）](https://www.meta.com/help/superintelligence/1126304576638594/)
- [含当前模型说法的年度回顾（Meta，2026-12-18）](https://about.fb.com/news/2026/12/meta-2026-highlights-ai-glasses-data-centers-muse-youth-well-being/) · [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) · [Muse 订阅（帮助中心）](https://www.meta.com/help/subscriptions/1021145227643680/) · [1Password 设置](https://support.1password.com/1password-muse/)
