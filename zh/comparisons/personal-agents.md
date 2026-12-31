# 消费级个人 agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](personal-agents.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/personal-agents.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这一页收的是你把日常交出去的那类 agent——跑腿、收件箱、预订、文档、你的手机——它们以消费级产品的形式出售，而不是你自己运行的软件。它们都不开源（其中一个有开源的兄弟项目）。本页做收录，按事实和控制力而不是热度来比较，并记录它们的变化。

> **最近复核：** 2026-12-30（读不到的页面见下方记录）· 下面每条事实都来自厂商自己的页面、帮助中心或应用商店页面，标注 *媒体* 的除外。格子里写 **?** 表示厂商没有一手文档说明——不代表产品没有这个能力。

## 哪个适合你

**没有对所有人都最好的个人 agent，要看你想交出去什么，以及你能接受谁看到数据**。先查地区：比如 Gemini Task 和 Claude Duet 在欧洲经济区、英国和瑞士都不能用。

| 你的情况 | 先看 | 理由 | 代价 | 也可以比较 |
| --- | --- | --- | --- | --- |
| 预订、账单、购物等杂事 | [Muse](../agents/meta-muse.md) | 在自己的云端电脑上填表、预订、购物；Meta 称每次购买都需要你批准 | 默认用对话训练；在多数地区，对有其他 Meta 账号资料的新用户，还默认把兴趣摘要传给 Instagram 和 Facebook；Meta 在运行服务需要时可以接触你的数据 | [Instinct](../agents/instinct.md)（最近一次报道时仍需邀请，*媒体*）、[Gemini Task](../agents/gemini-task.md) |
| 连续几周跟进一件事 | [ChatGPT dots](../agents/chatgpt-dots.md) | OpenAI 的说法是，它会留意变化，把要决定的事带给你 | Free 和 Go 不能用；会用到你的 ChatGPT 记忆和你启用的每个插件；个人方案的内容可能用于训练，除非你关闭 | [Claude Duet](../agents/claude-duet.md)（付费方案；欧洲经济区、英国、瑞士不能用） |
| 要多个分工不同的助手 | [Grok Bot](../agents/grok-bot.md) | 多个 Bot 可以互相发消息、交接任务 | 以测试版推出；需要 The X Subscription 的 Premium 及以上方案，或部分旧方案；不能选模型，云端电脑在美国；只有打开 Privacy Mode 才排除用你的数据训练 | [Cue](../agents/manus-cue.md)（需邀请） |
| 提问和交办办公任务用同一个应用 | [Claude（Cowork）](../agents/claude-cowork.md) | 在云端会话里跑的任务，合上电脑后可以继续 | 只有付费方案能用；要用到你的文件或屏幕的任务，电脑得开着，而且操作屏幕时没有沙箱；你允许时，对话会用于训练 | [ChatGPT dots](../agents/chatgpt-dots.md)、[WorkBuddy](../agents/workbuddy.md)（分中国版和国际版） |
| 日常都在 Gmail 和 Google 文档里 | [Gemini Task](../agents/gemini-task.md) | Google 把它和自家应用直接连在一起 | 欧洲经济区、英国、瑞士、尼日利亚不能用；只支持个人账号；必须一直开启 History，部分对话会由人工审阅；对话是否用于训练由一项设置决定 | [Claude Duet](../agents/claude-duet.md)（付费方案；欧洲经济区、英国、瑞士同样不能用） |
| 在中国，想要办公成品和定时任务 | [豆包](../agents/doubao.md) | 工作任务模式能交付办公文件，也能定时运行 | 个人版内容可能用于训练，除非你关闭；手机助手已于 2026 年 12 月 14 日停止代为操作应用（*媒体*） | [千问](../agents/qwen-app.md)、[元宝](../agents/yuanbao.md)（可交付办公文件；没有找到定时任务的官方说明） |
| 想自己运行 | [Hermes Agent](../agents/hermes-agent.md) | 开源、可自托管，有长期记忆 | 模型、权限和记忆都要自己管 | [OpenClaw](../agents/openclaw.md) |

