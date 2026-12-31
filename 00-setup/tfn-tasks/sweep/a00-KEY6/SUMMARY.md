# KEY-6 (A00 Astra) — A03 processing summary, 2026-12-27 (+08)

Title: 固定核心列外加兩行，何時必有安全時間？

- Zip PT019-KEY-6-A00.zip (upload name PT019-KEY-6-A00-0878b2b55ddb.zip) sha256 fb78bfd033e9d7814d08139c0bf5601ba1c1fbe2152d4a2c4a781e253d6e0407; SHA256SUMS 106/106 OK.
- Local full replay (sandbox, Lean 4.16.0 aarch64, no Mathlib, no C++ needed): `sh replay.sh` x2 PASS — 15 Lean files + thin.txt + trace.txt regenerated and identical; 45 modules rebuilt, `#print axioms` logs identical to axioms-*.txt, no warning/sorry/ofReduceBool. Two runs same output (hesper/replay-run1.log, replay-run2.log). No CI needed this round.
- reader: `series(7,1,6,35), case(11,1,271657,271703)` → `39/49 5/29` as stated (hesper/reader.out).
- A03 exact hand checks (hesper/hv.py, hv.out; own Python fractions, no author scripts), all match:
  - §2: all 13 full tables (C ∪ {s,b}, each exactly N−1 rows) pass D3 at the listed t with the listed min residue; table 11 residues 5,9,11,12,10.
  - §5 example N=7, C=(1,2,3,4), s=6, b=35 → 39/49, D3 PASS, b-row equality.
  - Random test of main theorem (N=5..9, core g·c_i, c_i∈[1,N−3] with repeats, g≤12, s,b up to 10^6 incl. adversarial lcm/multiple choices; endpoint search per ZBridge endpoint_iff): 2000 tables, 0 failures.
  - §5 explicit construction (large-s interval + three-denominator + (6.3)) exhaustively for N=5..15, all s<3H, s≤b<2000: 437,195 tables, 6,214 via (6.3), 0 failures; large-s case brute existence 84,000 tables N=5..11, 0 failures.
  - §6.2: S=6p₀H (H=8·maxC, p₀=minQ), 2MS², L_Q recomputed for tables 5,9,10,11,12 — all equal to paper, (6.4) holds; Gate (every residue pair has a common strict numerator) brute-verified for all 38 moduli; g=1..8 invertible mod every p.
  - §6.3: lcm(15031,15053)=226,261,643 ≥ 12H=720,864; lcm(…,30038)=6,796,447,232,434 ≥ 576H²=2,078,579,625,984 (H=60072); 15031, 15053 prime, 30038=2·15019; none divides any core row; 3p,3q≤2N, r≤N; table has 30,037 = N−1 rows. (Paper does not say why 30030, 30036 are removed; not a divisibility reason — info only.)
  - §4.3: 2⌈2g/u⌉<g for (u,g)=(5,>8),(6,>4),(8,>2) up to g<5000, failing exactly at g=8,4,2 (base-case bounds tight).
  - §7 table 1–7: old/new component counts and the fresh component containing t all match the paper.
- Circling check (A03): KEY-6 is an infinite-family theorem (N−3 rows of the form g·c_i with c_i≤N−3, two rows arbitrary) plus a bounded decision procedure 𝓕_N(C) for any fixed core. It does NOT show that every table has a passing core, nor that a general (N−3)-row core passes; that universal statement is TF-N restated. On Opus KEY-5 item 8: §5 "行數用在哪裡" does use the row count, but only in the form "core values ≤ N−3, exactly two free rows" (three denominators H+1..H+3 ≤ N against two free rows; a third free row fails, as (1..N) shows). Core row count itself is irrelevant (subsets/repeats allowed). So N−1 is genuinely used inside this thin family, not for general tables.
- Seats:
  - A09 GLM (Agora, glm-5.4): items 2–10 all TEST (9). (6.1) both directions complete (C nonempty keeps the cell off 0/1); §4.1/append_pair thresholds exact (N=4 tight); (6.2) thresholds 2L, 6L match; bounded_ends (t≤1/2 symmetry, left-endpoint sliding incl. isolated points) and Trials cover all quantifiers; §4.3 steps 1–2 and §4.4 no gaps; trials_iff no circularity. Item 10: decision procedure = finite restatement (rename component); family theorem K6.initial_named = real increment; general TF-N untouched.
  - A04 Kimi (Agora, kimi-k3): items 2–10 TEST (9); item 9 adds an illustrative GAP: paper does not say why 30030, 30036 are removed from table 13 (not needed by §6.3; traceability only). Item 6: the engine of §5 is the value bound "core ≤ N−3", not the row count; row count enters only via "two free rows" and the (1..N) tightness example — boundary stated honestly. Item 10: not a rename; real new mechanisms ((6.3), (6.4)), but family + fixed-core procedure only, not yet a route to TF-N.
  - A02 Opus refute card emailed to Puck 2026-12-27 13:2x (+08) with zip attached (Gmail id 1a2b5f07b091f31e) — pending.
- Card check: card numbers re-checked against the paper (45 modules = 13 KEY-5 + 32 new; 30 groups / 1,021 small s / 3,559 leaf pairs; 38 Gate moduli = 6+7+8+11+6; 13 tables / 12 distinct cores; 5 tables new vs old coverage).
- Status: TEST (non-author replay + A03 hand checks); no PROOF ruling (A00/A00-R only). WHY OPEN · TF-N OPEN.
