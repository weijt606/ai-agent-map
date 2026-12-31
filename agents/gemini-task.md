# Gemini Task (formerly Spark)

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/gemini-task.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](gemini-task.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Task is the agent mode of the Gemini app — introduced at I/O as **Gemini Spark**, a cloud agent on Gemini 3.5 and the [Antigravity](antigravity.md) harness — which runs scheduled jobs across Google Workspace, Chrome and connected apps, with a published list of what it will ask you to confirm first.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Google |
| Route | Consumer personal agent |
| Open source | No |
| Form factor | A **Chat / Task toggle** in the Gemini mobile app, the Gemini app on Mac, and gemini.google.com; in the US, also by texting Gemini and forwarding email to gemini@google.com (since Nov 17 2026) |
| Status | Announced as Spark on **May 19 2026**, then a beta for subscribers; renamed **Task** (rename date not published) |
| Where it runs | A cloud agent with a **remote browser and remote computer**; can also drive your local Chrome |
| Model | Gemini 3.5 with the [Antigravity](antigravity.md) harness at the I/O announcement; Gemini 4 Argon reached the Gemini app for Pro and Ultra on Oct 13 2026. The help page now lists Flash and Argon as the Task models on AI Pro and Ultra, and says you can switch models manually in Task mode ([help page](https://support.google.com/gemini/answer/18648722?hl=en), checked 2026-11-03). On 2026-11-11 the same page lists **Flash, Argon and Carbon** for AI Ultra and Flash and Argon for AI Pro; Google says Gemini 4 Carbon is rolling out to all Ultra subscribers in the Gemini app (Nov 10). On 2026-11-19 the page lists **Hydrogen** with no plan and on AI Plus, **Hydrogen or Neon** on AI Pro, and **Hydrogen, Neon or Carbon** on AI Ultra; Flash and Argon are no longer listed. Free Tasks run on Gemini 4 Hydrogen ([Google, Nov 17](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)). **On 2026-12-30 the page lists Helium with no plan and on AI Plus, Helium or Neon on AI Pro, and Helium, Neon or Carbon on AI Ultra**; Hydrogen is gone |
| Access | **Free in 190+ countries**, per [Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) (Dec 14 2026). It went free first in the US, Japan, Korea, Canada, Australia and India on Nov 17 ([Google, Nov 17](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)). Paid plans raise the usage limits; AI Pro and Ultra also add models |
| Requirements | Personal Google account (not work or school), History on (the help page called this Keep Activity until at least Nov 19 2026), opted in to Personal Intelligence |
| Regions | Wherever Gemini Apps are supported **except the EEA, Nigeria, Switzerland and the UK** |
| Best for | People who already work in Gmail, Docs and the rest of Google Workspace and want scheduled tasks |
| Main cost | History must stay on; not available in the EEA, the UK, Switzerland or Nigeria |
| Official page | https://support.google.com/gemini/answer/17094507 |

**Gemini agent (Dec 14 2026).** Google introduced the new Gemini agent, an "Agent" tab in the Gemini app that keeps quick questions, ongoing plans and background errands in "one continuous conversation". It is rolling out, "ramping up over the coming days", at no cost to eligible users in the US, Canada, Australia and South Korea on Android, iOS, web, macOS and Windows, "expanding to more countries early next year". It sends a morning rundown from your inbox and calendar, stays quiet "unless something is worth the nudge", and asks for "a quick voice or 1-tap approval" before important actions such as sending messages or completing purchases; background web work runs in "hardware-isolated virtual machines" on Google Cloud's Agent Compute Engine. Individual chats stay, and Google says "Chat and Tasks will come together there too" over time, "so Gemini automatically knows what to do from your prompt without you having to flip a toggle": the Chat/Task toggle described below is set to go away inside chats, while the Agent tab is a separate surface for ongoing errands. The Task details below still describe the Task mode ([Google, Dec 14 2026](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)).

## When To Pick It

- Your life already runs on **Gmail, Docs, Slides and the rest of Google Workspace**: Google built it to integrate with those tools first-party.
- You want **schedules**: tasks can run on a schedule, and you can pause and resume a schedule from the thread. Up to 15 tasks run at once.
- You want to watch it work: it shows the plan, its progress, and the files and connected apps it used.

## When Not To Pick It

- You are in the EEA, Switzerland, the UK or Nigeria, or on a work account.
- You do not want activity retained: History must be on. Google also says "a subset of chats are reviewed by human reviewers" ([privacy hub](https://support.google.com/gemini/answer/13594961)); whether your chats train its models is a separate control.
- You want it to finish purchases or enter payment details unattended. By design it hands those steps back to you.

## Permissions And Data

Google's help page lists what it asks to confirm: sending communications, modifying your data, making purchases, submitting web forms, and signing in with Google. For passwords or payment details it pauses and asks you to **take control** of the browser. Since July 30, it can use your logged-in accounts and saved passwords "with your permission", starting in the US. Google's own risk notes are blunt: Gemini can share information from your chats, connected apps and Personal Intelligence **with the websites it visits**, and with local Chrome it has access to every site you are signed into. Remote browser data and code-execution history can be deleted in Task settings.

## Bottom Line

The safest default for a Google-centric life — clear confirmations, visible plans, first-party Workspace access — but closed to Europe and dependent on settings that keep your activity on file.

## Sources

- [Tasks in Gemini (Google help)](https://support.google.com/gemini/answer/17094507?hl=en)
- [The next evolution of the Gemini app (Google I/O, May 19 2026)](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [Gemini Spark updates (July 30 2026)](https://blog.google/innovation-and-ai/products/gemini-app/gemini-spark-updates-july-2026/)
- [Google AI plans (US)](https://gemini.google/us/subscriptions/?hl=en)
