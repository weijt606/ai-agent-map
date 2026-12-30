# Claude Duet

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/claude-duet.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](claude-duet.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Anthropic's standalone proactive agent, separate from [Claude (Cowork)](claude-cowork.md), and built to come to you first. A separate app built around Opus 5.5 that briefs you each morning, checks your connected accounts every few hours, works on its own virtual machine while your devices are off, and is built to check with you before important actions such as sending an email or paying. It is aimed at professionals and small business owners, not personal errands.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Anthropic |
| Route | Consumer personal agent |
| Open source | No |
| Form factor | A **standalone app** on iOS, Android and Mac, and on the web, separate from the main Claude app |
| Status | **Out of research preview since Dec 10 2026, with no waitlist** ([changelog](https://claude.com/changelog/claude-duet-out-of-research-preview)). The preview began on Oct 21 2026 |
| Where it runs | "A virtual machine with its own browser", so it "doesn't require your laptop or phone to be on". The Mac app can also read folders you allow, and use apps you allow (beta, off by default) |
| Model | Designed around **Claude Opus 5.5** at launch. Since Dec 21 2026 you can [choose the model and effort level](https://claude.com/changelog/choose-claude-duet-model-on-more-plans) for chat and tasks you start; the choices depend on your plan ([benchmarks & billing](../comparisons/benchmarks-and-billing.md)) |
| Access | Included in **Pro**, **Max**, **Ultra** and **Team**, sharing the plan's usage limits. For most Team plans it turned on from Dec 17 2026 unless an owner kept it off. Enterprise can request a private beta |
| Regions | 153 countries, by the country your plan is billed in; **not the EEA, the UK or Switzerland** ([help center](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)) |
| Best for | Professionals and small business owners who want an agent to watch inbox, calendar and business tools |
| Main cost | It checks every few hours, so urgent items can be missed in between; closed to the EEA, the UK and Switzerland |
| Official page | https://claude.com/resources/articles/claude-duet |

## How It Differs From Claude (Cowork)

[Claude (Cowork)](claude-cowork.md) is the Claude app taking a task you hand it. Duet is a separate app that **starts the conversation**: a short morning brief on what needs a decision across your email and calendar, then a check of your connected accounts "every few hours" with a message only when something needs you. You can say what you want to hear about and how often. It carries over your Claude memory, skills and connected apps, and it keeps everything in one ongoing thread, with optional channels per area of work (finance, hiring). Anthropic says what it learns from users "will shape how the two work together".

## When To Pick It

- You run a small business or a busy practice and want something that **watches** your inbox, calendar and business tools and raises what matters, rather than waiting for a prompt.
- Your work lives in tools it can reach through the Claude Marketplace: Gmail, Slack, QuickBooks, Stripe, Gusto, Docusign, HubSpot, Canva, Shopify.
- You are already on Pro, Max, Ultra or Team in a supported country.

## When Not To Pick It

- You want an errand runner. Anthropic says personal errands "such as booking tickets" are not as strong. You can watch its browser as it works and take over.
- You need real-time alerts. Because it checks every few hours, "something urgent can arrive between checks".
- Your plan is billed in the EEA, the UK or Switzerland, or you are on Free.

## Permissions And Data

Duet "reads, drafts, and prepares work on its own", and is built to check with you before important actions, like sending an email or making a purchase. **It does not always ask first**: routines you have scheduled run on their own, and small changes such as saving a draft can go through without a question. Anthropic's help page says it is designed to ask before paying even then. **Trading securities and moving money between accounts are off-limits even with approval.** Actions pass Anthropic's auto mode classifier. Credentials follow the Claude Managed Agents design, so Duet "never directly sees your passwords or sign-in tokens". A dedicated classifier rejects requests to share the strictest tier of information, such as card numbers and government IDs; health and finance details go out only on explicit instruction. Purchases (Pro, Max and Ultra) go through Stripe's Link, in six countries, or Shop Pay, in the US; you approve each one, and it is paid with a one-time card. [1Password sign-in](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude) works in the US with a personal or family account. The pages this map read do not state training terms specific to Duet.

## Bottom Line

An agent designed to interrupt you selectively, with a written list of actions it will not take even when you approve them. It left preview in December, and Anthropic says it is still tuning its judgment about when to message you. If you already pay for Claude outside the EEA, the UK and Switzerland, try it on one inbox first, and look closely at what you let a scheduled routine do.

## Sources

- [Introducing Claude Duet (Oct 21 2026; re-read Dec 30)](https://claude.com/resources/articles/claude-duet) · [Out of research preview (Dec 10 2026)](https://claude.com/changelog/claude-duet-out-of-research-preview) · [Help center](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Claude release notes](https://support.claude.com/en/articles/12138966-release-notes) · [Claude Duet on the App Store](https://apps.apple.com/us/app/id6803276000)
