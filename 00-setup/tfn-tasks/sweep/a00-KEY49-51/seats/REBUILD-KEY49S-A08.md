# PT-019 · KEY-49S Non-Author Lean 4.16.0 Double-Rebuild Report (A08 Puck)

- Timestamp: 2026-12-28 12:26 ()
- Toolchain: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)` (`/workspace/lean-4.16.0/bin/lean`)
- Overall verdict: **1/1 PASS x2** · **23/23 `#print axioms` clean** · **0 warnings** · **0 `sorryAx`** · **0 `native_decide`** · byte-identical `.olean` across both runs.
- `终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账`

## A00K49S.lean
- Source SHA-256: `ddf8dfe9857ae51e07e9bdba4f61fb51d329dfadb36abf908031102be4d5b4fd` (10382 B)
- Verdict: **PASS x2** (exit codes `0` / `0`, stdout/stderr identical, `.olean` byte-identical: `237bb1a1fa08e93fd0027d1c4693eb4c2f5f2c415f7ef0c3130f14fd546a2ef8`)
- Warnings / `sorry` / forbidden axioms: **0**
- `#print axioms` declarations: **23** (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K49S.endpoint_read' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49S.endpoint_failure' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49S.one_choice' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49S.opposite_contacts' depends on axioms: [propext, Quot.sound]
'A00K49S.contact_cost' depends on axioms: [propext, Quot.sound]
'A00K49S.reflection_cost' depends on axioms: [propext, Quot.sound]
'A00K49S.forced' depends on axioms: [propext, Quot.sound]
'A00K49S.row_at_one' depends on axioms: [propext, Quot.sound]
'A00K49S.labelled_iff' depends on axioms: [propext, Quot.sound]
'A00K49S.ordinary' depends on axioms: [propext, Quot.sound]
'A00K49S.extra_row' depends on axioms: [propext, Quot.sound]
'A00K49S.not_two' depends on axioms: [propext, Quot.sound]
'A00K49S.three_exclusion' depends on axioms: [propext, Quot.sound]
'A00K49S.fastest_standard' depends on axioms: [propext, Quot.sound]
'A00K49S.fastest_alt' depends on axioms: [propext, Quot.sound]
'A00K49S.boundary_identity' depends on axioms: [propext, Quot.sound]
'A00K49S.guard_boundary' depends on axioms: [propext, Quot.sound]
'A00K49S.boundary_guard' depends on axioms: [propext, Quot.sound]
'A00K49S.short_pair' depends on axioms: [propext, Quot.sound]
'A00K49S.forced_long' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49S.actual_face' depends on axioms: [propext, Quot.sound]
'A00K49S.even_no_edge' depends on axioms: [propext, Quot.sound]
'A00K49S.all_even_block' depends on axioms: [propext, Quot.sound]
```
