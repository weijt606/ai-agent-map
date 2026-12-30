# OpenAI Skydive

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/openai-skydive.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](openai-skydive.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Skydive is OpenAI's real-time computer-use agent in the ChatGPT desktop app for macOS and Windows. You tell it what to do by voice or text, and it works your own computer in front of you, clicking, typing and moving between apps while you watch and steer, at what OpenAI measures as more than 10 times the speed of ChatGPT's earlier computer use.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | OpenAI |
| Route | Consumer personal agent (on your own computer, in real time) |
| Open source | No |
| Form factor | A mode of the **ChatGPT desktop app for macOS and, since Dec 18 2026, Windows**: an icon next to your profile, the same icon in the dock, or a keyboard shortcut. Voice and text can be mixed in one session. It can draw on an overlay on top of your screen (text, drawings, annotations) |
| Status | Launched **Dec 14 2026**, on macOS; "now available in the ChatGPT desktop app for Windows" on **Dec 18 2026**. The excluded regions are "soon" |
| Where it runs | **Your own computer.** The app streams a live video feed of the whole desktop to the model instead of taking screenshots in a loop; your voice goes in as audio tokens |
| Model | **GPT-6.1 Terra**, from "the GPT-6 model family": OpenAI compares Skydive with "the same model" in ChatGPT's existing computer use (GPT-6.1 Terra on the Fast tier), and its safety details are in "the Skydive appendix of the GPT-6.1 Terra system card" ([GPT-6 Astra profile](gpt-6-astra.md) for the family) |
| Access | **Pro** (all Pro plans) and **Business Premium**. Use draws on your existing ChatGPT and Codex usage limits; Pro 500 adds a "Fastest" speed tier |
| Regions | Pro: **not in the EEA, the UK or Switzerland**; Business Premium: worldwide. The [help page](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) gives the same plans and regions for Mac and Windows. A temporary trial for Plus and Business Standard ends Jan 2 2027 |
| Best for | Repetitive work across desktop apps on your computer while you watch |
| Main cost | It sees your whole screen and works only while you are at the computer |
| Official page | https://openai.com/index/meet-skydive/ |

## How It Differs From ChatGPT dots

Both are OpenAI agents inside ChatGPT, but they sit at opposite ends. A [dot](chatgpt-dots.md) works on its own computer in the cloud, keeps track of a responsibility over days and follows up when it decides to. Skydive works **on your computer, now, while you watch**: it is a faster way to operate the software you already have, including teaching you, since it can circle where to click. It "will often start working on the first step of a task while you're still describing the full request".

On speed, OpenAI reports response time 17 times faster at the Default tier and 26 times at Fastest than the same model in ChatGPT's existing computer use (GPT-6.1 Terra on the Fast tier), and on OSWorld 2.1 "around 2 minutes per task compared to 11 minutes before", with accuracy "similar". Vendor-reported.

## When To Pick It

- You do repetitive work across desktop apps and want to describe it rather than click through it, while keeping your eyes on it.
- You are learning unfamiliar software and want an agent that shows you on screen where things are.
- You are already on Business Premium, or on Pro outside the EEA, the UK and Switzerland.

## When Not To Pick It

- You want work done while you are away. Skydive works in front of you on your machine; for background errands look at [ChatGPT dots](chatgpt-dots.md), [Gemini Task](gemini-task.md) or [Claude (Cowork)](claude-cowork.md).
- You are on Pro in the EEA, the UK or Switzerland.
- You are not comfortable giving an agent continuous sight of your whole screen.

## Permissions And Data

The agent sees your whole desktop for as long as a session runs. OpenAI says it does not save images or video of your screen or audio from your microphone during use of the Skydive app "for any reason", but may retain a transcript of what was prompted or said, a text summary of what was on screen and a record of Skydive's actions **if its safety checks flag a concern**. Safeguards check what Skydive is about to say or do in real time and can block an action before it happens. It "will always prioritize user inputs over agent inputs", so moving your mouse takes control, and it will "ask for your review and pause for a few seconds before taking certain actions, like sending a message or permanently deleting files". You stop it with the on-screen button, by pressing Escape twice, or with the start shortcut.

## Bottom Line

OpenAI calls it "the fastest way for AI to operate a computer": an agent that works your own desktop while you watch, rather than one you wait on. The ceiling is set by your apps: OpenAI notes it "still has to wait for apps and websites to respond". Evaluate it if you are on Business Premium, or on Pro outside the EEA, the UK and Switzerland; for anything you want done while you are away, the cloud agents on the [personal agents](../comparisons/personal-agents.md) page are the better fit.

## Sources

- [Meet Skydive (OpenAI, Dec 14 2026, updated Dec 18)](https://openai.com/index/meet-skydive/)
