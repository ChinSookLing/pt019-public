# PT-019 KEY-46..48 Non-Author Lean 4.16.0 Rebuild (A08 Puck)

- **Status**: `终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账`
- **Compiler**: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)` (`/workspace/lean-4.16.0/bin/lean`)
- **Date**: 2026-12-28 (MYT, UTC+8)
- **Summary**: 3/3 SHA MATCH (`True`), 3/3 **PASS x2**, byte-identical, 0 warnings, 0 `sorryAx`, **91/91** `#print axioms` clean.

| File | Bytes | SHA-256 | Match | Run 1 | Run 2 | Axioms | Warnings |
|---|---:|---|---|---:|---:|---:|---:|
| `A00K46.lean` | 14102 | `0402b572ae46d8a18a909915ec7ec21630af6524c637c6c1b2fa00b54841d182` | True | rc=0 (1.97s) | rc=0 (2.00s) | 22 | 0 |
| `A00K47.lean` | 13562 | `83e8a0b919d16d7abf61cc4debbd8230103ad9fa9ea7d1622494aae632e8d818` | True | rc=0 (3.95s) | rc=0 (3.99s) | 28 | 0 |
| `A00K48.lean` | 26099 | `866b0f055e34a69983fa3e72fec490b13d9dc4f4e8d6c886c974021d64b75a96` | True | rc=0 (5.92s) | rc=0 (5.79s) | 41 | 0 |

## `A00K46.lean` (`22` axioms)
```text
'A00K46.move' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.translate' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.adjust' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.nearest' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.split_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.align' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.merge' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.build_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.residue' depends on axioms: [propext, Quot.sound]
'A00K46.certify' depends on axioms: [propext, Quot.sound]
'A00K46.build_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.solLeft' depends on axioms: [propext, Quot.sound]
'A00K46.solRight' depends on axioms: [propext, Quot.sound]
'A00K46.solTree' depends on axioms: [propext, Quot.sound]
'A00K46.sol' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.total' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.coord' does not depend on any axioms
'A00K46.combine' depends on axioms: [propext, Quot.sound]
'A00K46.span_holds' depends on axioms: [propext]
'A00K46.ladder_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K46.ladder_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## `A00K47.lean` (`28` axioms)
```text
'A00K47.clear' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.coverCount' depends on axioms: [propext, Quot.sound]
'A00K47.ledgerBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.ledgerExit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.ratioTrans' depends on axioms: [propext, Quot.sound]
'A00K47.attain' depends on axioms: [propext, Quot.sound]
'A00K47.project' depends on axioms: [propext, Quot.sound]
'A00K47.tick' depends on axioms: [propext, Quot.sound]
'A00K47.positive_residue' depends on axioms: [propext, Quot.sound]
'A00K47.touch' depends on axioms: [propext, Quot.sound]
'A00K47.reflected' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.chain' does not depend on any axioms
'A00K47.cost64' does not depend on any axioms
'A00K47.kimi' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.pass_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.nine' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.equality64' does not depend on any axioms
'A00K47.empty_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.star_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.star_escape' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.bill_sound' depends on axioms: [propext]
'A00K47.paidExit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.local1' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.local2' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.local3' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.local4' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K47.local5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## `A00K48.lean` (`41` axioms)
```text
'A00K48.move' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.translate' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.adjust' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.nearest' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.split_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.residue' depends on axioms: [propext, Quot.sound]
'A00K48.certify' depends on axioms: [propext, Quot.sound]
'A00K48.foldedBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.representative' depends on axioms: [propext, Quot.sound]
'A00K48.signed_rep' depends on axioms: [propext, Quot.sound]
'A00K48.shortest' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.meet_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.reflect' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.phase_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.uniform_gate' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.sign_priority' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.per_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.slow_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.family_child' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.family_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.size_subset' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.box_cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.cell_range' depends on axioms: [propext, Quot.sound]
'A00K48.distinct_cells' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.prefix_hits' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.last_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.standard' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.balance' depends on axioms: [propext, Quot.sound]
'A00K48.invertible' depends on axioms: [propext, Quot.sound]
'A00K48.inverse_bound' depends on axioms: [propext, Quot.sound]
'A00K48.no_small_residue' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.away_neg' depends on axioms: [propext, Quot.sound]
'A00K48.fill_missing' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.family_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.reduced_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.contacts' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.tied_cannot_improve' depends on axioms: [propext, Quot.sound]
'A00K48.band_away' depends on axioms: [propext, Quot.sound]
'A00K48.flat_band' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.flat_max' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K48.no_flat_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
```
