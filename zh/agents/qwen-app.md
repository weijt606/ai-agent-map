# 千问 App

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](qwen-app.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/qwen-app.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：阿里的千问消费级应用已经变成一个"跑腿 + 交付"的 agent——工作助理直接交付成品文件，有定时任务，还有能点外卖、订酒店、办政务的"AI 生活帮手"——身处阿里的电商生态，面向中国市场。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | 阿里巴巴（App Store 开发者：Shanghai Zhixin Puhui Technology Co., Ltd.） |
| 路线 | 消费级个人 agent |
| 开源 | 否（千问*模型*大多开放权重；见 [Qwen Code](qwen-code.md)、[Qwen3-Coder](qwen3-coder.md)） |
| 形态 | iOS 与 Android 应用、PC 版（Windows、Mac）、网页 |
| 状态 | 已上线；agent 功能写在当前 App Store 介绍里（v7.4.9，2026-10-20） |
| 模型 | 千问模型；介绍里没写版本 |
| 使用条件 | 免费下载，另有付费订阅 |
| 地区 | 中国区 App Store |
| 最适合 | 在中国、想在阿里系服务里把事办完，并拿到办公文件成品的人 |
| 主要代价 | 依赖中国的服务；它能对账号和付款做什么，应用介绍没有写明 |
| 官方页面 | https://apps.apple.com/cn/app/id6466733523 |

## agent 能做什么

按应用自己的介绍：

- **工作助理** —— 接复杂任务，直接交付网页、应用、PPT、Word、Excel、图片等成品文件。
- **定时任务** —— 周期性和一次性两种，到点自动执行并交付结果。
- **AI 生活帮手** —— 点外卖、订酒店、找餐厅、办政务，并给购物建议。
- **智能体广场** —— 官方品牌智能体，在对话里 @ 一下即可唤起。

**千问Go!** 是一个办理赔、退款这类事务的个人 agent，中国媒体于 2026-10-13 报道它以预约排队的形式出现在应用内。本地图没有找到它的一手页面，记为"已宣布、未上线"。

## 记忆与数据

[隐私政策](https://terms.alicdn.com/legal-agreement/terms/privacy_policy_full/20231011201849846/20231011201849846.html)（2026-12-10 更新，12-17 生效）写明有“记忆”和“参考历史聊天记录”两项功能，办公任务也会用到，保存的记忆不会用于模型训练。其他输入去标识化后，可能随机抽取少部分用于评测和优化模型。可以在应用里撤回：在“设置-客服中心”输入“撤回模型训练”，部分版本在“设置-隐私与安全-模型改进计划”。语音和视频通话另有开关。

## 什么时候选它

- 你在中国，想要一个**在你已经在用的服务里把事办完**的 agent。
- 你想要按计划拿到 Office 成品，而不是聊天回答。

## 什么时候不选它

- 你在中国以外：跑腿功能依赖中国本地服务。
- 你需要书面条款说明 agent 能用你的账号和支付做什么；应用介绍只写了功能，没写权限。

## 结论

一个覆盖面很广的"agent 真去办事"主张，交付和定时也跟得上。它的价值在于所处的生态——这也是谁能用它的边界。

## 来源

- [App Store 上的千问（中国区）](https://apps.apple.com/cn/app/id6466733523)
- 千问Go!（媒体，非一手）：[新浪财经，2026-10-13](https://finance.sina.com.cn/wm/2026-10-13/doc-inivafqp8877177.shtml)
