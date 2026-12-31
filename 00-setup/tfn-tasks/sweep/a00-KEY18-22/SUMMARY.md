# PT-019 · KEY-18..22 (A00 Astra) — A03 Hesper processing · 2026-12-27

Status for all five: **IDEA/TEST (yellow). No green.** Astra's own Lean failed to compile in her environment this round; the packs contain JS audits and three small Lean files that the author did NOT compile.

## 1. Hashes
- outer zip `53251ecf0d9fb4c4d34e91b74fa3b466357aa6983477b14ef69d842f31c26fa8`
- KEY-18 zip `18009e769a91ff73eeb483ee0f057e5493440c7808bcf9edddd4574fae725185` (SHA256SUMS 8/8 OK)
- KEY-19 zip `20f31ea13a99fb98d5f719c5a1bf51e333dea2bbdc35703925062b1c1d499890` (8/8 OK)
- KEY-20 zip `d3bd253ae23182cbdbcffb1c6b4cce0e951602da96fcc165f4987601b23d340b` (8/8 OK)
- KEY-21 zip `7d2319f118cc281d8efb2bcaea1cfa2bbcd92100cef3e2984df03203d882db25` (3/3 OK)
- KEY-22 zip `a56ffb688012254131914bbf603b1dcf2f3da4996a5dc8636e9337ee3364b87f` (3/3 OK)
- md: 18 f2c4b873…, 19 6d1d8502…, 20 56d9b0b0…, 21 fa069d61…, 22 957a62a0…

## 2. Author audits (Node v22.24.0; all byte-identical to expected.json)
| pack | command | runtime | result |
|---|---|---|---|
| KEY-18 | `node audit.js` / `csv` / `full 367` | 0.48 s / – / 1.2 s | expected.json, intervals.csv, full-first.json all identical |
| KEY-19 | same, `full 383` | 0.55 s / 6.4 s | all identical |
| KEY-20 | same, `full 269` | 0.67 s / 9.2 s | all identical |
| KEY-21 | `node key21.js` | 1.6 s | identical (9,376 comparisons, 4,358 hits) |
| KEY-22 | `node key22.js` | 0.6 s | identical (3,389 tables, 38,763 lifts, 37 equality) |
| extra | KEY-20 `full 421` (A03 ran, not in pack) | 106 s | completeMatch true, 19,361,582 nodes, 9 rows |

## 3. Lean (4.16.0, A03 compile — the author did not compile)
- `Intervals18/19/20.lean` **as shipped: FAIL**, same error in all three at line 49 (`extract`, cons case): `function expected at ih (s + 1) hh.right ?m` — the extra argument `hi` is passed to `ih`, but `hi` is not generalized. As a result `masksN` show `sorryAx` in `#print axioms`.
- A03 one-token patch (drop the trailing ` hi`) in `A03_IntervalsNN.lean`: **all three compile rc=0** (47 s / 6 s / 15 s); `#print axioms` for K18.masks1/2/3, K19.masks1, K20.masks1 = [propext, Classical.choice, Quot.sound], no sorry. The `check*` theorems (`by decide`) passed in both runs.
- Scope: these prove only "every nonzero mask has an interval certificate of length ≥1/p_min" for the listed templates. They do not cover enumeration completeness, template matching, the ceiling read, the lift, or general N. The patch is A03's; Astra should take it into her source.
- Process note: the first (unpatched) compile ran while A03's busy check matched itself (`pgrep -f` pattern), so it may have overlapped another subagent's Lean job for ≤14 s. All later checks used `pgrep -x lean`.

