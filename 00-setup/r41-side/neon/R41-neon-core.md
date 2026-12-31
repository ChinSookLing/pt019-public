# A01 Neon — R41 core answer (via Tuzi, 2026-12-19 23:50 +08)
1. Elimination sieve ⇔ joint congruences (after freeing turn range): x=m−kw/d ∈ (g_w/d)Z in open interval (L(C),R(C)); A,B>0 automatic given w>max(u,v), C≥(u+v)/(N−1). PROOF draft → A00.
2. Minimum deliverable: primitive infinite family N=8, V_k=(1,2k,3k,4k,5k,7k,8k), k≥1. Old sieve kills 14 pairs, leaves {5k,7k} (A=B=k, C=2k); new sieve: vA+uB=12k², w·gcd=8k² ∤ 12k² ⇒ excluded. Explicit certificate s_k=(6⌊k/2⌋+1)/(6k), all folds ≥1/6.
3. Neon-P2 ↔ double blocker: J fails iff inside one u₁ arc and one u₂ half-turn arc; |2u₂m₁−u₁(2m₂+1)| odd multiple of g₁₂ ⇒ ≥ g₁₂. Corollaries: u₁u₂|J|+g₁₂ ≥ 2(u₁+u₂)/N ⇒ reconnect; u₂ ≥ (N−1)·max(even speeds) ⇒ reconnect. GAP: (u₁+u₂)/g₁₂ > N/2 and u₂ < (N−1)max(even).
A03: family k=1..200: s_k min fold ≥1/6, gcd 1, 8k² ∤ 12k² — all pass (a03_neon_family.py).
