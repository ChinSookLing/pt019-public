# PT-019 · R58 lift lemma + R59 counterexample facts — Lean note (A03 Hesper, 2026-12-21 +08)

Status: **Lean-checked** (formal check only; PROOF status is ruled by A00 alone).

- File: `/workspace/work/leanenv/proj/PT019/TFN_R58_LIFT.lean` (copy: `/workspace/work/r58/lean/TFN_R58_LIFT.lean`)
- sha256: `40bcec18ab01a07cba2bd8bdd19c4457bbda65d97c34c1f9730ab055be0cc3d8`
- Toolchain: Lean v4.16.0, Mathlib v4.16.0. Imports (narrow): Mathlib.Algebra.Order.Field.Rat, Mathlib.Data.Int.GCD,
  Mathlib.Algebra.Order.Ring.Abs, Mathlib.Tactic.{Linarith, LinearCombination, Positivity, NormNum}.
- Compile: `export ELAN_HOME=/workspace/work/leanenv/elan; export PATH=$ELAN_HOME/bin:$PATH; cd /workspace/work/leanenv/proj && lake env lean PT019/TFN_R58_LIFT.lean`
- Result: rc=0, 0 errors, 0 warnings, 0 sorry/admit, no custom axioms (#print axioms: only propext / Classical.choice / Quot.sound; `reject_p7_speed5` uses none). ~22 s warm (cold olean load ~5 min).

## Encoding
Child time u with `D*u = k + λ`, `0<λ<1` (ℚ). Child-safe at row z (threshold 1/C): `∀ j:ℤ, 1 ≤ C*|z*u − j|`.
Blocked points: `P = r*k − D*m`, `Q = s*(k+1) − D*n`, `|P| ≤ H_r`, `|Q| ≤ H_s`, `N*H_z < D`, `H_z ≥ 0`.
⌈(r+s)/(Cg)⌉ written `(r+s+C*g−1)/(C*g)` (Int division), `g = Int.gcd r s`.

## Theorems — namespace TFN.R58
- `lam_cancel`: `s*P − r*Q + r*s = D*(r*n − s*m)` (λ cancels; eq. (4) middle).
- `side_r`: child-safe at r vs integer m, `C<N`, `N*H<D`, `λ>0` ⇒ `D ≤ C*(P + r*λ)` (eq. (3) left; the sign/"λ side" step).
- `side_s`: likewise ⇒ `D ≤ C*(−Q + s*(1−λ))` (eq. (3) right, uses `λ<1`).
- `lower_bound`: (3) ⇒ `D*(r+s) ≤ C*D*(r*n − s*m)`.
- `upper_bound`: `D*(r*n − s*m) ≤ s*H_r + r*H_s + r*s`.
- `ceil_le_of_le_mul`: `0<y`, `x ≤ y*u` ⇒ `(x+y−1)/y ≤ u`.
- `same_row_false` (case r=s): N≥5, 2≤C<N, r>0, 2r≤D, 0≤H_r,H_s, N*H<D, 0<λ<1, blocked both sides, child-safe at r ⇒ False (no criterion needed).
- `lift_pair_criterion` (MAIN, any r,s>0, incl. r=s): 2≤C<N, D≥2, hypotheses above, child-safe at r and s, and
  criterion (2) `r*s + s*H_r + r*H_s < D*g*((r+s+C*g−1)/(C*g))` ⇒ False.
  (Proof: g ∣ rn−sm, rn−sm>0, D*g*⌈(r+s)/(Cg)⌉ ≤ D(rn−sm) ≤ upper.)
- `lift_rows`: combined form: hypotheses incl. N≥5, 2r≤D, 2s≤D and `r ≠ s → criterion(2)` ⇒ False.

## Theorems — namespace TFN.R59 (cert idx 145: V=(1,4,5,6,7,11), D=18, N=7, Z={1,4,5,6,7}, C=6, u*=13/36, p∈{6,7})
Defs: `fold x D = min (x % D) ((−x) % D)`, `Hz z D N = gcd(z,D)*((D−1)/(N*gcd(z,D)))`, `accepts z p D N := D ≤ N*fold(z*p) D`.
- `fold_6_6`: [6·6]_18 = 0. `fold_5_7`: [5·7]_18 = 1. `N_fold_5_7`: 7·[5·7]_18 = 7.
- `reject_p6_speed6`: ¬accepts 6 6 18 7. `reject_p7_speed5`: ¬accepts 5 7 18 7.
- `H6`: H_6 = 0. `H5`: H_5 = 2. `blocked_by_H`: [36]_18 ≤ H_6 ∧ [35]_18 ≤ H_5.
- `criterion_values_6_5`: LHS = 42, RHS = 36. `criterion_fails_6_5`: ¬(42 < 36) i.e. (2) fails for (6,5).
- `coverage` (optional item, done): ∀ x∈ℚ, 0≤x<13/36 ⇒ ∃ (z,n) ∈ [(1,0),(6,1),(5,1),(4,1),(7,2),(6,2)], 6|zx−n| < 1.

## Remarks / discrepancies
- Brief said "[5*7]_18 = 7"; with R58-E's fold [x]_D = min(x mod D, −x mod D) the value is 1 (35 ≡ 17, fold 1);
  the number 7 is N·[5·7]_18 = 7 < 18 (slack −11 in certificates.jsonl idx 145). Formalized both.
- Coverage is over ℚ (rational x), not ℝ; R59-E's "includes all irrational times" is not covered here.
- `lift_pair_criterion` does not need N≥5 or 2r,2s≤D (only the r=s branch without criterion does).

## GAP
None within the brief (all requested parts closed). Not formalized: the link from the real-valued ‖zu‖ ≥ 1/C to the
integer encoding (stated directly over ℚ), and the H_z ⇔ "N·[zp]_D < D" equivalence in general (checked only on the
R59 instance values).
