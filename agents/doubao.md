# Doubao (豆包, ByteDance)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/doubao.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](doubao.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Doubao is ByteDance's consumer assistant for China. Its **work-task mode** makes office files and runs scheduled tasks. Its phone assistant could also operate other apps on two nubia phones, but that service was switched off on Dec 14 2026, according to media reports.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | ByteDance (App Store seller: Beijing Chuntian Zhiyun Technology) |
| Route | Consumer personal agent |
| Open source | No |
| Form factor | Doubao app (iOS, Android, PC, web); Doubao Phone Assistant on two nubia phones, without app control since Dec 14 2026 (*media*) |
| Status | Work-task mode and the "Ask Doubao before you buy" (买前问豆包) shopping assistant shipped in app v15.4.0 (**Oct 19 2026**). Operating phone apps: switched off on **Dec 14 2026** (*media*) |
| Where it runs | App: a cloud computer run by ByteDance, or your own computer. |
| Model | ByteDance's Doubao models; the listing names Seedance for video and no version for the agent |
| Access | Free basic use, with paid auto-renewing subscriptions: the App Store listing (checked Oct 28 2026) names three paid tiers (标准版, 加强版, 专业版), monthly or annual |
| Regions | China |
| Best for | People in China who want office files and scheduled tasks from an app they may already use |
| Main cost | It no longer operates phone apps, and on the personal edition your content may be used for training unless you turn that off |
| Official pages | https://apps.apple.com/cn/app/id6459478672 · https://o.doubao.com |

## The Two Forms

**Work-task mode (工作任务模式)** — per the App Store description, it "understands the request and executes automatically" with built-in Office and professional skills, and **supports scheduled tasks**, handing off complex work in one step. Doubao's [notice for this mode](https://www.doubao.com/legal/DoubaoAgentModeNotice) says a task runs either on a cloud computer or on your own computer, where it starts in a local sandbox. On your computer you pick one of three modes: always ask, ask when needed (before risky actions, as judged by a safety model), or allow everything. High-risk steps such as moving funds, identity checks and security settings need a manual confirmation.

**Doubao Phone Assistant (豆包手机助手)** — Doubao's account terms (updated Sept 10 2026) list "the Doubao Phone Assistant and other system services on partner mobile smart devices" as part of the Doubao account system. IT之家, citing ByteDance's press release, reports that the consumer version was released on **Sept 14 2026**, first on the nubia NaviX Ultra (on sale Sept 16); that "operate the phone" (操作手机) opens as a **Beta**; and that a **Screen Automation Operation Declaration Protocol (SAEP)** lets third-party apps declare whether they allow or refuse AI screen automation — with a 30-day public notice period — and that the assistant will not automate apps that refuse. This map has not found the protocol text itself on a first-party page.

**Switched off on Dec 14 2026.** IT之家 and 财联社 report a notice from the assistant's team: "due to a feature adjustment", the system-level agent service, including recognizing the screen and tapping and swiping for you, went offline at 22:00 that day on the nubia M153 and NaviX Ultra. The Doubao app and voice assistant still work on those phones. ByteDance and ZTE did not comment to 财联社. We did not find the original notice or a date for its return.

## Permissions And Data

Doubao's [privacy policy](https://www.doubao.com/legal/privacy) (updated Dec 21 2026, in force since Dec 28) says it can remember and summarize useful details from your chats, and that you can switch memory off or manage what it has stored. On the personal edition, your input and its replies may be used for model training after de-identification, unless you turn off "帮助模型改进效果" (help improve the model) under Settings → Privacy and permissions.

## When To Pick It

- You are in China and want office files and scheduled tasks from an app you may already use daily.
- You want to choose, per task, how much it asks when it works on your own computer.

## When Not To Pick It

- You want an agent that operates the apps on your phone. That service is switched off.
- You do not want to check a training setting before you start.
- You are outside China.

## Bottom Line

For people in China, Doubao is a way to get office files and scheduled tasks from a general assistant app. Its most unusual part, operating other apps on the phone, lasted three months in the consumer version and is now off. Judge it on the work-task mode.

## Sources

- [豆包 on the App Store (China), v15.4.0 release notes](https://apps.apple.com/cn/app/id6459478672)
- [Doubao account service terms (updated Sept 10 2026)](https://www.doubao.com/legal/doubao_account_service_terms) · [Doubao Phone Assistant site](https://o.doubao.com)
- Media (not first-party): [IT之家 on the Doubao Phone Assistant consumer release](https://www.ithome.com/1/001/971.htm) · [IT之家 on the shutdown (Dec 14 2026)](https://ithome.com/1/041/389.htm) · [财联社 (Dec 15 2026)](https://www.cls.cn/detail/2562635)
