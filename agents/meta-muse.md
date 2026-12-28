# Muse (Meta)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/meta-muse.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](meta-muse.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Muse is Meta's consumer personal agent. You message it in its own app or in WhatsApp, and it runs errands on a cloud computer of its own, asking before every purchase. Meta can still reach your data in the default setup, and training on your conversations is on until you switch it off.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Meta |
| Route | Consumer personal agent |
| Open source | No |
| Best for | Everyday errands such as bookings, shopping, bills and email, handled in the background from an app or WhatsApp |
| Main cost | By default Meta can access your data when it needs to run the service, and your conversations are used for training unless you opt out |
| Form factor | iPhone and Android apps, Mac app, muse.ai, WhatsApp, Apple Watch and Wear OS; Meta's download page also lists a Windows app. Meta's help center lists its AI glasses as a US beta. **Muse Charm** (Dec 3 2026, US) is a small device made only for Muse |
| Status | Launched **Sept 8 2026** in the US. Since then: Canada, Japan (Oct 23), Singapore (Oct 27), Australia (Nov 17), the UK (Nov 24), the EU (Dec 7) and India (Dec 16, iPhone first). A Meta business page also names Switzerland, Norway, Iceland, Korea, Taiwan, Hong Kong, New Zealand, Brazil, Mexico and several Gulf states. You must be 18 or older. Meta's subscriptions help page still says "in limited testing" |
| Where it runs | **Muse Secure VM**: a dedicated cloud computer per person, with its own browser. With your permission it can also work on your Mac while the Mac is on and the app is open |
| Model | **Muse Spark**, along with "specialized models trained using our frontier model Muse Wonder" (Meta, Dec 18 2026) |
| Access | Free with a usage limit; paid plans called **Power** and **Maximum**, per Meta's help center |
| Official page | https://muse.ai/ |

Not to be confused with Meta AI, Meta's chat assistant; with Meta's Muse *models* (Muse Spark, Muse Wonder), which this map tracks in [benchmarks & billing](../comparisons/benchmarks-and-billing.md); or with Muse Code, Meta's coding agent.

## When To Pick It

- You want an agent for **life errands** such as forms, bookings, bills and purchases, and you would rather message it like a person, including from WhatsApp.
- You want purchases handled without handing over your card. Checkout runs through **Link by Stripe**, which issues a one-time card number, and Meta says every purchase needs your approval.
- You want work that repeats: it runs on a schedule and reacts to events, and it can hand back documents, PDFs and web pages.
- You want a vendor that has published how the agent is contained, not only what it can do.

## When Not To Pick It

- You need Meta to be unable to see your data and also want every feature. In the default setup Meta can access data "when necessary to support, secure or operate the service". Meta's help center now describes a **Muse Confidential VM** you can switch to, without voice, phone calls or image and video generation. Other Meta pages still call it coming, so check whether your app offers it.
- You do not want to manage data settings. Training is on by default, and so is **Interests** for new users, which passes a summary drawn from your Muse conversations to Instagram and Facebook.
- You need to choose the model, or to run the agent yourself.
- You are under 18, or in a country where it is not offered.

## Permissions And Data

- **Actions.** A **Sentinel** outside the agent's own computer, which the agent cannot override, is "the sole permission authority for connector actions and network egress". The agent never sees your real credentials. You can grant access once, for a session or task, for a set time, or permanently.
- **Training.** Meta says you can opt out "via a simple switch in Muse settings", and that it does not train on interactions that contain your private messages, such as emails or Instagram Direct Messages.
- **Ads.** Meta says Interests will not be used to personalize ads before March 31 2027.
- **Memory.** You can see, edit and delete what it remembers, or tell it to forget something.
- **Logins.** 1Password works on iPhone, Android and the web with individual and family accounts. Shop Pay checkout is live in the UK; Meta's US launch post still says "coming soon".
- **Security.** The bug bounty pays up to $300,000, with a lower limit for prompt injection.

## Bottom Line

One of the most widely available personal agents, with real control over purchases and a published containment design. The price is trust in Meta: turn off training and Interests first if you do not want them, and look for the Confidential VM option before you connect anything sensitive.

## Sources

Checked on December 28 2026. The help center pages were read through search extracts, not in full.

- [Introducing Muse (Meta, Sept 8 2026)](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [Security and safety: our approach with Muse](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) · [How we designed Muse](https://muse.ai/blog/how-we-designed-muse) · [Privacy policy](https://muse.ai/privacy)
- Countries: [Japan](https://about.fb.com/ja/news/2026/10/muse-personal-ai-agent-launches-in-japan/) · [Australia](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/) · [Canada](https://about.fb.com/news/2026/11/meta-welcomes-loblaw-as-first-canadian-retail-partner-to-muse/) · [UK](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) · [EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) · [India](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/) · [wider list (Meta for Business)](https://business.meta.com/news/more-ways-to-grow-your-small-business-with-muse/)
- Data and control: [You stay in control (Meta, Nov 24 2026)](https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/) · [Interests](https://muse.ai/blog/muse-interests-connector) · [Confidential VM (help center)](https://www.meta.com/help/superintelligence/947796291517569/) · [Working on your Mac (help center)](https://www.meta.com/help/superintelligence/1126304576638594/)
- [2026 recap with the current model wording (Meta, Dec 18 2026)](https://about.fb.com/news/2026/12/meta-2026-highlights-ai-glasses-data-centers-muse-youth-well-being/) · [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) · [Muse subscriptions (help center)](https://www.meta.com/help/subscriptions/1021145227643680/) · [1Password setup](https://support.1password.com/1password-muse/)