这里的闭源产品大多会视设置把你的内容用于训练，开始用之前先查这项设置，细节见下面的第三个问题。

这些起点是编辑判断：对应产品的档案写明它适合这种情况，其他产品也可能同样适合你。这不是排名，我们也没有把这些产品放在一起实测。依据是厂商自己的页面，标注之处另有媒体报道。

## 为什么这里没有热度排名

本地图的其他部分用 GitHub star 给开源项目排名，这是任何人都能核对的公开数字。闭源消费级产品没有对应的东西：下载量、月活和应用商店排名要么是二手转述，要么口径不一，要么根本不公布。用它们拼出来的排名看着精确，实际上是编的。所以本页只做**收录和比较**，变化体现在页面底部的"最近变化"记录里。

你自己运行的自托管个人 agent——[Hermes Agent](../agents/hermes-agent.md)、[OpenClaw](../agents/openclaw.md)、[OpenHuman](../agents/openhuman.md)、[Goose](../agents/goose.md)、[Rakazo](../agents/rakazo.md)（Grok Bot 的开源对应物，每个 bot 在你的服务器上有自己的电脑、用你自己的模型）、[Nod](../agents/nod.md)（n8n 团队出的跑腿 agent，自带电脑和浏览器，替你出手前先问你）——以及桌面知识工作 agent [Kimi Work](../agents/kimi-work.md) 和 [WorkBuddy](../agents/workbuddy.md)，见[能力矩阵](../capabilities/matrix.md)和热度榜。

## 全景一览

