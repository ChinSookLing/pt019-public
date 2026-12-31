# PT-019 · A00 batch KEY-22-S1 / KEY-23 / KEY-24 / KEY-25 / KEY-26 — A03 Hesper processing

2026-12-27 (+08) · A03 Hesper · status words: TEST / OPEN / GAP (no PROOF ruled here; only A00 rules PROOF)

## 0. Integrity
- outer zip `PT019-KEY-22-26-A00-1e08c9bc58eb.zip` sha256 `bd6bde8c65d83fc96afb5e8ff95e7b5f0f883bab41a091a77b0e2c2eac7c87b7` (10 entries: 5 .md + 5 inner zips).
- inner zips (sha256): KEY-22-S1 `05830d82…fac023`, KEY-23 `f4babf74…aa5eeaa3fd73`, KEY-24 `994f537d…f691203`, KEY-25 `9bc53ab5…73b1f7`, KEY-26 `af3fcf37…701dbb`.
- each inner zip = {.md, check.js, expected.json, SHA256SUMS}; `sha256sum -c` 3/3 OK ×5; inner .md byte-identical to outer .md ×5.
- Later uploads `PT019-KEY-22-S1-A00-0389d0b74b11.zip/.md`, `PT019-KEY-26-A00-52b616e723a5.zip/3bb42ac21f9b.md` are byte-identical re-uploads (same sha), nothing new.
- **No Lean sources in any package** (0 `.lean` files). Astra said Lean compile goes to Hesper; there is nothing to compile. All five rounds are 未經 Lean (author's own header). A00-R signing not applicable.

## 1. check.js replay (node, ×2)
All five: exit 0, run1 ≡ run2 byte-identical, JSON output == expected.json. Logs hv/*.out1/2.

## 2. A03 independent exact checks (own Python, Fractions, D3 threshold 1/N, equality allowed) — hv/
**No counterexample found anywhere.**
- hv_A.py (four hard tables / named examples):
  - (1,3,4,5) N=5, s=(0,0,0,1), (P,R)=(6,1): child τ=3/7 all rows ≥1/4 ✓; h-window by own 2D vertex enumeration == KEY-24 formula (2) ✓; c∈{3}; claimed lift 89/200 D3 ✓ (min fold·N=11/10). F4: 9 edge-combos, 48 component checks, 0 fail ✓. Safe set: 2 positive components, 0 isolated ✓.
  - (1,3,4,5,9) N=6, s=(0,0,1,1,2), (2,1): τ=1/4 ✓, c=0, lift 1/6 D3 ✓ (equality). F4 81 combos / 763 checks / 0 fail ✓. Safe set only {1/6, 5/6} ✓.
  - (2,7,10,12,13,16) N=7, s=(0,0,0,−1,0,0), (14,−1): τ=1/3 ✓, c∈{4,5}, lift 19/28 D3 ✓ (equality, isolated). F4 25/712/0 ✓. 8 positive components + isolated {5/28, 9/28, 19/28, 23/28} ✓.
  - (1,16,17,19,21,23,30) N=8, s=(0,0,1,1,1,1,1), (14,1): τ=1/6 ✓, c=2, lift 479/3192 D3 ✓. F4 400/14,266/0 ✓. 18 positive components, 0 isolated ✓; least passing denominator 11 (3/11) ✓.
  - KEY-24 failure example (1,2,3,4), s=(0,1,1,0), (1,1), τ=1/3: no integer c ✓; original passes 1/5 at equality ✓.
  - KEY-23 §4 (1,3,6): c=1 → 2/9 fails, c=2 → 5/9 passes ✓. KEY-22-S1 §5 (1,4,16): α=1/15, e=(1,4,1)/15, top-2 sum = 1/3 = 2/Q ✓.
- hv_B.py (KEY-22-S1 + KEY-23 descent+lift, own approximation search, own child brute force):
  - tables NEWLY covered by (1) (i.e. (1) holds, old S>H fails): N=4 400, N=5 200, N=6 75 (entries ≤120/1200/30000) → 675/675 have a non-parallel pairwise approximation (2); 6,806 child-time lifts, L+U≥1 in all, floor/ceil "at least one passes" 0 failures; nearest-integer rule fails 208 times (KEY-23 §4 warning confirmed).
  - other instances with approximations (no (1) filter): N=4 300, N=5 300, N=6 1 → 6,866 lifts, 0 failures.
  - N=7 not run (own candidate search too slow at heights ~10^6 in Python): gap noted.
- hv_D.py (KEY-24 four-witness counterexample hunt, 649.7 s ≈ 10.8 min, 6 seeds): random N=5..8 tables (entries ≤3N+1), random non-parallel s∈[−2,3]^m, every legal two-row merge, fixed child times (small-denominator child solutions): 155,522 (W,s,P,R,τ) cases, 1,624 tables. Same-τ lift fails in 122,528 (79%). Minimal infeasible row subset (brute force over subsets): size 2 in 121,068, size 3 in 1,460, **size ≥5: 0** (also size 4: 0). KEY-24 (2) vs own vertex enumeration: 0 mismatches; every feasible window gave a D3-passing parent time (0 failures).
- hv_E.py (KEY-25): own exhaustive search for isolated-only tables (no positive-length component): N=4 ≤40: (1,2,3); N=5 ≤30: (1,2,3,4), (1,3,4,7); N=6 ≤20: (1,2,3,4,5), (1,3,4,5,9); N=7 ≤14: (1,…,6). §1 criterion (isolated ⇔ touches both 1/N and 1−1/N) checked on 1,299,060 component endpoints: 0 mismatches. **Every isolated-only table found has NO KEY-23 approximation**, so KEY-25 §2–3 predictions are vacuous on all known tight tables (consistent with KEY-25's conclusion, but KEY-25 covers none of them; (1,3,4,5,9) is reached only via KEY-24/F4, as §4 itself says).
- hv_E2.py (KEY-25 §2 on real KEY-23 instances, N=4..6): 87,040 instances, 824 with window length exactly 1 → all have max|e|=1/Q ✓; 0 instances without a strict lift.
- hv_F.py (KEY-26): 1,607 random primitive tables N=5..8, 1,448 fail the approximation (no (2)): separation §3 holds in all, M ≤ H in all, every residue has a BFS representative (max coordinate 6 ≪ L), cycle relations generate the full relation lattice (rank m−1, Gram det == Σw²) in all, generator bounds 2L+1 / d(2L+1) hold. Four hard tables: no approximation, separation ✓, generate ✓.

## 3. CIRCLING CHECK (繞圈檢查) — verdicts
Reference death points: R58–R62 = one pre-fixed choice (child time / aux speed h / shift side) required to work for ALL rows at once; KEY-11 stop-loss = no global decreasing measure, unbounded residual OPEN, and Sol's short-relation rank reduction (KEY-12 RANK-GATE) ends at "full rank ⇒ height bound ⇒ finite box"; KEY-12B: TF-N ⇔ boxTest(j) for all j≥4.

**(a) KEY-24 vs R58–R62 — VERDICT: not circling inside KEY-24; the death point is relocated, not crossed.**
- The four-witness statement is, for one FIXED child time τ, fixed merge (s,P,R) and fixed winding, a one-dimensional Helly fact: after eliminating z, the integer c must lie in an intersection of half-lines, so failure is witnessed by the tightest upper edge plus the tightest lower edge (≤4 rows). It does NOT assume a good τ exists: τ is any child solution supplied by the smaller-N induction. A03 hunt: 0 counterexamples; minimal witnesses are 2–3 rows in practice.
- But F4 itself asks that ONE pre-chosen (s,P,R) work for every child time and every pos/neg edge pair simultaneously (and on the larger J-local safe set, so F4 is strictly stronger than needed). Existence of such a merge for every table is not claimed by KEY-24 and is exactly KEY-26's missing step. That is the R58–R62 shape ("one pre-fixed choice that works for all rows at once"), now as a finite, checkable certificate instead of a hope. Evidence of how much weight sits there: with random s, 79% of fixed-τ lifts fail.
**(b) KEY-26 vs KEY-11 / KEY-9/10 / RANK-GATE — VERDICT: the remaining step is the same unproven claim (finite-box existence), renamed; the new content is a structural description of the box residual.**
- KEY-26 §3 separation (M points 1/Q-separated in (R/Z)^(m−1)) already forces M ≤ ~Q^(m−1) = H (A03: M ≤ H in all 1,448 failing tables). So "fails the descent" ⊂ KEY-12B's box; KEY-26 = Sol's RANK-GATE "full rank ⇒ height bound ⇒ finite box", made explicit with a polynomial generator bound L = r(2Q−1) (genuine, correct: A03 checked the Fejér-kernel argument line by line and the generation numerically).
- Missing step "short relations ⇒ a merge passing F4" = "every box table has a certificate" = boxTest(j) for all j (KEY-12B equivalence) = the KEY-11 stop-loss gap (finite box existence for every N). No mechanism is given from relations to a merge; the author says so ("真正未證的一步"). Same gap as KEY-9 item 10 / KEY-10 item 10 ("coverage OPEN").
**(c) Named hypotheses — every round names one; none removes the core one.**
- KEY-22-S1 removes "S>H" (replaced by (m−1)S+G ≥ (m−1)H) — precise, proved, TEST-verified on 675 newly covered tables. Covers a slice of the box only.
- KEY-23 removes "each |e_i| ≤ 1/Q" and "nearest integer direction works" — precise, proved (A03 rederived w_kT ≡ C_kτ + h e_k).
- KEY-24 removes "approximation small / window ≥1" and "unbounded coefficient search" (finite bound (3), m>4) — precise; does not remove existence of a passing merge.
- KEY-25 removes "parent safe set has positive length" — precise; but applies to no known isolated-only table (all lack approximations).
- KEY-26 removes "assume enough short relations when no approximation" — precise; leaves "short relations ⇒ passing merge" OPEN.
- The hypothesis that WHY/TF-N actually needs removed — "every table in the box admits some certificate (approximation or F4 merge)" — is not removed by any round. WHY OPEN, TF-N OPEN.

## 4. Lean
None supplied; nothing compiled. Record: "Astra: Lean compile → Hesper" not exercisable for KEY-22-S1..26.

## 5. Archive / seats
- Archive commit 989406c (00-setup/tfn-tasks/sweep/a00-KEY22-26/, separate clone /tmp/pt019v-k2226); this update in a follow-up commit.
- GLM (Agora job faeed0a5, glm-5.4, finish=stop) — seats/RV-KEY24-26-glm.md: items 2–9 TEST (one clarification: in (1) the row pairs must range over ALL m rows incl. the deleted duplicate, else non-parallel does not guarantee both edge families; F4 τ restricted to (0,1)); item 9 agrees separation ⇒ M ≤ Q^(m−1) = H (packing), short relations = structural description of the box residual; item 10 (a) **死点被搬移** (transparently labelled, finite-ised, not crossed); item 11 (b) **not the identical proposition but same unproven kernel**: F4-step is the STRONGEST of the four (F4-step ⇒ boxTest existence, not conversely; KEY-11 is methodological), no bridge from short lattice generators to phase compatibility for all τ; item 12 not a rename but not a reduction either — a strengthening route. A03 accepts GLM's refinement: our (b) wording "same gap renamed" → "same kernel, stated as a strictly stronger certificate claim".
- Kimi (Agora job 0c0b95c5, refute KEY-23/25 + hard tables): still running at 23:23 (+08); pending.
- Puck: first email Gmail 1a2b80f30fa83ce6 BOUNCED (Gmail blocks zip/js; bounce 1a2b80f32041ecb5, 07:12 PST = 23:12 +08). Resent 23:1x as Gmail **1a2b8115ff56eb7e** with only the five .md + card .txt + PT019-KEY-22-26-SHA256SUMS.txt; body points to archive path for the full zip. Bounce check ~75 s later: no new mailer-daemon message (only the old one), resend thread has 1 message.
