# CLI-Anything

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/cli-anything.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](cli-anything.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: CLI-Anything is an HKUDS-built framework that auto-generates Click-based command-line interfaces for software whose source code is available — its premise is "tomorrow's users will be agents," so it rewrites human-designed apps into agent-native CLIs.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | HKUDS (Data Intelligence Lab, University of Hong Kong) |
| Route | Runtime and tools — agent-native software bridge |
| Open source | Yes (Apache-2.0) |
| Best for | Teams who need agents to control software without exposed APIs — creative tools, office suites, scientific apps |
| Main cost | Generated CLIs need ongoing maintenance as upstream apps evolve; the pipeline is novel and still maturing |
| GitHub repo | https://github.com/HKUDS/CLI-Anything |

## When To Pick It

- You need an agent to drive software like Blender, GIMP, LibreOffice, QGIS, FreeCAD, ComfyUI, or Calibre, and you don't want to script GUI automation.
- You prefer structured CLI control (JSON output, `--help` introspection, REPL mode) over brittle screen-scraping.
- You will check **CLI-Hub** first: `pip install cli-anything-hub`, then `cli-hub search`. Its registry lists 79 ready-made CLIs (2026-12-27). If yours is missing, the 7-phase pipeline (analyze → design → implement → plan tests → write tests → document → publish) generates one.
- You want each generated CLI to be an installable Python package with a SKILL.md an agent can read.

## When Not To Pick It

- The software you want agents to drive already has a solid API or CLI — use that directly.
- The value is in live visual interaction, such as real-time games or hand-tuned visual work.
- You want a polished, production-hardened product. CLI-Anything is academic-group infrastructure with about 2,460 tests by its own README but is still maturing.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| CLI auto-generation | Very strong | 7-phase pipeline, Click-based outputs with REPL and JSON output modes |
| Coverage breadth | Strong | 79 CLIs in its registry |
| Agent surface | Strong | `--help` introspection, `--json` output, structured errors, SKILL.md docs |
| Maintenance over time | Open question | Generated CLIs need re-validation as upstream apps evolve |
| Productionization | Medium | Apache-2.0 with HKUDS academic ownership rather than a vendor |

## Operating Cost

Complexity is Medium to High. Generation runs inside a coding agent, needs a strong model, and works from source code; results are weaker when only binaries are available. You run the pipeline once per target application, but each generated CLI is its own artifact you maintain forward. The trade is well-suited to "I need agents to drive this complex desktop application reliably" and over-engineered for "I need to call this REST API."

## Bottom Line

CLI-Anything inverts the usual framing — instead of teaching agents to click on GUIs, it rewrites software so agents never need to click. The 79 CLIs in its registry (creative, office, scientific, AI/ML tools) make this more than a thought experiment, and the Click + REPL + JSON output combination is a clean agent surface. The right test is whether the pipeline produces a maintainable CLI for one of your own target applications — if so, the trade against GUI automation tilts strongly toward CLI-Anything.
