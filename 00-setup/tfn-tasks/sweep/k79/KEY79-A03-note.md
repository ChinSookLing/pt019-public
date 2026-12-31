# KEY-79 A03 attempt (Hesper, 2026-12-29 13:40 +08) — TEST, paper only

Setup: V = V' ∪ {M}, |V| = N−1, M > R = max V'. L(V') = longest closed interval of t in (0,1) with N·||v t|| ≥ 1 for all v in V' (threshold 1/N, only N−2 runners).

Lemma S (slack): if V' has a safe time t at threshold 1/(N−1) (induction on N), then [t−δ, t+δ] is safe at threshold 1/N for δ = 1/(N(N−1)R). So L(V') ≥ 2/(N(N−1)R).

Theorem WG (wide-gap top-row reduction): if M + j ≥ 1/L(V') for some j in V', then V is safe.
Proof: q = M + j; the safe interval of length ≥ 1/q contains some a/q; at t = a/q, M ≡ −j (mod q) so ||M t|| = ||j t|| ≥ 1/N; all of V' safe by choice. ∎
Corollary: a minimal counterexample has M + j < 1/L(V') for all j in V', hence M < N(N−1)R/2. (Multiplicative, classical type; likely equivalent to known 'one fast runner' facts.)

Data (wide.py, rows ≤ 14, all primitive V'): min L·(R+1) = 0.375 (N=4), 0.25 (5), 0.15 (6), 0.1224 (7); worst V' = (1,3,4,...) types. So empirically M < ~N·R.

Limit: the bound is multiplicative and applies to the top row only; it does not iterate to the second row (removing the top row does not keep minimality structure), so it does NOT force a poly(N)-height low table. The additive version H (M ≤ second + c(N)) would need L(V') ≥ 1/(R + c) — false by the data (c_N < 1). H as written in the KEY-79 card is therefore as hard as the core gap. Status: WG TEST (paper, elementary); H OPEN; KEY-79 height descent: no opening for poly height in round 1.

## Round 2 (13:50) — push WG to the second row: no opening
- WG with w2 as pivot: L(V\{w2}) contains the top row M, whose safe set has components of length ~1/(N·M); needs w2 + j ≥ ~N·M, impossible since w2 < M.
- Two-row deletion: V'' = V\{M,w2} (N−3 runners) has threshold-1/(N−2) slack, but one t = a/q must make both M and w2 mimic rows of V'': q | (M ∓ j1) and q | (w2 ∓ j2) with q ≥ 1/L(V''). Needs a large common divisor; not available in general (only structured tables).
- Conclusion: height descent stops at the top row (multiplicative). KEY-79 additive H: STOP per 2-round rule. WG kept as TEST tool (could go to seats/A00-R).