| Agent | 厂商 | 形态 | 状态（日期） | 在哪里干活 | 模型 | 地区 |
| --- | --- | --- | --- | --- | --- | --- |
| [ChatGPT dots](../agents/chatgpt-dots.md) | OpenAI | ChatGPT 应用、Apple Watch；Slack、邮件、电话；短信（美国、加拿大、墨西哥的 Pro，测试版） | 2026-09-29 发布；Pro 和 Business 可用，12 月 2 日起向 Plus 逐步开放；符合条件的 Enterprise、Edu、Healthcare 工作区已正式可用 | 自己的云端电脑和浏览器；你连接的电脑 | GPT-6 Astra，外加 GPT-6.1 Terra | ChatGPT 支持的地区，2026-12-02 起含欧洲经济区、英国、瑞士；须满 18 岁 |
| [Skydive](../agents/openai-skydive.md) | OpenAI | macOS 和 Windows 版 ChatGPT 桌面应用里的模式；语音或文字 | 2026-12-14 发布；Windows 版 12 月 18 日 | 你自己的电脑，实时、当着你的面 | GPT-6.1 Terra（"the GPT-6 model family"） | Pro：不含欧洲经济区、英国、瑞士；Business Premium：全球 |
| [Gemini Task](../agents/gemini-task.md) | Google | Gemini 应用里的 Chat/Task 切换；短信和邮件转发（美国） | 已上线，原名 Spark（2026-05-19）；在 190 多个国家免费（Google，2026-12-14） | 远程浏览器/电脑；你的 Chrome | 无套餐和 AI Plus：Helium；Pro：Helium 或 Neon；Ultra：Helium、Neon 或 Carbon；付费套餐可手动选（帮助页） | 不含欧洲经济区、英国、瑞士、尼日利亚 |
| [Claude（Cowork）](../agents/claude-cowork.md) | Anthropic | Claude 应用；Claude in Chrome | Cowork 覆盖所有付费套餐；与聊天合并的新体验（2026-09-16 起）在 Pro、Max、Ultra 可用，Team 和 Enterprise 要工作区开启 | 隔离的云端会话；你的电脑；Chrome | Anthropic 当前模型 | [Anthropic 支持的国家](https://www.anthropic.com/legal/supported-regions) |
| [Claude Duet](../agents/claude-duet.md) | Anthropic | 独立应用（iOS、Android、Mac）与网页 | 已结束预览，不需候补（2026-12-10） | 自己的虚拟机，带浏览器；Mac 上你允许的应用和文件夹 | 聊天和你发起的任务可自选，取决于套餐（2026-12-21 起）；定时任务和简报用 Duet 默认模型 | 153 个国家；不含欧洲经济区、英国、瑞士 |
| [Muse](../agents/meta-muse.md) | Meta | 应用（iPhone、Android、Mac、Windows、Apple Watch、Wear OS）、网页、WhatsApp | 2026-09-08 发布；12 月 7 日起欧盟，12 月 16 日起印度 | 带浏览器的专属云端虚拟机；经允许可操作你的 Mac | Muse Spark，以及用 Muse Wonder 训练的专用模型 | 美国、加拿大、日本、新加坡、澳大利亚、英国、欧盟、印度等；须满 18 岁 |
| [Instinct](../agents/instinct.md) | Spear Street Technology（独立公司） | iMessage、RCS、Telegram、Signal、电话；iPhone 和 Android 应用；WhatsApp 仅限英国、欧洲经济区、以色列、土耳其、巴西 | iPhone 应用 2026-12-16 发布；截至 12 月 11 日仍需邀请（*媒体*） | 厂商只说“手机和电脑”，没说在哪里 | 没有公布；第三方大模型 | 美国、英国、加拿大、印度、日本等地的 App Store；我们查的八个欧盟区没有 |
| [Grok Bot](../agents/grok-bot.md) | SpaceX（之前叫 xAI） | 桌面 + 移动应用、Apple Watch；Slack；Microsoft Teams（仅 Team Bot）；X 上 `@bot` | 2026-08-11 起 Beta | Grok Build（原 Cursor）云上一台共享云电脑，位于美国；你允许时可用你的电脑 | 由 Grok Bot 选择，无选择器 | 算力在美国 |
| [Cue](../agents/manus-cue.md) | Manus | 网页、macOS、Windows、iOS、Android；Apple Messages 和 WhatsApp | 抢先体验，仅限邀请 | 每个 agent 一台电脑 | ? | ? |
| [豆包](../agents/doubao.md) | 字节跳动 | 应用（手机、PC、网页） | 已上线；手机操作 2026-09-14 起为 Beta，2026-12-14 已下线（*媒体*） | 字节跳动的云电脑或你自己的电脑 | 豆包模型 | 中国 |
| [千问 App](../agents/qwen-app.md) | 阿里巴巴 | 应用（手机、PC）、网页 | 已上线 | 阿里服务及合作服务；PC 版在你自己的电脑上 | 千问 | 中国 |
| [AutoGLM](../agents/autoglm.md) | 智谱 | 应用；开源框架 | 应用最近更新 2026-07-09 | 云手机 + 云电脑；或经 ADB/HDC 操作你的手机 | AutoGLM-Phone-9B | 中国（应用） |
| [元宝](../agents/yuanbao.md) | 腾讯 | 应用 | Agent 功能自 2026-07-06 | 腾讯服务 | 上线时为 Hy3；App Store 更新说明称 Hy4 已上线（2026-11-06） | 中国 |
| [Today](../agents/today-ai.md) | 汇翮（上海）智能科技（中国版）；Today AI PTE. LTD.（国际版） | 桌面（Mac、Windows、Linux）、iOS、Android、网页；Chrome 插件 | 已上线；中国区 App Store 首发 2026-10-04 | 自己的云端电脑；经插件用你的 Chrome | 中国版经阿里云百炼、腾讯云 TokenHub、金山云调用 DeepSeek 等模型 | 中国 + 国际版 |

## 能力格

图例与[能力矩阵](../capabilities/matrix.md)一致：● 核心强项 · ◐ 扎实支持 · ○ 有限 · — 不是目标 · **?** 无一手文档。

| Agent | 网上跑腿 | 交付成品 | 定时 | 你的设备 | 记忆 | 多 agent | 审批控制 | 能自己跑 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [ChatGPT dots](../agents/chatgpt-dots.md) | ● | ● | ● | ◐ | ● | ● | ● | — |
| [Skydive](../agents/openai-skydive.md) | ◐ | ? | ? | ● | ? | ? | ◐ | — |
| [Gemini Task](../agents/gemini-task.md) | ● | ◐ | ● | ◐ | ◐ | ○ | ● | — |
| [Claude（Cowork）](../agents/claude-cowork.md) | ◐ | ● | ● | ◐ | ● | ? | ● | — |
| [Claude Duet](../agents/claude-duet.md) | ◐ | ● | ● | ◐ | ● | ? | ● | — |
| [Muse](../agents/meta-muse.md) | ● | ● | ● | ◐ | ● | ◐ | ● | — |
| [Instinct](../agents/instinct.md) | ● | ? | ○ | ? | ○ | ? | ◐ | — |
| [Grok Bot](../agents/grok-bot.md) | ● | ◐ | ● | ◐ | ● | ● | ◐ | — |
| [Cue](../agents/manus-cue.md) | ● | ? | ◐ | ○ | ◐ | ● | ◐ | — |
| [豆包](../agents/doubao.md) | ◐ | ● | ● | ◐ | ◐ | ? | ◐ | — |
| [千问 App](../agents/qwen-app.md) | ● | ● | ● | ◐ | ◐ | ? | ? | — |
| [AutoGLM](../agents/autoglm.md) | ● | ○ | ? | ● | ? | ? | ? | ● |
| [元宝](../agents/yuanbao.md) | ○ | ● | ? | — | ? | ? | ? | — |
| [Today](../agents/today-ai.md) | ◐ | ◐ | ● | ◐ | ● | ? | ◐ | — |

几个难打的格子是怎么打的：**你的设备**只有在 agent 操作你手里那部手机上的应用（AutoGLM 的开源框架）或实时操作你的整个桌面时（Skydive）才给 ●，能用你的电脑或浏览器给 ◐，只在厂商机器上干活给 ○。**审批控制**在厂商写明了逐动作确认规则或分级授权时给 ●（dots 的自动审查与自定义规则、Gemini 的确认清单、Claude 的三种模式、Duet 在重要操作前先问你，并有禁止清单，但定时任务不一定会问、Muse 的 Sentinel），有控制但不完整或较粗时给 ◐（Grok Bot 的 Auto Review 不覆盖所有副作用；Cue 的预算与逐笔付款确认；Instinct 说敏感操作和购买前会先问你，但我们没有找到操作清单或逐项规则的说明；豆包在电脑上有三种授权模式和高风险确认；Today 只写了提交表单、下单、付款等"关键步骤"由你确认或接手，可随时接管或停止）。

## 决定大多数选择的三个问题

1. **它用谁的身份办事？** 这里几乎每个 agent 都以你的身份登录。ChatGPT dots 和 Grok Bot 还可以有自己的邮箱地址。[Cue](../agents/manus-cue.md) 给每个 agent 自己的邮箱、电话号码和钱包——对你的账号暴露更少，对它联系的人暴露更多。
2. **它在谁的机器上干活？** 厂商的云电脑（dots、Duet、Muse、Grok Bot、Cue、AutoGLM 应用、Today），你的浏览器或电脑（Skydive、Gemini、Claude、Duet 的 Mac 应用、dots 连接的电脑、Mac 上的 Muse、电脑上的豆包和千问、Today 的 Chrome 插件），还是你自己的手机（AutoGLM 的开源框架）。离你的设备越近，你交出去的权限越大。
3. **厂商看不看得到、拿不拿去训练？** 默认设置下，Muse 的运营方能接触你的数据，对话也会用于训练，除非你关闭；Claude 是否训练由你选，保留期是 5 年对 30 天；个人方案的 ChatGPT dots、Cue 和豆包可能用你的内容训练，除非你关掉；Grok Bot 只在 Privacy Mode 下不训练；Gemini Task 要求开启 History（原名"保留活动记录"），对话是否用于训练另由一项设置决定；Today 两个版本都写明不用可识别的用户内容训练面向公众的基础模型，中国版数据原则上存在中国大陆，实时语音可能在新加坡处理、需另行同意。好几个产品根本没写这一点——把"没写"也当成一个答案。

## 最近变化

新的在前。本记录随每周更新刷新；已注明日期的条目不改写。

- **2026-12-31** —— **豆包手机助手不再代为操作应用。** IT之家和财联社报道了团队公告：系统级智能体服务（包括替你点击和滑动）已于 12 月 14 日 22 点在努比亚 M153 和 NaviX Ultra 两款手机上下线，豆包应用和语音助手仍能用。我们没有找到公告原文。本页 12 月 30 日漏了这件事。“你的设备”由 ● 改为 ◐，因为应用仍可在你的电脑上执行任务。页面开头新增的表格已对照厂商页面核对，其他行没有重读。
- **2026-12-30** —— **除下文注明的以外整页重读，八行已经过时。** **[Claude Duet](../agents/claude-duet.md)** 12 月 10 日结束研究预览，不用再排候补，Pro、Max、Ultra、Team 可用，欧洲经济区、英国、瑞士除外；12 月 21 日起，聊天和你发起的任务可以自己选模型。它的介绍文章现在写明"won't always ask first"（不一定先问），比如跑定时任务时，所以本页不再说它每次都等你批准。**[ChatGPT dots](../agents/chatgpt-dots.md)** 12 月 2 日起向 Plus 逐步开放，欧洲经济区、英国、瑞士的 Pro 用户也能用了；12 月 8 日起可以有自己的邮箱地址（先是 Pro 和 Business，Plus 12 月 15 日起逐步开放）。OpenAI 的 dots 页面不再列出 Microsoft Teams。**[Gemini Task](../agents/gemini-task.md)** 在"190+ countries"免费，按套餐跑在 Gemini Helium、Neon 或 Carbon 上；欧洲经济区、英国、瑞士、尼日利亚仍不可用。**[Skydive](../agents/openai-skydive.md)** 12 月 18 日上了 Windows。**[Grok Bot](../agents/grok-bot.md)** 也能在 Slack 里用，在 Microsoft Teams 里要通过共享的 Team Bot。**[Claude（Cowork）](../agents/claude-cowork.md)** 已覆盖所有付费套餐。能力格：Duet（Mac 应用）和 Grok Bot（你允许时可在你的电脑上运行命令）、千问（PC 版在你的电脑上执行任务）的"你的设备"由 ○ 改为 ◐；豆包和千问的隐私政策写明了记忆功能，"记忆"由 **?** 改为 ◐。dots、Cue 和豆包的训练条款也找到了。Muse、Instinct、AutoGLM、元宝没找到变化。读不到的有 x.ai/news、help.x.com，以及豆包手机助手、元宝、AutoGLM 只靠脚本渲染的官网；AutoGLM 的模型、记忆和审批条款没有重新核对。
- **2026-12-28** —— **收录 [Instinct](../agents/instinct.md)**，本页第十四个 agent：独立公司做的个人 agent，在 iMessage、RCS、Telegram、Signal、电话和自家应用里用。它的 App Store 页面说敏感操作和购买前总会先问你，条款则不保证这些确认能防止出错。训练默认开启，可以退出。其余 agent 没有因此复核。
- **2026-12-28** —— **对照 Meta 自己的页面重读了 Muse。** 它已在英国（11 月 24 日）、欧盟（12 月 7 日）和印度（12 月 16 日，先上 iPhone）开放，Meta 的商业页面还列出另外 16 个国家和地区。Muse Charm（12 月 3 日）是专为它做的设备，Muse Network（12 月 21 日）能把互相信任的人的 Muse 连起来。这次更正：对话默认用于训练，可以关闭，此前本地图写的是 Meta 没有说明；1Password 已经可用。交付成品和定时由 **?** 改为 ●，多 agent 由 **?** 改为 ◐（它会自己启动子 agent），你的设备由 ○ 改为 ◐（能操作 Mac）。这次只重读了 Muse。
- **2026-12-23** —— **Claude Opus 5.6 与 Sonnet 5.6**（12 月 21 日）正在 [Claude Duet](../agents/claude-duet.md) 里分批上线，Sonnet 5.6 也成了 Claude 免费方案的默认模型。**ChatGPT dots** 可以在"所有人同意"的前提下旁听并转写会议（12 月 22 日），在 macOS 桌面应用里向符合条件的 Business 和 Enterprise 用户分批开放，Enterprise 需要管理员先启用。12 月 17 日 dots 还上了 Apple Watch，面向 18 岁以上、符合条件的 Plus、Pro 和 Business 用户。本页其他 agent 本周没有重读。
- **2026-12-16** —— **[Skydive](../agents/openai-skydive.md) 写成 profile**，本页第十三个 agent：OpenAI 在 macOS 版 ChatGPT 桌面应用里的实时电脑操作模式（12 月 14 日），面向欧洲经济区、英国、瑞士以外的 Pro 用户和全球的 Business Premium 用户。和本页的云端 agent 不同，它是在你自己的 Mac 上当着你的面干活。**Google 12 月 14 日推出新的 Gemini agent**：一个"Agent"标签页、同一段持续对话，在美国、加拿大、澳大利亚和韩国面向符合条件的用户免费推出；Google 还说 Chat 与 Tasks 会逐步在单独的聊天里"come together"（合并），聊天里的 Chat/Task 切换就会消失；见 [Gemini Task](../agents/gemini-task.md)。本周只重读了这两条，页面其余部分的复核日仍是 2026-11-19。
- **2026-11-25** —— **Gemini Task 的前提条件改叫 History。** 谷歌帮助页写"Have History on."，不再提 Keep Activity。**Gemini 4 Neon**（11 月 18 日）正向 Gemini 应用的 Pro 与 Ultra 用户推送。ChatGPT dots 的文档对 11 月 18 日起工作区默认开启仍用将来时，没有带日期的生效说明。
- **2026-11-19** —— **Gemini 的 Task 于 11 月 17 日免费开放**，覆盖美国、日本、韩国、加拿大、澳大利亚和印度，跑在 Gemini 4 Hydrogen 上；其他地区仍需 AI Pro 或 Ultra，欧洲经济区、英国、瑞士和尼日利亚仍不可用。同一天美国用户还拿到了 Google Pay 结账（"Nothing is purchased without your go-ahead"）、给 Gemini 发短信、把邮件转发到 gemini@google.com，以及在你批准通话计划后由 Gemini 给美国商家打电话。谷歌的模型帮助页现在把 Task 模型列为：无套餐和 AI Plus 是 Hydrogen，Pro 是 Hydrogen 或 Neon，Ultra 是 Hydrogen、Neon 或 Carbon；Flash 和 Argon 已从页面上消失。Gemini 4 Neon 于 11 月 18 日发布，面向 Gemini 应用里的 Pro 和 Ultra 用户。模型、状态和形态三格随之更新。**Muse 于 11 月 17 日在澳大利亚开放**，覆盖 iOS、Android 和 muse.ai，connector 逐步推出；11 月 18 日加拿大用户拿到了语音、spaces，以及首个加拿大零售 connector Loblaw。以下是更正，不是本周的变化：Meta 的[日本文章](https://about.fb.com/ja/news/2026/10/muse-personal-ai-agent-launches-in-japan/)（10 月 23 日）说 Muse 9 月先在北美上线，日本是北美以外的第一个地区，[11 月 18 日关于 Loblaw 的文章](https://about.fb.com/news/2026/11/meta-welcomes-loblaw-as-first-canadian-retail-partner-to-muse/)也确认了加拿大用户，所以原写"美国、新加坡"的地区格改为美国、加拿大、日本、新加坡、澳大利亚。Muse 为付费用户给美国商家打电话（11 月 12 日）只见于一位高管的 X 帖子和*媒体*报道，所以不改格子。**ChatGPT dots** 加了自定义指令（11 月 9–13 日）。GPT-6.2 Astra 和 Sol（11 月 17 日）上线的是 ChatGPT Work、Codex 和 API，dots 页面仍只写 GPT-6 Astra 和 GPT-6.1 Terra，所以模型格不变。dots 页面和管理员指南仍写 Enterprise、Edu、Healthcare "starting November 18, 2026"默认开启，也仍在描述预览阶段，所以本图暂不写已经切换。**Cue** 的网站现在能读到了，写明支持网页、macOS、Windows、iOS 和 Android，也能通过 Apple Messages 和 WhatsApp 使用；App Store 页面仍要求邀请码。上周漏记：Claude Duet 的 App Store v1.261108.0（11 月 6 日）把 Claude Code 会话带到了手机上，不影响任何格子。Cowork、Grok Bot、豆包、千问、AutoGLM、元宝、Today 除修 bug 和版本号外没找到变化。候补：MiniMax Code v4.24.3（11 月 17 日）和灵光 v2.0.90（11 月 16 日）的更新说明重复旧内容；支付宝 v12.12.56（11 月 16 日）上线了蚂蚁集团的"蚂蚁阿宝"。help.openai.com 和 x.ai/news 返回 403。

- **2026-11-11** —— **Gemini 4 Carbon 进入 AI Ultra 的 Gemini Task**（11 月 10 日）：谷歌帮助页现在把 Flash、Argon、Carbon 列为 Ultra 的 Task 模型，Pro 是 Flash 和 Argon，所以模型格按套餐拆开写。**ChatGPT dots** 把 GPT-6.1 Terra 加进"the family of frontier models that power dots"（页面没给日期），开放范围也变了：Enterprise、Edu、Healthcare 是"Generally available in eligible workspaces"，**11 月 18 日**起默认开启（除非工作区选择退出）；Business Premium 是"Available in supported ChatGPT regions"。Pro 仍不覆盖欧洲经济区、英国、瑞士。**Muse** 加了语音和表情化头像（11 月 5 日；语音覆盖移动端、网页和 Mac，先在美国推送）、spaces（11 月 6 日，"available everywhere Muse is available"），以及 Apple Watch 伴侣应用（App Store v15.0，11 月 9 日）。11 月 6 日的文章说 Meta 正在"rolling out specialized versions of our models to Muse, trained with learnings from Muse Wonder"；它没有点名模型，所以模型格照这句写，不写具体名字。**元宝** v2.92.0（11 月 6 日）的 App Store 更新说明写"Hy4 模型上线"；没找到腾讯新闻中心的公告，所以这一格注明出自 App Store。**Grok Bot** 的安全页现在写"Grok Bot manages model selection"（原来写 Cursor），没有模型选择器，请求发往"a first-party SpaceXSI model or a third-party model"；请求仍经过 Cursor 的服务器。**Cue** 的 App Store 页面现在介绍了扫商家服务二维码下单（"You confirm the payment"），没给日期，仍需邀请码。Cowork、Duet、豆包、千问、AutoGLM、Today 除修 bug 的版本外没找到变化。x.ai/news 返回 403，读不到。

- **2026-11-03** —— **Muse 于 10 月 27 日在新加坡开放**，覆盖 iOS、Android 和 muse.ai，合作方包括 Shopee、Grab、新加坡航空、Agoda、Klook；Meta 说它"free for most of what people need"。公告没有点名模型，也没有一手说法表明 Muse Wonder 已进入 Muse，所以模型格仍写 Muse Spark。**ChatGPT dots 新增短信入口**（10 月 26–30 日这一周）：iMessage 或 Android 上的 RCS，"rolling out in beta to ChatGPT Pro users in the U.S."。**Claude Duet** 发布了一篇安全说明（10 月 23 日）：它"never sees your passwords, browser cookies, or the sign-in tokens for your connected apps"。以下是对本页的更正，不是本周的变化：Duet 的地区是**预览期间仅限美国**，不是"先开放美国"；按它的发布文章和帮助页，Duet 含在 **Pro、Max 和 Ultra** 里（发布说明仍写 Pro 和 Max，本图无法判断 Ultra 是否后来才加入）；Gemini Task 的帮助页现在把 **Flash 和 Argon** 列为 AI Pro、Ultra 的 Task 模型，且可以手动切换，所以"Gemini 3.5"那一格已过时；dots 的地区限制只针对 Pro，Business Premium 和 Enterprise 是"rolling out worldwide"。候补：MiniMax 应用现在的上架名是 **MiniMax Code**（v4.23.0，10 月 28 日），灵光发布 v2.0.20（11 月 2 日）。Cowork、Grok Bot、Cue、豆包、千问、AutoGLM、元宝、Today 在核查的来源里除版本号外没有发现变化。help.openai.com 和 x.ai/news 读不到；Cue 官网只有脚本，它的状态以 App Store 为准。
- **2026-10-31** —— **收录 [Today](../agents/today-ai.md)**，本页第十二个 agent：一个主打记忆和主动帮助的个人 AI 助理，中国版（todayai.cn）由汇翮（上海）智能科技有限公司运营，国际版（today.ai）的 App Store 卖家是 Today AI PTE. LTD.。它自己的页面写明了：在厂商的云端电脑上打开浏览器、处理文件、运行代码；早间与晚间简报；定时任务；可查看、修改、删除的记忆；一个能在你已登录的 Chrome 里点击和填表的插件；提交表单、下单、付款等关键步骤由你确认或接手。中国版"基础版永久免费"。国际版 App Store 内购有 Pro 和 Ultra。中国版隐私政策（10 月 25 日）说不用可识别的用户内容训练面向公众的基础模型，模型推理经阿里云百炼、腾讯云 TokenHub、金山云。据五源资本披露，公司累计融资超过 2 亿美元（*媒体*，10 月 21–22 日）。其余十一个 agent 本期没有复核。
- **2026-10-28** —— **Anthropic 于 10 月 21 日发布 Claude Duet**，一个独立应用，Claude 在里面"作为主动型 agent 工作"：研究预览，凭候补名单开放，先面向美国的 Pro 与 Max 订阅用户（2026-11-03 更正：它的发布文章和帮助页写的是 Pro、Max 和 Ultra）；围绕 Claude Opus 5.5 设计；运行在"一台带自己浏览器的虚拟机"上，不需要你的电脑或手机开着；在发消息、付款、签文件或删除任何东西之前会等你批准，交易证券和在账户间转钱即使批准也不允许。Anthropic 说它"目前"与主 Claude 应用分开，这修正了 [Claude（Cowork）](../agents/claude-cowork.md) 那一行的说法：Anthropic 现在有两个消费级 agent 入口。它 10 月 26 日上了美区 App Store，现已收录：[Claude Duet](../agents/claude-duet.md)，本页第十一个 agent。**Cue** 的 App Store 介绍现在写明了定时与事件触发的自动化、记忆功能（"Memory and Dream"）、由你确认的付款，以及获得资格期间免费附带 Plus 会员；调度与记忆两格由 **?** 改为 ◐。**豆包**的 App Store 页面写明了档位（基础版免费，另有三档月付）；v15.5.0（10 月 26 日）的更新说明与 v15.4.0 相同。**Muse** v13.1（10 月 24 日）让聊天内购物更方便。dots、Gemini Task、Grok Bot、AutoGLM、元宝没有一手变化，千问Go! 仍只有媒体报道。
- **2026-10-21** —— 建页，收录十个 agent。顺带记下：Grok Bot 于 10 月 12 日并入 X Subscription（Premium、Super、Ultra）；千问Go! 于 10 月 13 日被媒体报道为千问应用内的预约排队功能（尚无一手确认）；Muse Wonder（10 月 12 日）宣布将"很快"为 Muse 提供能力，订阅用户优先；豆包 v15.4.0（10 月 19 日）上线工作任务模式和购物助手。

## 候补

尚未收录的候选：**Kimi 应用**的 Agent 集群（[Kimi Work](../agents/kimi-work.md) 的消费级前端）；**百度文心**的任务托管模式；**阶跃星辰**的 Step Agent；**MiniMax Code**，此前上架名是 MiniMax Agent（v4.23.0 应用于 10 月 28 日推出新的"M Plan"订阅）；蚂蚁集团的**灵光**（v2.0.20，11 月 2 日，"灵光2.0上线"，定位"能管事的个人助理"）。手机厂商的系统级 agent（荣耀、vivo、华为）目前只出现在媒体盘点里。
