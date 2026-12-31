# Lean 4.16.0 compile report — Astra AB batch 4 (Sc 301–349) — A03 Hesper 2026-12-31

Toolchain: /workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean, plain `lean X.lean` (import Std only, no Mathlib). Each file compiled twice; outputs identical between runs.
Grep for sorry / admit / axiom / native_decide / ofReduceBool / unsafe / implemented_by / extern / opaque: 0 hits in all seven files.
`#print axioms` on every theorem: only propext / Quot.sound or none (no sorryAx, no Classical.choice, no Lean.ofReduceBool).

| file | author run | result |
|---|---|---|
| AB301.lean | as shipped | **FAILS** ×2: `oddFive` (line 27) `simp_all` hits max recursion depth (8 errors, one per case branch) |
| AB308.lean | as shipped | **FAILS** ×2: `drops` induction alternatives give 3/6 names where 2/5 expected; then type errors |
| AB315, AB322, AB329, AB336, AB343 | as shipped | compile ×2, rc 0, no output |
| AB301-hfix.lean | Hesper repair (oddFive: `revert h1..h5; cases a..e <;> decide`) | compiles ×2 |
| AB308-hfix.lean | Hesper repair (`drops`: `| one h => exact Int.lt_of_le_of_lt (gap _) h`, `| more _ h ih => exact Int.lt_trans (...) ih`) | compiles ×2 |
Statements in the hfix files are unchanged; only proof scripts were repaired. Author-shipped AB301/AB308 therefore do NOT compile.

## What is proved (statements)
AB301: `demand` 5 named times (352,462,528,640,495)/1760 have all A-speeds {2,6,9,12,16} at ≥1/8; `edges` consecutive differences give both B-speeds {7,20} distance ≥1/4; `oddFive` five Booleans cannot alternate around a 5-cycle; `noV8Labels` no 2-colouring of these five times respecting the rule. (Fixed instance, V8 only.)
AB308: `drops`/`noCycle` abstract: if P v ≤ Q v for all v, a chain with Q v < P u strictly decreases P, so no cycle; `strictGap` n≥4p ⇒ n ≤ 2(n−2p); `nineEndpointRange` 15,17,19 in [135/9, 5·135/9]; `nineCount` 4 ≤ required ≤ available ≤ 3 ⇒ False.
AB315: `chainCount`, `budget` (pure linear bookkeeping, all quantities given as hypotheses); `nineClear`, `nineFractions` (5/171, 2/2907, 4/135 over 43605), `nineFree` 1427 ≤ idle ≤ 1292 ⇒ False; `v8Consecutive` 8r ≤ 9, r ≥ 2 ⇒ False.
AB322: `firstThree`/`lastThree` four integer identities; `noFour` the three linear equations 15b−28a=2, 28c−12b=4, 12d−17c=1 have no integer solution; `halfTurn` 2z ≠ 2r+1; `drops`/`noReturn` strict-rank walks don't return; `sizeCheck`/`rankCheck` the listed 64 edges strictly decrease the listed 45 ranks (does NOT prove these are all transitions of the nine table).
AB329: `oneShort` low+high+1=n, low+missing=n ⇒ missing=high+1; `seven` N≥14, Q≤2k ⇒ 7Q ≤ Nk; `noSmallSingle` P≥7q, 2s≤3g, P(2g−s)<q(2g+s) ⇒ False; `excess` m=h+1, 2m≤e+l, l≤1 ⇒ 2h+1≤e; `forced` 8 V8 witness times (single active high speed + single standard speed); `gap` V8 safe on [99/480,100/480]=[33/160,5/24]; `onlyFive` only standard speed 5 active at both ends.
AB336: `shortage`, `exclusive` (k(N−q)<N with r≤k(r−q), q<r≤N impossible — the Sc 333/336 divisibility step, with r≤k(r−q) as hypothesis, not derived from r|kq), `finalBound` 3A<48B ⇒ A<16B, `million`/`millionRound` 192000000<17017h ⇒ h≥11283; `v8Shortage` 1+3+3+0<12; `v8First/Second/Point/Sides` V8 safe on [198/960,200/960], [375/960,378/960] and at 390/960=13/32.
AB343: `soleTestMiss` (5,6) safe at 1/15 (N=3); `v8Singleton` V8 safe at 13/32; `v8Ends`, `v8Length` arithmetic; `extraImpliesGap`, `rootBound` linear bookkeeping; `relayFour`, `oddGroup` 10>9+0; `odd67`/`odd73` N=6 table (180,254,311,402,1080) safe at 401/1524 and 437/1524; `ratios` n≥7 ⇒ 8n<15(n−3); `errorSlack`; `size32` S(N=32 family) < 32!31!/2^31-type constant; `multiple32` P divisible by lcm(1..32) and ≥10000·32^7·2^32.

## Universal content
No theorem quantifies over N and over all speed tables. No theorem mentions the lonely-runner predicate for a general table, minimality, real time, Farey cells, Hall, compactness, or an explicit time t=F_N(v). The few lemmas with a free N (`seven`, `noSmallSingle`, `exclusive`, `ratios`, `strictGap`, `excess`, `shortage`, `finalBound`) are linear/omega facts with the problem-specific premises supplied as hypotheses. Everything else is a fixed numeric instance checked by `decide`.
=> Lean has verified arithmetic sub-steps and fixed-table instances only. It has NOT verified any formula that "always works"; TF-N and WHY remain OPEN.
