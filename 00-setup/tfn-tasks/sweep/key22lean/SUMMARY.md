# PT-019 KEY-22 — Lean formalisation of the Σ-bound descent (A03 Hesper, 2026-12-27 +08)

**Result: COMPILED.** Lean 4.16.0, core only (no Mathlib), no sorry / native_decide / axiom / admit.
`#print axioms` for every new theorem: only `propext`, `Classical.choice`, `Quot.sound` (27 new reports; 3 use only propext, 15 propext+Quot.sound, 9 all three).
Replay: `LEAN=…/lean ./replay.sh` (compiles 10 modules, cmp-checks the axiom logs, ~22 s).

## Main theorem (Key22.lean)
```
theorem GateB.descend_sum {m} {W : List Nat} (pm : 2≤m) (len : W.length=m) (pos : Pos W)
    (pr : Primitive W) (big : (half m)^(m-1) < W.sum) :
    ∃ C : List Nat, C.length+1=m ∧ Pos C ∧ ∃ D : Nat, 0<D ∧
      ∃ f : Nat → Nat → Nat, ∀ a d, Safe m C a d → Safe (m+1) W (f a d) (D*d)
```
m=N−1, half m = N(N−1)/2 = Q, so the hypothesis is Σ|w| > (N(N−1)/2)^(N−2) = H. C is the (N−2)-row nonzero child (absolute values, not divided by its gcd); the child is fixed before any child time; every D3-valid child time a/d (threshold 1/m, equality allowed) lifts to a D3-valid parent time at threshold 1/N (closed, equality allowed — as KEY-22 claims). Same shape as KEY-12B `descent`/`height_gate`, with W.sum instead of max.
Corollaries proven: `extend_sum` (AllRows (m−1) + Σ-box ⇒ AllRows m), `minimal_sum` (least-row counterexample has primitive reduction with Σ ≤ H), `all_iff_sum` ((∀m AllRows m) ⟺ (∀m SumSmall m), SumSmall = primitive tables with Σ ≤ H).

## Modules
- Reused **unchanged** from KEY-12B (byte-identical): Merge12, DistanceB, BoxesB, SelectB, ReturnB, GateB, InductB (Safe/fold/rnd/residue/read_nearest/signed_lower, charge pigeonhole, min_rat, Primitive/reduce/unscale/AllRows/empty).
- New `Lift22.lean` (§3): `id22` identity, `dev22` deviation with **closed** error Q|U| ≤ D, `arith22` (2Q=m(m+1) ⇒ closed 1/(m+1)), `Approx` structure, `return22` lift, `pick22` (two smallest distinct ratios s/w, mediant P=w_i+w_j, R=s_i+s_j, C_k=R w_k−P s_k ≠ 0, C_i=−C_j, delete j).
- New `Find22.lean` (§1–2): labels (i,a), a<w_i, all rows incl. duplicates, asymmetric rounding y_k (first zero at i), `X_bounds`, `X_self`, base-Q code, `collide22`, `prim_idx`, `find22` (collision ⇒ α=b/D, D=Q w_i w_i', closed error 1/Q, and s not proportional to W).
- New `Key22.lean`: list↔index glue, `two_half`, dedup (equal speeds ⇒ equal s since Q≥3), assembly.

## Where (a) failed and how (b) was done
(a) KEY-12B's proof does **not** transfer directly: its pigeonhole uses the M multiples a/M of the max row (needs M > H) and an exact row (U_M=0, strict Q|U|<M). Σ>H gives neither. So the md's own construction was formalised.
(b) Two harmless deviations from the md's wording (same mathematics, no gap):
1. Counting: instead of "kernel u·ρ≡0 has Q^(m−1) elements", Lean pigeonholes S·Q pairs (label, shift j<Q) ↦ (y−jW) mod Q ∈ (Z/Q)^m. Same label & j≠j' is impossible because (j−j')W≡0 (mod Q) forces Q|(j−j') by primitivity. This is equivalent to the md's kernel partition and needs no Bézout vector.
2. Non-proportionality: proved without u. If s∝W then E=Q(αW−s)… is ∝W; E_i ≥ 0 (x_i=0) and E_{i'} ≤ 0 (x'_{i'}=0) force E=0, so x=x', same first zero ⇒ i=i', then w_i | (a−a')w_k for all k ⇒ a=a' by primitivity ⇒ same label, contradiction.
Small point the md leaves implicit: duplicate rows (md indexes s per row). Lean uses s per value; two rows with equal speed get equal s because |Δs| ≤ 2/Q < 1 (Q≥3, i.e. N≥3). No other gap found in §1–3. Equality at the parent really occurs (82 numeric hits below), so the closed threshold is necessary, as the md says (its N=3 example).

Not formalised: md §5 (prime accounting / AM–GM pack lemma) — it is not part of the descent. Hand check of its logic: sound (k+1 listed primes exceed H ⇒ ≤k per row; count (k−1)m+r ⇒ ≥r rows with k; AM–GM on those r rows gives Σ>H). Table numbers not recomputed (needs the packs in expected.json). md §3's bound |C_k| ≤ 4max/Q not used or checked.

## Numeric test (own Python, num22.py; exact ints/Fractions, numpy only for child-time screening)
Random primitive tables with max ≤ H < Σ (10% with a duplicated row, 10% near-boundary), N=4..7: md §1 labels in row order, first ρ-collision among the first H+1 labels, §2 s, α, |e|≤1/Q asserted, §3 adjacent ratios, C nonzero, C_i=−C_j asserted. Child times: all reduced a/d, d ≤ 200, D3 at 1/m (deleted row included). Lift: up to 40 equality-child times + 40 others per table (all of them when ≤40), parent D3 at 1/N exact.

| N | tables | dup-row tables | valid child times (d≤200) | lifts checked | child-equality lifts | parent equality | fails | max labels used |
|---|---|---|---|---|---|---|---|---|
| 4 | 7,000 | 891 | 11,536,272 | 281,642 | 36,170 | 47 | 0 | 37 |
| 5 | 6,000 | 519 | 10,185,774 | 418,424 | 183,536 | 35 | 0 | 831 |
| 6 | 5,000 | 502 | 8,595,187 | 354,842 | 159,871 | 0 | 0 | 24,055 |
| 7 | 3,721 | 362 | 6,342,101 | 224,234 | 77,241 | 0 | 0 | 1,351,660 |
| all | **21,721** | 2,274 | 36,659,334 | **1,279,142** | 456,818 | 82 | **0** | — |
Every table found a collision (none exhausted) and had ≥1 valid child time with d ≤ 200. Per-seed outputs num/*.json, totals num/SUMMARY.txt.

Status: KEY-22 descent = Lean-checked (A03 formalisation, non-author). WHY OPEN · TF-N OPEN (remaining: all primitive tables with Σ ≤ H, every N).
