# ChatGPT dots

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/chatgpt-dots.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](chatgpt-dots.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: a dot is OpenAI's always-on agent inside ChatGPT — one per person, powered by GPT-6 Astra, with its own cloud computer and browser — that holds an ongoing responsibility, decides when to follow up, reaches you in ChatGPT, Slack, email or a call, and hands concrete jobs to ChatGPT Work or [Codex](codex.md).

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | OpenAI |
| Route | Consumer personal agent |
| Open source | No |
| Form factor | ChatGPT mobile app, desktop app and desktop browser; also reachable in **Slack, by email and by voice call**, and on Apple Watch; **texting** by iMessage or RCS on Android, in beta for Pro users in the US, Canada and Mexico. OpenAI's dots pages no longer list Microsoft Teams (checked 2026-12-30) |
| Status | Announced at DevDay, **Sept 29 2026**; "rolling out gradually to eligible accounts" |
| Where it runs | Its own computer and browser in the cloud; can also use your own computers (one or more) while they are online with the ChatGPT app open |
| Model | **GPT-6 Astra** — OpenAI's ceiling model ([profile](gpt-6-astra.md)); OpenAI's dots page now adds **GPT-6.1 Terra** to "the family of frontier models that power dots" (checked 2026-11-11, undated) |
| Access | **Pro**, and **Plus** (rolling out gradually since Dec 2 2026), for users aged 18 and over; **Business** Standard and Premium; eligible Enterprise, Edu and Healthcare workspaces |
| Regions | Supported ChatGPT regions, **including the EEA, the UK and Switzerland** since Dec 2 2026 ([release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)). Enterprise, Edu and Healthcare access depends on the workspace; the docs say it is on by default from Nov 18 2026 unless a workspace opts out. Workspaces with UAE data or inference residency are excluded |
| Best for | Ongoing responsibilities that need follow-up across ChatGPT, Slack, email and calls |
| Main cost | It draws on your ChatGPT memory and every enabled plugin, and on personal plans its work may be used for training unless you turn that off |
| Official page | https://learn.chatgpt.com/docs/dots |

## How It Differs From The Rest Of ChatGPT

OpenAI draws the line itself: **Chat** answers, **ChatGPT Work** takes a delegated task now or on a schedule, **Codex** builds software, and **your dot** keeps track of a responsibility over time, works out next steps as things change, and follows up between conversations. A dot can start Work or Codex tasks, use background agents in parallel, and wake itself up later — "you don't need a fixed schedule for every follow-up".

## When To Pick It

- You have an **ongoing responsibility** (an event, a project, a renewal) rather than a one-off task, and you want something that notices what changed and brings you decisions.
- You live in Slack: it is the same dot, with the same memory, wherever you talk to it.
- You already pay for Plus or Pro and want the ceiling model behind your agent.

## When Not To Pick It

- You are on the Free or Go plan, which the access list does not include.
- You want a narrowly scoped tool. A dot draws on your ChatGPT memory, its own private notes and every enabled plugin; that breadth is the product.

## Permissions And Data

Before an action affects your accounts or shares information, an automatic review decides whether the dot can proceed, needs your approval, or must hand the step to you; your own instructions and custom rules add limits but "neither instructions nor custom rules override built-in safety requirements". Logins go through a private sign-in form, not the conversation, and you can **Take over** its cloud browser at any time. Its background research is read-only; follow-up actions need the applicable permissions. On personal plans, the "Improve the model for everyone" setting controls whether your dot's conversations and work may be used for training; Business, Enterprise and Edu data is not used by default ([privacy FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)). A dot can have its own email address (Pro and Business from Dec 8 2026; Plus from Dec 15, rolling out). On these plans it can write to other people from that address, and once you have approved what to send and to whom, it can send that email without asking again. Anyone it writes to can reply, but only you can give it instructions.

## Bottom Line

The most ambitious of the big-three assistants' agents — ceiling model, own computer, multi-channel. Since December it is open on Plus as well as Pro, and in Europe. If you are already on Plus, Pro or Business, it is the one to evaluate first; check the training setting before you give it real work.

## Sources

- [Meet dots (ChatGPT docs)](https://learn.chatgpt.com/docs/dots) · [DevDay 2026 (Sept 29 2026)](https://learn.chatgpt.com/docs/whats-new/devday-2026) · [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) · [Dots privacy, security and safety FAQs](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
