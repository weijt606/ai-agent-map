# Evidence Records

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/capabilities/evidence-records.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](evidence-records.md)
[![Matrix](https://img.shields.io/badge/BACK-MATRIX-0d9488?style=for-the-badge&labelColor=0f766e)](matrix.md)

The [capability matrix](matrix.md) scores each cell as ● / ◐ / ○ / —. A bare mark ages badly: six months later nobody remembers *what edition* it applied to, *where* it was checked, or *when*. So a reader can't verify it and a maintainer can't dispute it — they can only argue.

An **evidence record** fixes that: the mark stays, but the evidence behind it is written down next to it. This page explains the format. The records themselves are in **[how memory works in 20 agents](memory-records.md)**.

> The record schema below comes from **[u/teugent](https://www.reddit.com/user/teugent)**, who raised this in the [r/AI_Agents thread](https://www.reddit.com/r/AI_Agents/comments/1v56023/).

## The Record Schema

Each cell that carries evidence is one record with these fields:

| Field | What it holds |
| --- | --- |
| `claim` | The capability being asserted, in one sentence |
| `score` | The existing mark — ● / ◐ / ○ / — (unchanged) |
| `scope` | The product edition / tier / plan the claim applies to |
| `source` | Link to where the claim is verified |
| `version` | Product version, or the date/build the claim was checked against |
| `review_date` | When this cell was last verified |
| `evidence_type` | One of `documentation` · `source` · `demo` · `benchmark` |
| `recheck_condition` | What should trigger re-verification (e.g. a new major version) |

### The one rule that makes cells resolvable: keep `evidence_type` separate from the `claim`

`documentation` only establishes **what a project advertises**. Only `source` (the code does it), a reproducible `demo`, or a `benchmark` establish **observed behavior**. A cell backed solely by `documentation` is a *claim about intent*, not a measurement — and that is fine, as long as it says so. When two people disagree about a cell, this field is what settles it: "your ● is `documentation`-only; here's a `demo` that contradicts it." Never launder a marketing page into observed behavior by omitting the field.

Evidence strength, weakest to strongest:

```
documentation  <  source  <  demo  ≈  benchmark
(advertised)      (it does)   (reproduced)  (measured)
```

## Memory Is Not One Cell

"Has memory" is the most overloaded mark on the matrix. Two projects both scored ● can behave nothing alike: one silently persists every turn forever, the other holds a scratchpad that evaporates on restart. A shared label hides exactly the difference a selector cares about.

So a memory cell decomposes into a lifecycle **sub-schema** — four questions about *actual behavior*, not a name:

| Sub-field | The question it answers |
| --- | --- |
| `what_may_be_stored` | What can be written to memory at all? |
| `what_may_enter_active_context` | Of what's stored, what can come back into the model's context? |
| `how_a_record_is_selected` | By what mechanism is a stored record chosen for recall? |
| `can_be_superseded_or_removed` | Can a record be updated, overridden, or deleted — and how? |

Compare *these four*, not the word "memory."

## Worked Example: jcode Memory Cell

This record is also an example of why records need re-checking: [jcode](../agents/jcode.md) replaced its memory recall in 2026, so its `Mem` cell went from ● to **◐** on 2026-12-27.

| Field | Value |
| --- | --- |
| `claim` | jcode stores memories in local files and has a remote model (Jev) choose which ones are relevant on each new turn. Without a connection to that service, only listing and keyword search work. |
| `score` | ◐ (present, but automatic recall depends on an outside service) |
| `scope` | jcode (`1jehuang/jcode`), default build. Automatic recall needs a Jcode subscription or a key for OpenRouter, TypeSafe or AI/ML API. |
| `source` | [Memory architecture](https://github.com/1jehuang/jcode/blob/master/docs/MEMORY_ARCHITECTURE.md); see also [memory approaches](../comparisons/memory-approaches.md) |
| `version` | The project's document dated 2026-09-19, read on 2026-12-27. |
| `review_date` | 2026-12-27 |
| `evidence_type` | **`documentation`**: from the project's own document. Not reproduced here. |
| `recheck_condition` | Re-verify on any jcode release that touches memory. Upgrade `evidence_type` to `demo` or `source` once recall is reproduced locally. |

### Memory lifecycle sub-schema for this cell

| Sub-field | Value |
| --- | --- |
| `what_may_be_stored` | Project and global memories, in local files. |
| `what_may_enter_active_context` | Memories the remote model scores above a threshold; results of an explicit list or keyword search. |
| `how_a_record_is_selected` | The remote model returns a probability for each candidate, in batches of up to 24. Embeddings are no longer used. |
| `can_be_superseded_or_removed` | Yes, per the project's document: `forget` works locally, and superseded entries are kept but inactive. |

Note how the sub-schema shows where a memory goes and how it is chosen, which the single word "memory" would have buried. That is the whole point.

## Which Marks Have A Record

| Marks | What backs them |
| --- | --- |
| Every ● for memory, plus the seven projects moved to ◐ on 2026-12-28 | A full record in [memory records](memory-records.md) |
| jcode's memory mark | The worked example above |
| All other marks | An editorial judgment based on the project's profile and its sources. No separate record |

The first plan was to give all of the roughly 850 marks a record. That was dropped on 2026-12-28: filling in dates and evidence types for marks nobody had re-read would look like proof without being proof. Memory came first because the same word covers the widest range of behavior. A record is now written when a mark changes or someone disputes it. `scripts/validate.py` fails if a ● for memory has no complete record, or if a record and its mark disagree.

## How To Add Or Dispute A Record

- **Add one:** copy the worked-example tables, fill every field, and link the matrix cell to your record's heading — e.g. `[●](memory-records.md#your-heading)`. Keep the mark visible; the link only *adds* the evidence.
- **Dispute one:** open an issue naming the cell and attaching stronger evidence. A `demo` or `source` beats `documentation`; a fresher `review_date` beats a stale one. Because the fields are explicit, the disagreement resolves on evidence instead of opinion.

Keep records lightweight — a filled record block, not a database. The goal is a cell someone can *check*, not a schema someone has to *maintain*.
