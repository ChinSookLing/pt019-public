# PT-019 · KEY-49..51 Non-Author Lean 4.16.0 Double-Rebuild Report (A08 Puck)

- Timestamp: 2026-12-28 12:11 ()
- Toolchain: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)` (`/workspace/lean-4.16.0/bin/lean`)
- Overall verdict: **3/3 PASS x2** · **53/53 `#print axioms` clean** · **0 warnings** · **0 `sorryAx`** · **0 `native_decide`** · byte-identical `.olean` across both runs.
- `终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账`

## A00K49.lean
- Source SHA-256: `675ded7f2783b52cf8b204a8d809bd9a479271b2ce7fd94a5cc1bb95492f7aa6` (5883 B, matches `SHA256SUMS-lean.txt`)
- Verdict: **PASS x2** (exit codes `0` / `0`, stdout/stderr identical, `.olean` byte-identical: `b071db7ea859007b59ebcb7f75d6092437b0a1efbbd888eaa2e2d4064a916ded`)
- Warnings / `sorry` / forbidden axioms: **0**
- `#print axioms` declarations: **12** (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K49.centre_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.reach_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.contains_strong' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.no_two_cuts' depends on axioms: [propext, Quot.sound]
'A00K49.trapped_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.one_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.get_max' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.make_envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.envelope_well' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.monotone' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.two_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K49.trap_width' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## A00K50.lean
- Source SHA-256: `938f9071961a8f6360bdf3de2389e21fe45b70a3a0c16c6bfbe1ba3f8f3ab0c8` (6284 B, matches `SHA256SUMS-lean.txt`)
- Verdict: **PASS x2** (exit codes `0` / `0`, stdout/stderr identical, `.olean` byte-identical: `884918d6437fdedb5839fa458092d3b68c8d98d25cbe8c6ab289d86bdaa84fc5`)
- Warnings / `sorry` / forbidden axioms: **0**
- `#print axioms` declarations: **16** (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K50.consecutive' depends on axioms: [propext, Quot.sound]
'A00K50.nonpositive' depends on axioms: [propext, Quot.sound]
'A00K50.unit_price' depends on axioms: [propext, Quot.sound]
'A00K50.expand_sq' depends on axioms: [propext, Quot.sound]
'A00K50.expand' depends on axioms: [propext, Quot.sound]
'A00K50.total_sub' depends on axioms: [propext, Quot.sound]
'A00K50.total_add' depends on axioms: [propext, Quot.sound]
'A00K50.total_scale' depends on axioms: [propext]
'A00K50.total_mono' depends on axioms: [propext]
'A00K50.cancellation' depends on axioms: [propext, Quot.sound]
'A00K50.weighted_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K50.raw_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K50.raw_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K50.count_law' depends on axioms: [propext]
'A00K50.dual_moments' does not depend on any axioms
'A00K50.dual_cap' depends on axioms: [propext, Quot.sound]
```

## A00K51.lean
- Source SHA-256: `555689488a3795f9fdf452118011b36b341dddc0210b270daf6bb8c3eacaf9ca` (11041 B, matches `SHA256SUMS-lean.txt`)
- Verdict: **PASS x2** (exit codes `0` / `0`, stdout/stderr identical, `.olean` byte-identical: `31e0abe8fd22d9ae00ca460ceb395e99692f126be5455d3d2e0405246ef7a74e`)
- Warnings / `sorry` / forbidden axioms: **0**
- `#print axioms` declarations: **25** (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K51.consecutive' depends on axioms: [propext, Quot.sound]
'A00K51.nonpositive' depends on axioms: [propext, Quot.sound]
'A00K51.unit_price' depends on axioms: [propext, Quot.sound]
'A00K51.expand_sq' depends on axioms: [propext, Quot.sound]
'A00K51.expand' depends on axioms: [propext, Quot.sound]
'A00K51.total_sub' depends on axioms: [propext, Quot.sound]
'A00K51.total_add' depends on axioms: [propext, Quot.sound]
'A00K51.total_scale' depends on axioms: [propext]
'A00K51.total_mono' depends on axioms: [propext]
'A00K51.raw_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.gain_le' depends on axioms: [propext, Quot.sound]
'A00K51.boosted_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.adjusted' depends on axioms: [propext, Quot.sound]
'A00K51.boosted_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.one_charge' depends on axioms: [propext, Quot.sound]
'A00K51.exact_three' depends on axioms: [propext, Quot.sound]
'A00K51.tail_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.small_denoms' does not depend on any axioms
'A00K51.at_three' does not depend on any axioms
'A00K51.positive_denom' depends on axioms: [propext, Quot.sound]
'A00K51.fine_expansion' depends on axioms: [propext, Quot.sound]
'A00K51.fine_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.fine_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K51.progression_half' does not depend on any axioms
'A00K51.strict_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
