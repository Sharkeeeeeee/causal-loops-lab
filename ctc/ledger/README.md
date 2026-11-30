# Theorem ledger

One row per definition, lemma, theorem and finding in [THEOREMS.md](../THEOREMS.md), linked to what it depends on, the code that implements it, and the tests that check it. A second table lists the published results, assumptions and open problems the rows rest on.

Last reviewed against commit `af66bc1` (2026-11-28): static checks pass, and all 26 rows with tests pass.

```text
python -B ctc/ledger/check_ledger.py                       # validate every row (static, under a second)
python -B ctc/ledger/check_ledger.py --run                 # also run each row's test classes (~15 s)
python -B ctc/ledger/check_ledger.py --impact DEF-fallback # everything that depends on an item
python -B ctc/ledger/check_ledger.py --since af66bc1       # rows whose code, tests or doc section changed
python -B ctc/ledger/check_ledger.py --graph               # Mermaid dependency graph
```

## Why

The project changes its definitions as it learns. On 2026-11-27 the paradox-world fallback moved from the D-CTC fixed point to the open loop, and Theorems 1, 3, 6 and 8 had to be reread. The ledger makes that check mechanical:

- `--impact DEF-fallback` lists the 24 rows that depend on the fallback.
- `--since <commit>` maps a diff to rows. A code or test file maps to every row that names it. A change in THEOREMS.md maps only to the rows whose section changed. Both come with their transitive dependents.
- The static check fails when a doc anchor, a function or a test class named in the ledger disappears, so renaming something without updating the ledger is caught.

## Files

| File | Content |
|---|---|
| `theorems.tsv` | 36 rows: 6 definitions, 25 proved statements, 2 proved from published results, 3 numerical findings |
| `inputs.tsv` | 38 rows: 19 published results, 12 assumptions, 7 open problems |
| `check_ledger.py` | validation, test runner, impact and diff queries (standard library only) |

### `theorems.tsv` columns

| Column | Meaning |
|---|---|
| `id` | `DEF-…` definition, `L…` lemma, `T…` theorem, `P…` proposition, `F…` numerical finding, `C…` counterexample |
| `kind`, `title` | type and a one-line statement |
| `doc_file`, `doc_anchor` | a text fragment that must occur in the doc; the row's section runs from it to the next row's anchor |
| `depends_on` | other ledger rows used in the proof or definition |
| `external`, `assumptions` | ids from `inputs.tsv` |
| `code` | `path::function` or `path::Class.method`, separated by `;` |
| `tests` | `path::TestClass`, separated by `;` |
| `status` | `definition`, `proved` (proof in THEOREMS.md, checked by tests), `proved-ext` (the proof also rests on published results not compared with their source), `numerical` (checked by computation only, no proof) |
| `scope` | the conditions under which the statement holds |
| `added` | date the row's section was first written |
| `notes` | what changed, what it supersedes, where it is used |

### `inputs.tsv` columns

| Column | Meaning |
|---|---|
| `kind` | `external` (published result), `assumption` (premise of a theorem), `open` (problem that limits a row) |
| `used_by` | ledger rows that rely on it |
| `source_check` | for published results: `read_in_full`, `partial`, `not_compared` or `classical` (textbook level) |

Three published results are marked `not_compared`: PostBQP = PP, D-CTC = PSPACE, and Deutsch's fixed point. Two of them carry Theorem 8(3). Theorem 10 adds three more: the type III structure theorem (it carries 10(3)), the split property and the Fewster–Verch measurement framework. They are the first to check against their sources before the arXiv note.

## Workflow

1. **Before changing a definition**, run `--impact` on it and reread those rows.
2. **When adding a theorem**, add its row, with its tests, in the same commit. The static check fails if a row is marked proved and lists no tests.
3. **Before a release or a hardware run**, run `--run`, then update the reviewed commit at the top of this file.
4. **For a reviewer**, `--since <last reviewed commit>` gives the list of rows to look at.

## Dependency graph

Arrows point from a row to what it depends on. Generated with `--graph`.

```mermaid
graph BT
  DEF_PPS["DEF-PPS"]
  DEF_PPS --> DEF_fallback
  DEF_fallback["DEF-fallback"]
  DEF_rule_pointer["DEF-rule-pointer"]
  DEF_rule_state["DEF-rule-state"]
  DEF_rule_mixed["DEF-rule-mixed"]
  DEF_rule_mixed --> DEF_rule_pointer
  DEF_rule_mixed --> DEF_rule_state
  DEF_past_spacetime["DEF-past-spacetime"]
  DEF_past_spacetime --> DEF_PPS
  L1["L1"]
  T0["T0"]
  T0 --> DEF_PPS
  T0 --> DEF_fallback
  T1["T1"]
  T1 --> L1
  T1 --> DEF_PPS
  T1 --> DEF_fallback
  T1Q["T1Q"]
  T1Q --> L1
  T1Q --> DEF_PPS
  T2["T2"]
  T2 --> T0
  T2 --> T1
  T2Q["T2Q"]
  T2Q --> T1Q
  T3["T3"]
  T3 --> DEF_PPS
  T3 --> DEF_fallback
  L3_1["L3.1"]
  L3_2["L3.2"]
  T3G["T3G"]
  T3G --> T3
  T3G --> L3_1
  T3G --> L3_2
  L2["L2"]
  T4["T4"]
  T4 --> L2
  T4 --> T0
  T4 --> DEF_rule_pointer
  T4a["T4a"]
  T4a --> T4
  T4a --> T0
  P4b["P4b"]
  P4b --> T0
  F4c["F4c"]
  F4c --> T4
  T5["T5"]
  T5 --> T0
  T5 --> T4
  T5 --> T4a
  T5 --> L2
  T5 --> DEF_past_spacetime
  F_GH["F-GH"]
  F_GH --> T4
  F_GH --> T5
  F_lin["F-lin"]
  F_lin --> T5
  C6["C6"]
  C6 --> T1
  C6 --> T5
  T6["T6"]
  T6 --> T4
  T6 --> T5
  L7_1["L7.1"]
  T7["T7"]
  T7 --> L7_1
  T7 --> T6
  T7 --> DEF_rule_state
  T8_1["T8.1"]
  T8_1 --> DEF_PPS
  T8_2["T8.2"]
  T8_2 --> T8_1
  T8_2 --> T6
  T8_3["T8.3"]
  T8_3 --> T8_1
  T8_3 --> T8_2
  T8_3 --> DEF_fallback
  T9["T9"]
  T9 --> T7
  T9 --> T4
  T9 --> T0
  T9 --> DEF_rule_mixed
  T10_1["T10.1"]
  T10_2["T10.2"]
  T10_2 --> DEF_PPS
  T10_2 --> DEF_fallback
  T10_2 --> DEF_rule_pointer
  T10_2 --> DEF_past_spacetime
  T10_3["T10.3"]
  T10_3 --> DEF_rule_state
  T10_3 --> DEF_rule_mixed
  P10_4["P10.4"]
  P10_4 --> T10_1
```

## Not covered yet

- The hardware experiments (THEOREMS.md, "Hardware experiments") and the other documents (PAST_PRESERVING.md, T_CTC.md, FIELD_LOOP.md, the timeless models). Add rows when their claims are cited in a paper.
- The checker confirms that the named tests exist and pass. It does not confirm that they test the stated claim. That still needs a reader.
