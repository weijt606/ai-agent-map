# Claude Duet

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](claude-duet.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/claude-duet.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：Anthropic 独立于 [Claude（Cowork）](claude-cowork.md) 之外的主动型 agent，设计成由它先来找你。它是一个独立应用，围绕 Opus 5.5 设计：每天早上给你简报，每隔几小时查一次你关联的账号，在你的设备关着时也在自己的虚拟机上干活；设计上会在发邮件、付款等重要操作前先问你。它面向专业人士和小企业主，不是用来跑个人杂事的。

## 速读

| 项目 | 结论 |
| --- | --- |
| 厂商 | Anthropic |
| 路线 | 消费级个人 agent |
| 开源 | 否 |
| 形态 | iOS、Android 和 Mac 上的**独立应用**，以及网页版，与主 Claude 应用分开 |
| 状态 | **2026-12-10 结束研究预览，不再需要候补**（[更新日志](https://claude.com/changelog/claude-duet-out-of-research-preview)）。预览始于 2026-10-21 |
| 在哪里干活 | "一台带自己浏览器的虚拟机"，所以"不需要你的电脑或手机开着"。Mac 应用还能读取你允许的文件夹，也能操作你允许的应用（beta，默认关闭） |
| 模型 | 发布时围绕 **Claude Opus 5.5** 设计。2026-12-21 起，聊天和你发起的任务可以[自己选模型和推理强度](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)，能选什么取决于方案（[基准与计费](../comparisons/benchmarks-and-billing.md)） |
| 使用条件 | 含在 **Pro**、**Max**、**Ultra** 和 **Team** 里，和套餐共用用量额度。多数 Team 从 2026-12-17 起开启，除非所有者选择关闭。Enterprise 可以申请非公开测试 |
| 地区 | 153 个国家，按套餐的账单国家算；**不含欧洲经济区、英国和瑞士**（[帮助中心](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)） |
| 最适合 | 专业人士和小企业主，想让 agent 盯着收件箱、日历和业务工具 |
| 主要代价 | 每隔几小时才检查一次，急事可能赶不上；欧洲经济区、英国和瑞士用不了 |
| 官方页面 | https://claude.com/resources/articles/claude-duet |

## 和 Claude（Cowork）有什么不同

[Claude（Cowork）](claude-cowork.md)是 Claude 应用接你交给它的任务。Duet 是一个独立应用，**由它先开口**：早上就你邮件和日历里需要拍板的事给一份简短简报，之后"每隔几小时"查一次你关联的账号，只在有事需要你时才发消息。你可以告诉它想听什么、多久一次。它会沿用你 Claude 账号里的记忆、skills 和已关联应用，所有事放在一条持续的对话里，也可以按工作领域（财务、招聘）分频道。Anthropic 说，从用户那里学到的东西"会决定两者以后怎么配合"。

## 什么时候选它

- 你经营小企业或忙碌的业务，想要一个**盯着**收件箱、日历和业务工具、把要紧的事推给你的东西，而不是等你提问。
- 你的工作都在它能通过 Claude Marketplace 接上的工具里：Gmail、Slack、QuickBooks、Stripe、Gusto、Docusign、HubSpot、Canva、Shopify。
- 你在支持的国家，已经是 Pro、Max、Ultra 或 Team 用户。

## 什么时候不选它

- 你想要一个跑腿的。Anthropic 说个人杂事（"比如订票"）它没那么擅长。它干活时你可以看着它的浏览器，也可以随时接手。
- 你需要实时提醒。它每隔几小时查一次，"紧急的事可能在两次检查之间到来"。
- 你的套餐账单在欧洲经济区、英国或瑞士，或者你用的是免费方案。

## 权限与数据

Duet"会自己阅读、起草、准备工作"，设计上会在发邮件、购物等重要操作前先问你。**它并不总是先问**：你排好的定时任务会自己跑，存草稿之类的小改动也可能不问就做。帮助页说，即使在这些情况下，付款前也设计成要先问你。**交易证券和在账户之间转钱即使批准也不允许**。操作要过 Anthropic 的 auto mode 分类器。凭证处理沿用 Claude Managed Agents 的设计，所以 Duet"从不直接看到你的密码或登录令牌"。一个专门的分类器会拒绝分享最高敏感级别的信息，比如银行卡号和政府证件；健康与财务信息只有在你明确指示时才会发出。购物（Pro、Max、Ultra）走 Stripe 的 Link（六个国家）或 Shop Pay（仅美国）：每笔由你批准，用一次性卡支付。[1Password 登录](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude)目前限美国，需要个人或家庭账户。本地图读到的页面没有写明 Duet 专门的训练条款。

## 结论

一个被设计成有选择地打扰你的 agent，并且写明了哪些操作即使你批准也不做。它 12 月结束了预览，Anthropic 说何时给你发消息的判断还在调。如果你已经在付 Claude 的钱，又不在欧洲经济区、英国和瑞士，可以先拿一个收件箱试；让定时任务自己做什么，要看仔细。

## 来源

- [Introducing Claude Duet（2026-10-21；12-30 重读）](https://claude.com/resources/articles/claude-duet) · [结束研究预览（2026-12-10）](https://claude.com/changelog/claude-duet-out-of-research-preview) · [帮助中心](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Claude 发布说明](https://support.claude.com/en/articles/12138966-release-notes) · [Claude Duet 的 App Store 页面](https://apps.apple.com/us/app/id6803276000)
