# 用 agent 做营销与增长

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](marketing-and-growth.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../use-cases/marketing-and-growth.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**先让 agent 做检查和草稿，再考虑让它动账户**。

这篇按要做的事，挑了 agent、应用、skill 和官方连接，覆盖 GTM（把产品推向市场）里 agent 能帮上忙的一部分工作。核对日期：2027-01-02。

## 先分清四种东西

| 类型 | 是什么 | 你要准备什么 |
| --- | --- | --- |
| Agent | 自己就能接任务、一步步完成 | 厂商账号，多半还要有对应的平台 |
| 应用 | 一个独立软件，做固定的事，不是 agent | 自己部署，或注册账号 |
| Skill | 教 agent 怎么做事的说明，有的带脚本 | 先有一个 agent，比如 [Claude Code](../agents/claude-code.md) |
| 官方连接 | 让你的 agent 读写某个平台 | 先有一个 agent，再授权账户 |

## 从你的问题开始

| 你的情况 | 先看 |
| --- | --- |
| 刚起步，不知道先做什么 | Marketing Skills；做开发者工具或 AI 产品的，看 GTM Cofounder |
| 想让网站被搜到 | Claude SEO |
| 想知道 AI 会不会提到你 | Elmo |
| 想知道网页是否容易被 AI 引用 | GEO-SEO Claude |
| 营销团队要一起写内容 | Jasper |
| 做中文自媒体 | 自媒体内容工作流 |
| 广告费花得不明白 | 只投 Google 看 Ask Advisor，投多个平台看 Claude Ads |
| 已经用 HubSpot 管客户 | HubSpot Prospecting agent |

## SEO 与 AI 搜索

| 名称和类型 | 能帮你做什么 | 先知道 |
| --- | --- | --- |
| [Claude SEO](https://github.com/AgriciDaniel/claude-seo)<br>Skill（[MIT](https://github.com/AgriciDaniel/claude-seo/blob/HEAD/LICENSE)） | 给一个网址，检查全站 SEO，按重要程度列出要改的地方，也看 AI 搜索 | 为 Claude Code 开发，Codex 支持有限，且未经测试。和数据商 DataForSEO 有付费合作，不接也能用 |
| [GEO-SEO Claude](https://github.com/zubair-trabzada/geo-seo-claude)<br>Skill（[MIT](https://github.com/zubair-trabzada/geo-seo-claude/blob/HEAD/LICENSE)） | 估计 ChatGPT、Perplexity 等 AI 搜索是否容易引用你的网站，不记录它们的真实回答 | 需要 Claude Code。README 里的市场数字大多没写出处。它的打分不代表真实排名 |
| [Elmo](https://github.com/elmohq/elmo)<br>应用（[MIT](https://github.com/elmohq/elmo/blob/HEAD/LICENSE.md)） | 长期记录 AI 回答里有没有提到你的品牌 | 可以自己用 Docker 部署，也可以用开发方的付费云服务。推荐的自部署配置需要两家外部服务的密钥，其中一家靠抓取 AI 应用获取回答。README 里有赞助商，还有一个疑似推荐链接 |

## 内容与社媒

| 名称和类型 | 能帮你做什么 | 先知道 |
| --- | --- | --- |
| [Jasper](https://www.jasper.ai/agents)<br>Agent（闭源） | 给营销团队用的一组 agent，覆盖内容、活动执行和调研，可以按品牌规范写 | 要 Jasper 账号。审批环节可以自己设置，发布前记得加上人工批准 |
| [Claude Blog](https://github.com/AgriciDaniel/claude-blog)<br>Skill（[MIT](https://github.com/AgriciDaniel/claude-blog/blob/HEAD/LICENSE)） | 查资料、写博客，对照引用来源核对说法，不达标就不交稿 | 面向 Claude Code。生成图片和语音要用付费接口。和 DataForSEO 有付费合作。发布前仍要自己核对事实 |
| [自媒体内容工作流](https://github.com/yanhua1010/self-media-content-workflow)<br>Skill（[MIT](https://github.com/yanhua1010/self-media-content-workflow/blob/HEAD/LICENSE)） | 中文自媒体全流程：选题、写稿、配图和发布，覆盖小红书、公众号、抖音等平台 | 默认只出草稿，发布前要你确认。作者写明限流、封号等风险自担。README 里有推荐链接 |

## 广告

| 名称和类型 | 能帮你做什么 | 先知道 |
| --- | --- | --- |
| [Ask Advisor](https://support.google.com/google-ads/answer/16574983)<br>Agent（闭源） | Google Ads 里的助手：找出问题、解释效果变化，批准后可以直接改 | 测试版，只对符合条件的账户开放，经理账户（MCC）不能用。它由卖广告的平台提供，涉及加预算的建议要自己判断 |
| [Meta Ads MCP](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview)<br>官方连接（闭源） | 让 Claude Code、ChatGPT 等 agent 读取 Meta 广告数据，也能创建和修改广告 | 它不是 agent，要接到你自己的 agent 上。[权限](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started)分读取和管理两级。先只给 `ads_read`，不给 `ads_management` |
| [Paid Ads (Claude Ads)](https://github.com/AgriciDaniel/claude-ads)<br>Skill（[MIT](https://github.com/AgriciDaniel/claude-ads/blob/HEAD/LICENSE)） | 读广告账户导出的数据，找出浪费和问题，支持 12 个平台 | Google 和 Meta 检查得最深入。README 说默认只读，改账户前要你批准。可以先用导出文件试，不必连账户 |

## 应用商店

| 名称和类型 | 能帮你做什么 | 先知道 |
| --- | --- | --- |
| [ASO Skills](https://github.com/appeeky/aso-skills)<br>Skill（[MIT](https://github.com/appeeky/aso-skills/blob/HEAD/LICENSE)） | App Store 和 Google Play 的关键词、标题描述、竞品和评论分析 | 一般建议不连接也能用。实时数据和部分 skill 需要开发方 Appeeky 的账号，实时数据会消耗额度 |

## 定位、客户与销售

| 名称和类型 | 能帮你做什么 | 先知道 |
| --- | --- | --- |
| [HubSpot Prospecting agent](https://www.hubspot.com/products/sales/ai-prospecting-agent)<br>Agent（闭源） | 在 HubSpot 里研究客户、找联系人、起草联系邮件 | 适合已经在用 HubSpot 的团队，会消耗 HubSpot Credits。可以先审再发，也能改成不经审核直接发送；我们建议保留审核 |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills)<br>Skill（[MIT](https://github.com/coreyhaines31/marketingskills/blob/HEAD/LICENSE)） | 综合营销工具箱：文案、转化、SEO、数据分析和广告 | README 里有付费合作伙伴，推荐的工具可以自己换 |
| [Aaron Marketing Skills](https://github.com/aaron-he-zhu/aaron-marketing-skills)<br>Skill（[Apache-2.0](https://github.com/aaron-he-zhu/aaron-marketing-skills/blob/HEAD/LICENSE)） | 分 7 个方向、按阶段做营销，适合想要完整流程的团队 | 有 120 个 skill，先选一个方向。没连工具时要自己粘贴数据 |
| [GTM Cofounder](https://github.com/AIDevGTM/gtm-cofounder)<br>Skill（[MIT](https://github.com/AIDevGTM/gtm-cofounder/blob/HEAD/LICENSE)） | 帮开发者工具或 AI 产品的创始人想清楚卖给谁、怎么拿下第一批客户 | 给的是判断框架和计划，执行还是靠你。作者也提供收费的 GTM 服务 |
| [GTM Cheat Codes](https://github.com/zapier/gtm-cheat-codes)<br>Skill（[MIT](https://github.com/zapier/gtm-cheat-codes/blob/HEAD/LICENSE)） | Zapier 团队公开的做法：活动策划、客户优先级和线索跟进 | 配合 Zapier 自家服务才最好用，需要账号。主分支最近一次更新是 2026 年 6 月 |

## 连接账户、发邮件之前

- **权限给最小**：先用导出的数据试。能只读就只读，改预算和发布都由你确认。
- **陌生邮件有法律限制**：很多地方要先征得同意。在德国，用电子邮件做广告通常要对方事先明确同意，发给企业也一样，对已有客户有一个范围很窄的例外（[德国反不正当竞争法第 7 条，德文](https://www.gesetze-im-internet.de/uwg_2004/__7.html)）。
- **客户名单是个人信息**：姓名和工作邮箱也算。涉及欧盟的人时，收集和使用通常要符合 GDPR。
- **遵守平台规则**：自动发帖和抓取内容可能违反平台条款，账号可能被限制。
- **别信保证**：没有工具能保证排名、流量或被 AI 引用。

以上是一般提醒，不是法律意见。

## 怎么选出来的

- 这是编辑挑选，不是完整名单，也不是排名，没有收费推荐。
- 内容来自官方页面、仓库说明和许可证，我们没有逐个试用，也没有做安全审计。厂商对自家产品的说法，只代表厂商自己。
- 我们没有收录以群发陌生邮件为主的项目。有些 skill 要配合开发方自己的服务才好用，表里会写明。
- Claude SEO、Claude Blog 和 Claude Ads 出自同一位开发者。有几项主要为 Claude Code 开发，用其他 agent 的话，先确认是否支持。
- 名称和商标属于各自的权利人，本项目和它们没有隶属关系。
