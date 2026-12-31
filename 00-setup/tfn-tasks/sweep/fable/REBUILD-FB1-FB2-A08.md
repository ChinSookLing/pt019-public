# PT-019 Non-Author Lean 4.16.0 Rebuild — Fable FB-1 & FB-2 (A08 Puck)

- **Status**: `终端公式（TF）OPEN · WHY OPEN · SW-1 OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账`
- **Compiler**: `Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)` (`/workspace/lean-4.16.0/bin/lean`)
- **Date**: 2026-12-28 (MYT, UTC+8)
- **Verifier**: Puck (A08, non-author clean rebuild on box)

## 1. File SHA-256 & Zip SUMS Verification

| File | Bytes | SHA-256 | Check |
|---|---:|---|---|
| `FB-1-Fable.md` | 10786 | `fcf0b90aa0f2c3a926269e5b391775caa3fc0fadc856a023a9808bdaf54333f7` | OK |
| `FB1.lean` | 15529 | `7a25c53f09008b5a616eb773b7c5e4f47a1beba0cfc06377ae1a331a1bd2603a` | OK |
| `PT019-FB-1-FABLE.zip` | 16519 | `d1aa641b15f3ff5ff5fc2d9f42c471507321d08cb4cb82820edcf74fca293593` | zip OK, SUMS 6/6 OK |
| `FB-2-Fable.md` | 11992 | `70d71dc979d47da1363600f1f8087296b1689a41e89e0ee0f6a4122131837115` | OK |
| `FB2.lean` | 10424 | `b20e95bbb9964f2534c3bf5eaac65254a6c3092025a02084cc3d48f5b106d24f` | OK |
| `PT019-FB-2-FABLE.zip` | 16935 | `64549a45dee19c3159f7fc184b7d21d598462790599cf2a3adfcec20dfec30c4` | zip OK, SUMS 6/6 OK |

## 2. Lean 4.16.0 Double-Compile Results

### `FB1.lean` — **PASS x2**
- Exit codes: run 1 `0` (1.08s), run 2 `0` (1.06s)
- Byte-identical stdout/stderr across 2 runs: `True`
- Warnings / `Try this:` / `sorryAx`: `0`
- Non-standard axioms: `0`
- Forbidden-token scan (non-comment): `{'sorry': [3], 'admit': [], 'native_decide': [3], 'partial def': [], 'axiom ': [3]}`
- `#print axioms` declarations (6):
```text
'FB1.fold_pigeon' depends on axioms: [propext, Quot.sound]
'FB1.fold_escape' depends on axioms: [propext, Quot.sound]
'FB1.exposure_ineq' depends on axioms: [propext, Quot.sound]
'FB1.exposure_escape' depends on axioms: [propext, Quot.sound]
'FB1.w32_ladder' does not depend on any axioms
'FB1.demo_exposure' depends on axioms: [propext, Quot.sound]
```

### `FB2.lean` — **PASS x2**
- Exit codes: run 1 `0` (1.42s), run 2 `0` (1.42s)
- Byte-identical stdout/stderr across 2 runs: `True`
- Warnings / `Try this:` / `sorryAx`: `0`
- Non-standard axioms: `0`
- Forbidden-token scan (non-comment): `{'sorry': [3], 'admit': [], 'native_decide': [3], 'partial def': [], 'axiom ': [3]}`
- `#print axioms` declarations (8):
```text
'FB2.small_window' depends on axioms: [propext, Quot.sound]
'FB2.div_of_window_fail' depends on axioms: [propext, Quot.sound]
'FB2.heavy_row' depends on axioms: [propext, Quot.sound]
'FB2.half_divisors' depends on axioms: [propext, Quot.sound]
'FB2.half_point' depends on axioms: [propext, Quot.sound]
'FB2.half_point_coprime' depends on axioms: [propext, Quot.sound]
'FB2.half_point_demo' depends on axioms: [propext, Quot.sound]
'FB2.p8_half' does not depend on any axioms
```
