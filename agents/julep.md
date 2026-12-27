# Julep

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/julep.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](julep.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Julep 3 is a Python framework for durable, auditable agent flows with enforced approval gates. It is a ground-up rewrite of the old hosted Julep, still a release candidate, with no commits to main since July 2026.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Julep AI, Inc. |
| Route | Durable agent framework in Python |
| Open source | Yes, Apache 2.0 |
| Status | Release candidate; the last commit on main is from July 29, 2026 (checked December 27, 2026) |
| Best for | Python teams that want replayable flows with approval gates checked at deploy time, and accept pre-release software |
| Main cost | Pre-release and quiet for five months, and you run everything yourself |
| GitHub repo | https://github.com/julep-ai/julep |

## Two Products, One Name

Older articles describe **Julep v1**, a hosted platform with a REST API and YAML tasks. That code is frozen on the `v1` branch. **Julep 3** is a different product: a framework you install and run. The project says there is [no migration path](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/coming-from-v1.mdx) between them. A plain `pip install julep` still installs the 2.x line; version 3 needs `pip install --pre julep`. The old website, julep.ai, now forwards to a different product.

## When To Pick It

- You want agent flows as Python code (`@flow`) that can crash, resume and retry.
- You want approval that cannot be forgotten: a strict deploy rejects a flow in which a dangerous tool has no human gate before it.
- You already run Temporal, or have a Postgres database that DBOS can use.

## When Not To Pick It

- You need a stable release or active maintenance.
- You want a hosted service. Nobody hosts Julep 3 for you.
- You do not write Python. For a mature alternative on the same idea, see [LangGraph](langgraph.md) or [Pydantic AI](pydantic-ai.md).

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Durable workflows | Strong | Runs locally, on Temporal, or on DBOS with your own Postgres |
| Human approval | Very strong | Gates are checked before deployment |
| Memory | Medium | Sessions carry state between turns; production needs a durable session store |
| Deployment control | Strong | Self-run only, with an optional self-hosted control plane |
| Maturity | Weak | Release candidate with no recent commits |

## Operating Cost

Complexity is Medium for a local trial and High in production, where you operate Temporal or Postgres, and the control plane if you use it.

## Bottom Line

The design is worth reading if approval and audit matter to you. For a system that has to run in production today, choose something with a stable release and current maintenance.

## Sources

- [Julep README](https://github.com/julep-ai/julep) · [Coming from Julep v1](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/coming-from-v1.mdx) · [Capabilities and safety](https://github.com/julep-ai/julep/blob/main/docs-site/content/docs/guides/capabilities-and-safety.md) · [PyPI](https://pypi.org/project/julep/)