## 4. A03 independent checks (own Python, exact rationals, D3 closed threshold 1/N) — **0 failures anywhere**
### KEY-18/19/20 (author `read` used as a black box through a stdin wrapper `lib.js`; every returned time re-checked by A03's own D3)
| N | set | tables | branches | fails |
|---|---|---:|---|---:|
| 8 | exhaustive nondecreasing primitive, max ≤12 | 30,911 | grid 30,909 · exact 2 | 0 |
| 8 | exhaustive, max ≤20 | 645,482 | grid 645,479 · exact 3 | 0 |
| 8 | random signed ≤1e9 | 20,000 | grid (p=367/379/383) | 0 |
| 8 | forced: ≡ scaled/permuted/signed template mod 367, lifts up to 1e30 | 20,000 | shift 20,000 | 0 |
| 8 | forced at 2nd prime 379 (row divisible by 367) | 5,000 | shift | 0 |
| 9 | exhaustive max ≤12 / ≤16 | 74,129 / 483,340 | grid + 1 exact | 0 |
| 9 | random ≤1e12 / forced mod 383 / forced at 389 | 20,000 / 20,000 / 5,000 | grid / shift / shift | 0 |
| 10 | exhaustive max ≤11 / ≤14 | 91,598 / 492,185 | grid + 1 exact | 0 |
| 10 | random ≤1e13 / forced mod 269 / forced at 367 | 20,000 / 20,000 / 5,000 | grid / shift / shift | 0 |
- KEY-17 survivor (1,16,17,19,21,23,30): solved, p=367, grid branch, t=55/367, D3 PASS (min folded numerator 54, 8·54=432>367), as in the md.
- No `unclassified` result anywhere.
- intervals.csv re-checked with exact rationals: 189/127/255 rows, every nonzero mask present, every row safe on the whole closed segment, shortest 1/84, 1/84, 1/112 (KEY-18), 5/432 (KEY-19), 1/180 (KEY-20), each ≥1/p for the first prime.
- Caveat: small exhaustive tables are almost all solved on the prime grid (p is larger than the heights). The shift formula is exercised by the forced families (70,000 shift reads, 0 failures).
- **What is PARTIAL in KEY-20:** the per-prime completeness premise (C), meaning every minimal cover with ≤9 folded classes is one of the 9 standard anchors. It is proved by full enumeration only for p=269 (author), and now p=421 (A03 ran the author's enumerator: completeMatch). For the other 52 listed primes there is only the Qwen raw-row file (486 rows = 54×9, rawChecked true). That shows the listed rows are covers; it does not show there are no other covers. KEY-22's packs need 37 more primes beyond 269 (pack 421…797, now 1/37 done; or pack 269…769, now 2/38 done). At ~106 s for p=421, growing with p, all.sh is roughly a multi-hour job, best run on CI.

### KEY-21 (shared time formula)
- The formula: for an ordered, sign-chosen primitive table u aligned with a template D (d_0=1), set Δ_i=u_i−h·d_i (h=u_0) and G=gcd|Δ_i|. Then every time t=(2k+1)/(2G) gives u_i t ≡ d_i x + e_i/2 (mod 1) with x=ht, e_i=(Δ_i/G) mod 2. Searching the left endpoints x_ij=((1/N−e_i/2+j)/d_i) mod 1 (at most Σd_i candidates; first l of h's parity ≥2G·x, k=h⁻¹(l−h)/2 mod G) decides exactly whether this half-odd grid has a passing time. So the prime p of KEY-18..20 is replaced by G (p | G whenever the prime method applies). The 2N·Dmax² bound covers only positive-length components.
- 9,376 comparisons reproduce byte-exactly (author script).
- A03 own: 20,000 random (table, template, G≤40) instances over 8 templates (N=5..10): brute force over all k versus the left-endpoint method, **20,000/20,000 agree** (14,342 with a grid solution). N=6 examples confirmed: (2,7,9,11,14) G=3 grid hits k=0,2 (1/6, 5/6); (1,5,6,7,13) G=3 grid empty but 1/4 passes. U=(1,…,6,1007): G=1000, 251/2000 passes.

### KEY-22 (sum-bound descent) — independent implementation of §1–§3 from the md
- Own Bézout, labels (asymmetric rounding), ρ∈kernel assert, collision (random label order with fallback to row-major), s/α/e, a **random** adjacent ratio pair with a random choice of which row is deleted, child, lift t={Rτ+α(b−Pτ)}.
- **52,339 tables with Σ>H** (N=4: 23,000; 5: 14,000; 6: 9,242; 7: 4,434; 8: 1,663). Of these, 45,382 have max≤H, the region KEY-12B does not cover. Families: uniform, max≤H, repeated rows, (1,x,x+δ,…), boundary (1,…,m−1,H+1−Σ), small.
- Child solutions: all left/right endpoints when Σchild≤1,500, otherwise random endpoints, plus random interior points and every passing fraction with denominator ≤24 (capped at 30 per table). **1,344,762 lifts; D3 failures 0; collision failures 0; |e_k|≤1/Q failures 0; C_k=0 never.** 583,386 child inputs were exact equality points; the parent hit equality 1/N 41 times (N=4/5).
- Proof read by A03: kernel size (u·W=1 ⇒ surjective functional, Q composite fine), first zero at i, non-proportionality (x'−x=γW with both nonnegative and containing a zero ⇒ γ=0), mediant ⇒ C_k≠0, lift bound 1/m−1/(2Q)=1/N. No gap found. It is genuinely stronger than KEY-12B (Σ≥max, so the region is larger and the finite box shrinks from max≤H to Σ≤H, i.e. by up to a factor m in per-row height).
- §5 prime accounting: all four packs satisfy both inequalities exactly (ratios 1.032, 1.096, 1.117, 1.998), the sizes match (k−1)m+r, all are prime and increasing, and each is a subset of the KEY-18/19/20 list. **Exact subset-DP for the N=8 pack (16 primes, 7 rows): the smallest Σ of any table in which every pack prime divides some row is 491,777,247 > H=481,890,304** (margin 2.05%). Small N (4/5/6), 716 prime windows: the 579 meeting both inequalities all have min Σ>H (0 violations). In 135 windows where inequality 2 fails, a covering table with Σ≤H does exist, so the condition is not vacuous. The cases with equal rows and with r rows each taking k primes are inside the DP (it searches all partitions).

## 5. Circling check (Tuzi 12-20 rule: no per-N drilling)
- KEY-18/19/20 = per-N drilling (N=8, 9, 10). None produced a general lemma. Each is the same three-step machine (prime avoiding all rows → completeness premise (C) → template interval certificates) with N-specific lists. KEY-20 is openly PARTIAL on (C).
- KEY-21 extracts the common shift step as a general-N grid criterion (exact on its grid, G replaces p). It is a real but local generalisation: it does not say which template applies to an arbitrary table (the ⑤ gap stays open) and admits grid misses ((1,5,6,7,13)).
- **KEY-22 is the only general-N result**: LRC(N−1) ⇒ LRC(N) on all Σ>H tables, so a minimal counterexample has Σ≤H. It strengthens KEY-12B. What remains (WHY) = the finite boxes Σ≤H for every N plus a uniform argument; the §5 packs only pick a prime and still need (C) per prime.
- No Lean compiled by the author for any of KEY-18..22.

## 6. Seats
- KEY-22 only (general N). GLM review card (Agora job 377d3ce0…) and Kimi refute card (Agora job 6a67504f…); verdicts in `seats/`. No seat cards for KEY-18..20 (drilling) until Tuzi/Astra decide. Puck not emailed (busy with KEY-17; KEY-14..16 queued).

## Files (work dir /workspace/work/sweep/key18-22/)
a00/ (original zips + md + outer.zip), a00/ex/NN/ (extracted + check.json, gen.csv, rec.json, lib.js wrapper, A03_Intervals*.lean, lean logs, 20/full/421.json), a03/ (hv.py, forced2.py, certs.py, k21.py, k22.py, amgm.py, amgm8.py, r*.jsonl, k22out/, k22_totals.json, amgm*.json), seats/ (cards, job ids, replies).

## 7. Seat verdicts on KEY-22 (Agora)
- **A09 GLM** (job 377d3ce0, glm-5.4, finish stop): **11/11 TEST**, no GAP, no CE. Genuine progress, not a rename. Remaining = all Σ≤H boxes plus a uniform argument; §5 does not claim (C). Two wording notes: add at the start of §3 "by §2, s is not proportional to W, so there are ≥2 distinct ratios"; fix a deterministic rule for the representative row and the i/j choice so replays are unique. Also: the base case N=2 must be an existing PROOF (check the sign list).
- **A04 Kimi** refute (job 6a67504f, kimi-k3): **A–G all NO-CE**. Main theorem §1–§3 TEST, §5 lemma TEST. Hand examples (A03 re-checked D3): N=4 (1,1,35) → child (5,5), τ=1/15 → t=29/105 ✓; N=3 (1,3), (3,1) → 1/2 ✓. Pack products factor-checked for N=8/9. New region is real ((1,12,24), (1,1,35)). Minor wording error: Kimi says the N=8 pack "skips 617"; 617 is simply not in the KEY-18 50-prime list, so nothing was skipped.
- Files: seats/RV-KEY22-glm.md, seats/RV-KEY22-kimi.md.
