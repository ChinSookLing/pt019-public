# PT-019 N=8 Lean route (Tuzi 2026-12-22 08:34: "先把八人這條走 Lean")
Source: R65 A00 FINAL v2 d73cad75 (§1.1 descent, §2.1 L0, §3 8p grid, §3.2 assembly).
Skeleton: /workspace/work/leanenv/proj/PT019/TF8_SKELETON.lean (compiles, 4 sorry; ~6 min with Mathlib imports).
Milestones:
 M1 DONE 08:43 statements compile.
 M2 grid8 checker + soundness; native_decide (axiom Lean.ofReduceBool, report).
    Speed: core-Lean compiled prototype (Nat bitsets) p=131 stage-p count 742 in 9.5 s (matches C++); est. 40-60 min all 23 primes.
    Soundness plan: Fail_{2m}(y) => Fail_m(y mod m); invariance under permutation/negation/unit scaling;
    verified enumerator forallSorted with accumulated bitset invariant; lifts p->2p->4p->8p canonical re-sort.
 M3 invariance lemmas; M4 prime assignment (decide); M5 descent (pigeonhole N-2 dims + rational readback);
 M6 L0 N=3..7 (19/11 primes, D=Np, 14p) + strong induction.
Work dir: /workspace/work/lean8 (Proto.lean speed test; compile: lean -c X.c X.lean; leanc -O3).
## 09:21 status
 M4 DONE: PT019/TF8_M4.lean (Mathlib) prime_assignment, compiled clean 4m08s; native_decide used once (no_two_disjoint4).
 M2 DONE (proof): M2d.lean core-only, 0 sorry: fold lemmas; fails_of_fails_double; perm/fold invariance; choices_perm (Perm.rec);
    bitsOf/testBit; enumC_complete; covers_base (mergeSort); covers_double; gridCheck p; grid_core_of_check.
    Compiled exe G.lean: gridCheck 131 = true (20 s user). native_decide N131.lean timing in progress.
 Next: M3 Int bridge (odd anchor inverse mod 8p) ; run gridCheck for 23 primes (K11 or sandbox bg); M5 descent; M6 L0 + induction.
## 09:26
 M3 DONE: PT019/TF8_M3.lean grid8_int (odd anchor unit via ZMod.unitOfCoprime; castHom to ZMod p for p∤w), 0 sorry, imports PT019.TF8Grid (olean built by `lake env lean PT019/TF8Grid.lean -o .lake/build/lib/PT019/TF8Grid.olean`).
 native_decide gridCheck 131 interpreted: 3m41s, axioms [propext, Lean.ofReduceBool, Quot.sound].
 Precompiled package /workspace/work/tf8grid (precompileModules=true) build test p=131 running.
 Est. interpreted total ~25-30 h (p=251 ~2.7 h); precompiled ~10x faster.
 Remaining: M5 descent (pigeonhole b^{N-2} boxes, z, h, w=Av+Ba, readback 1/(N-1)-1/(2b)=1/N); M6 L0 for N=3..7 (general lift by factor k: choices fold_{kd}(f+jd), j<k; explicit anchor rows; exclusion all-rows-share-prime-of-N) + E_2 + induction.
## 10:55
 M5 DONE: PT019/TF8_M5a (dz, Lipschitz, readback), TF8_M5b (box principle), TF8_M5c (descent for general N=m+2; hyp Ehyp(m+1), Bezout primitivity, b^m < max) — 0 sorry.
 Grid builds: precompiled lake /workspace/work/tf8grid, resumable `lake build` (20-min bg limit; P131,P193,P199,P233..P251 done by 10:35).
 M6 plan: generalized checker (explicit rows incl. anchor 1, threshold N, lift factor k: choices fold_{kd}(f+jd), j<k; top-level exclusion: all rows divisible by some prime q|N);
   unit-lift via CRT for D=Np / 14p; prime assignment N≤6 (≤2 seeds per row, 11 primes) and N=7 (≤3 per row, 19 primes) by card;
   E_2 direct (t=1/(2x)); assembly: gcd normalisation, Bezout, sorted Fin enumeration, monotone thresholds.
## 11:15
 ALL PIECES WRITTEN, 0 sorry: M6a (dz_frac, bezout_finset, prime_avoid), M6b (gridN_int, CRT unit), M6c (Exact/Ehyp, gcd normalisation, exact_core = descent | oracle), M6d (oracleN), TF8_FinalGrids (grids8 ×23, gridsL3..L7, oracle3..8), TF8_FinalT (exact0..8, E8 : Ehyp 8).
 native_decide modules in /workspace/work/tf8grid: P×23 DONE, L3..L6 ×44 DONE, L7 ×19 building (slow, ~5 min each, 2 cores).
 Test without L7: oracle3..6, oracle8 compile; axioms [propext, Classical.choice, Lean.ofReduceBool, Quot.sound].
