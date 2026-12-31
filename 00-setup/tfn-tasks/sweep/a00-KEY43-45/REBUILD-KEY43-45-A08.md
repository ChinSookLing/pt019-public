# PT-019 KEY-43..45 Non-Author Lean 4.16.0 Rebuild Report (A08 Puck)
- Date: 2026-12-28 09:54:55 MYT (UTC+8)
- Lean: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)`
- Method: 2 independent runs per file (`run1`, `run2`), byte-identical stdout+stderr check, SHA-256 verified against `SHA256SUMS-lean.txt`.
- Overall: **3/3 PASS** (68 `#print axioms` declarations total, 0 warnings, 0 `sorryAx`).

## `A00K43.lean` — **PASS**
- Size: 5291 B | SHA-256: `2346f95ad88c7a32eedcad8712d5e10922037431a59692250f0fa80edc1de911` (matches `SHA256SUMS-lean.txt`)
- Exit codes: run1=0, run2=0 | Byte-identical logs: `True` | Log SHA-256: `31316173ae7622233b04991537859d60d8829d55192b08f7987d61412bc6c1d9`
- Warnings/errors: `0` | `sorryAx`: `False` | `#print axioms` count: `15` (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K43.incompatible' depends on axioms: [propext, Quot.sound]
'A00K43.widen' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K43.addBack' depends on axioms: [propext]
'A00K43.pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K43.far_window' depends on axioms: [propext, Quot.sound]
'A00K43.interior' depends on axioms: [propext, Quot.sound]
'A00K43.row_sound' depends on axioms: [propext, Quot.sound]
'A00K43.first' depends on axioms: [propext, Quot.sound]
'A00K43.second' depends on axioms: [propext, Quot.sound]
'A00K43.sep24' depends on axioms: [propext, Quot.sound]
'A00K43.blocksFirst' does not depend on any axioms
'A00K43.secondWins' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K43.folded' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K43.same_end' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K43.orientation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## `A00K44.lean` — **PASS**
- Size: 9059 B | SHA-256: `10c5edb3d74de7f16ac131dacca325e37cc045377f6f6fea63992fda7c64726c` (matches `SHA256SUMS-lean.txt`)
- Exit codes: run1=0, run2=0 | Byte-identical logs: `True` | Log SHA-256: `5dd1d83a16216ebaae2e66f96bb15b9c6b898fc5aad20e34e05c39e6ea1cd358`
- Warnings/errors: `0` | `sorryAx`: `False` | `#print axioms` count: `16` (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K44.incompatible' depends on axioms: [propext, Quot.sound]
'A00K44.widen' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.far_window' depends on axioms: [propext, Quot.sound]
'A00K44.interior' depends on axioms: [propext, Quot.sound]
'A00K44.row_sound' depends on axioms: [propext, Quot.sound]
'A00K44.debit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.countExit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.alternate' depends on axioms: [propext]
'A00K44.oddExit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.farBool_sound' depends on axioms: [propext, Quot.sound]
'A00K44.sepK' depends on axioms: [propext, Quot.sound]
'A00K44.goodK' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.linkK' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.tri' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K44.kimi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## `A00K45.lean` — **PASS**
- Size: 18774 B | SHA-256: `65a11f26a5d77f63ca6da975da5406cde7635fa5e2c20f9738c8a5526884cbdd` (matches `SHA256SUMS-lean.txt`)
- Exit codes: run1=0, run2=0 | Byte-identical logs: `True` | Log SHA-256: `3db2ad458c941408de906ee3fce46f5cd5bcd20bebed6b1009c62eb1085ffccc`
- Warnings/errors: `0` | `sorryAx`: `False` | `#print axioms` count: `37` (all within `[propext, Classical.choice, Quot.sound]` or empty)

```text
'A00K45.incompatible' depends on axioms: [propext, Quot.sound]
'A00K45.widen' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.far_window' depends on axioms: [propext, Quot.sound]
'A00K45.interior' depends on axioms: [propext, Quot.sound]
'A00K45.row_sound' depends on axioms: [propext, Quot.sound]
'A00K45.margin' depends on axioms: [propext, Quot.sound]
'A00K45.restore' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.star' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.directStar' depends on axioms: [propext, Quot.sound]
'A00K45.blockedStar' depends on axioms: [propext, Quot.sound]
'A00K45.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.short6' depends on axioms: [propext, Quot.sound]
'A00K45.short16' depends on axioms: [propext, Quot.sound]
'A00K45.short17' depends on axioms: [propext, Quot.sound]
'A00K45.shortCore' depends on axioms: [propext, Quot.sound]
'A00K45.arm6' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.arm16' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.arm17' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.arm1' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.arm5' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.eight' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.direct5' depends on axioms: [propext, Quot.sound]
'A00K45.central8' depends on axioms: [propext, Quot.sound]
'A00K45.size_subset' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.forced' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.least_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.overrun' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.mandatory_mono' depends on axioms: [propext, Quot.sound]
'A00K45.mandatory_nd' depends on axioms: [propext]
'A00K45.climb7' does not depend on any axioms
'A00K45.chosen7' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.lower' depends on axioms: [propext, Quot.sound]
'A00K45.hit_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.legal_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.fixed_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K45.fixed_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
```

