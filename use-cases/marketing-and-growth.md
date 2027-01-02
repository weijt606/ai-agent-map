# AI Agents for Marketing and Growth

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/use-cases/marketing-and-growth.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](marketing-and-growth.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**Let an agent check and draft first, and only then consider giving it your accounts**.

This guide picks agents, apps, skills and official connectors by task. They cover some of the go-to-market (GTM) work an agent can help with. Checked on 2027-01-02.

## Four Different Things

| Type | What it is | What you need |
| --- | --- | --- |
| Agent | Takes a task and works through it by itself | An account with the vendor, and often its platform |
| App | Separate software that does a fixed job, not an agent | Host it yourself, or sign up |
| Skill | Instructions that teach an agent a way of working, some with scripts | An agent first, such as [Claude Code](../agents/claude-code.md) |
| Official connector | Lets your agent read from and write to a platform | An agent first, then access to your account |

## Start From Your Question

| Your situation | Look at first |
| --- | --- |
| Just starting out, unsure what comes first | Marketing Skills; GTM Cofounder if you build developer tools or AI products |
| You want your site to be found | Claude SEO |
| You want to know whether AI answers mention you | Elmo |
| You want to know whether your pages are easy for AI to cite | GEO-SEO Claude |
| A marketing team writing together | Jasper |
| You publish on Chinese social media | Self-media content workflow |
| Ad spend is hard to explain | Ask Advisor for Google only, Claude Ads for several platforms |
| You already manage customers in HubSpot | HubSpot Prospecting agent |

## SEO and AI Search

| Name and type | What it helps with | Know first |
| --- | --- | --- |
| [Claude SEO](https://github.com/AgriciDaniel/claude-seo)<br>Skill ([MIT](https://github.com/AgriciDaniel/claude-seo/blob/HEAD/LICENSE)) | Audits a site from its address and lists what to fix by importance, AI search included | Built for Claude Code, with limited, untested Codex support. It has a paid partnership with the data provider DataForSEO but works without it |
| [GEO-SEO Claude](https://github.com/zubair-trabzada/geo-seo-claude)<br>Skill ([MIT](https://github.com/zubair-trabzada/geo-seo-claude/blob/HEAD/LICENSE)) | Estimates how easily AI search tools such as ChatGPT and Perplexity could cite your site. It does not record their actual answers | Needs Claude Code. Most market figures in its README name no source. Its scores are not real rankings |
| [Elmo](https://github.com/elmohq/elmo)<br>App ([MIT](https://github.com/elmohq/elmo/blob/HEAD/LICENSE.md)) | Records over time whether AI answers mention your brand | Host it yourself in Docker or use the maker's paid cloud. The recommended self-hosted set-up needs keys from two outside services, one of which scrapes AI apps. The README lists sponsors and appears to use a referral link |

## Content and Social Media

| Name and type | What it helps with | Know first |
| --- | --- | --- |
| [Jasper](https://www.jasper.ai/agents)<br>Agent (closed source) | A set of agents for marketing teams: content, campaigns and research, written to your brand rules | Needs a Jasper account. Approval steps are configurable, so set one before anything is published |
| [Claude Blog](https://github.com/AgriciDaniel/claude-blog)<br>Skill ([MIT](https://github.com/AgriciDaniel/claude-blog/blob/HEAD/LICENSE)) | Researches and writes a blog post, checks its claims against the cited sources, and holds it back if it falls short | For Claude Code. Images and narration use a paid API. It has a paid partnership with DataForSEO. Check the facts yourself before publishing |
| [Self-media content workflow](https://github.com/yanhua1010/self-media-content-workflow)<br>Skill ([MIT](https://github.com/yanhua1010/self-media-content-workflow/blob/HEAD/LICENSE)) | The full process for Chinese social media, from topics to publishing, on Xiaohongshu, WeChat, Douyin and others | Makes drafts by default and asks before publishing. The author states that risks such as suspension are yours. The README has a referral link |

## Advertising

| Name and type | What it helps with | Know first |
| --- | --- | --- |
| [Ask Advisor](https://support.google.com/google-ads/answer/16574983)<br>Agent (closed source) | An assistant inside Google Ads. It finds problems, explains changes in results and can apply fixes you approve | In beta, for eligible accounts only, and not in manager (MCC) accounts. It comes from the company selling the ads, so judge advice to spend more for yourself |
| [Meta Ads MCP](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview)<br>Official connector (closed source) | Lets agents such as Claude Code and ChatGPT read Meta ad data and create or edit ads | It is not an agent: you connect it to your own. [Permissions](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started) separate reading from managing. Start with `ads_read` and leave out `ads_management` |
| [Paid Ads (Claude Ads)](https://github.com/AgriciDaniel/claude-ads)<br>Skill ([MIT](https://github.com/AgriciDaniel/claude-ads/blob/HEAD/LICENSE)) | Reads exported ad account data and finds waste and faults, across 12 platforms | Google and Meta get the deepest checks. The README says it is read-only by default and asks before changing an account. You can try it with exported files first, without connecting an account |

## App Stores

| Name and type | What it helps with | Know first |
| --- | --- | --- |
| [ASO Skills](https://github.com/appeeky/aso-skills)<br>Skill ([MIT](https://github.com/appeeky/aso-skills/blob/HEAD/LICENSE)) | Keywords, titles, descriptions, competitors and reviews for the App Store and Google Play | The general advice works without a connection. Live data and some skills need an account with its maker, Appeeky, and live data uses credits |

## Positioning, Customers and Sales

| Name and type | What it helps with | Know first |
| --- | --- | --- |
| [HubSpot Prospecting agent](https://www.hubspot.com/products/sales/ai-prospecting-agent)<br>Agent (closed source) | Researches accounts, finds contacts and drafts outreach email inside HubSpot | Suits teams already on HubSpot, and it uses HubSpot Credits. You can review email before it goes out or switch to sending without review; we suggest keeping the review |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills)<br>Skill ([MIT](https://github.com/coreyhaines31/marketingskills/blob/HEAD/LICENSE)) | A general marketing toolbox: copy, conversion, SEO, analytics and ads | The README lists paying partners. You can use other tools instead |
| [Aaron Marketing Skills](https://github.com/aaron-he-zhu/aaron-marketing-skills)<br>Skill ([Apache-2.0](https://github.com/aaron-he-zhu/aaron-marketing-skills/blob/HEAD/LICENSE)) | Seven marketing disciplines, each in stages. Suits teams that want a full process | There are 120 skills, so choose one discipline first. Without connected tools you paste in the data yourself |
| [GTM Cofounder](https://github.com/AIDevGTM/gtm-cofounder)<br>Skill ([MIT](https://github.com/AIDevGTM/gtm-cofounder/blob/HEAD/LICENSE)) | Helps founders of developer tools and AI products decide who to sell to and how to win first customers | It gives you frameworks and a plan. Carrying it out is up to you. The author also sells GTM services |
| [GTM Cheat Codes](https://github.com/zapier/gtm-cheat-codes)<br>Skill ([MIT](https://github.com/zapier/gtm-cheat-codes/blob/HEAD/LICENSE)) | How Zapier's own teams plan campaigns, rank accounts and follow up leads | Most useful with Zapier's own services, which need an account. The main branch was last updated in June 2026 |

## Before You Connect Accounts or Send Email

- **Give the least access**: try it on exported data first. Use read-only access where you can, and approve budget changes and posts yourself.
- **Cold email is restricted by law**: many places require consent first. In Germany, advertising by email generally needs the recipient's prior express consent, businesses included. There is a narrow exception for existing customers ([section 7 of the German Unfair Competition Act, in German](https://www.gesetze-im-internet.de/uwg_2004/__7.html)).
- **Customer lists are personal data**: names and work email addresses count. For people in the EU, collecting and using them generally has to comply with the GDPR.
- **Follow platform rules**: automated posting and scraping can break a platform's terms and get an account restricted.
- **Distrust guarantees**: no tool can promise rankings, traffic or AI citations.

These are general reminders, not legal advice.

## How These Were Chosen

- These are editorial picks. They are not a complete list or a ranking, and none are paid for.
- The facts come from official pages, READMEs and licences. We did not try each one or audit its security. What a vendor says about its product is its own claim.
- We left out projects built mainly for mass cold email. Some listed skills work best with their maker's own service, and we say so in the table.
- Claude SEO, Claude Blog and Claude Ads come from the same maker. Several picks are built mainly for Claude Code. If you use another agent, check support first.
- Names and trademarks belong to their owners, and this project is not affiliated with them.
