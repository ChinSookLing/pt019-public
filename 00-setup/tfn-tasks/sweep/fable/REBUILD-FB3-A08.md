# PT-019 Non-Author Lean 4.16.0 Rebuild — Fable FB-3 & Opus RV-FB2 (A08 Puck)

- **Status**: `终端公式（TF）OPEN · WHY OPEN · SW-1 OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账`
- **Compiler**: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)` (`/workspace/lean-4.16.0/bin/lean`)
- **Date**: 2026-12-28 (MYT, UTC+8)
- **Verifier**: Puck (A08, non-author clean rebuild on box)

## 1. File SHA-256 & Zip SUMS Verification

| File | Bytes | SHA-256 | Check |
|---|---:|---|---|
| `FB3.lean` | 18307 | `a84ac3d428090c57ffc9da841cef1c9ec59d0dfc1edd1c262f171dcc64ff4e0c` | **PASS x2** |
| `PT019-FB-3-FABLE.zip` | 19963 | `bce48d3ae94c076f9e4ff3bd2140ef01aac57c8d29fda85684e06e7fb8d5fba2` | zip OK, SUMS 7/7 OK |
| `PT019-RV-FB2-Opus.zip` | 9625 | `8d7cd94215f8ba127c667ca788f0e8a8fd5c6833784aff8b67f690c2582e3855` | zip OK, SUMS 5/5 OK |

## 2. `FB3.lean` Lean 4.16.0 Double-Compile — **PASS x2**
- Exit codes: run 1 `0` (2.39s), run 2 `0` (2.31s)
- Byte-identical stdout/stderr across 2 runs: `True`
- Warnings / `Try this:` / `sorryAx`: `0`
- Non-standard axioms: `0`
- Forbidden-token scan (non-comment): `{'sorry': [3], 'admit': [], 'native_decide': [3], 'partial def': [3], 'axiom ': [3]}`
- `#print axioms` declarations (13):
```text
'FB3.parked_plus' depends on axioms: [propext, Quot.sound]
'FB3.parked_minus' depends on axioms: [propext, Quot.sound]
'FB3.parked_pass_plus' depends on axioms: [propext, Quot.sound]
'FB3.escape1' depends on axioms: [propext, Quot.sound]
'FB3.escape3' depends on axioms: [propext, Quot.sound]
'FB3.escape5' depends on axioms: [propext, Quot.sound]
'FB3.parking_escape1' depends on axioms: [propext, Quot.sound]
'FB3.parking_escape3' depends on axioms: [propext, Quot.sound]
'FB3.smooth_divides' depends on axioms: [propext, Quot.sound]
'FB3.bdry8_blocked' does not depend on any axioms
'FB3.cover8_blocked' does not depend on any axioms
'FB3.demo_parking' depends on axioms: [propext, Quot.sound]
'FB3.demo_third' depends on axioms: [propext, Quot.sound]
```
