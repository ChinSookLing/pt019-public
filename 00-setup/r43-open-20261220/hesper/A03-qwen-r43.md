# A03 note on Qwen R43 seat answers (2026-12-20)
- Q1/Q2/Q4 TEST accepted (Q2 justification thin).
- Q3: Qwen's "counterexample" (N=5,i=3,u=4) to the strengthened bound is INVALID: it forgot the factor N. LHS = N|i(2f+1)−2um| = 5·1 = 5 ≥ Ng = 5.
  A03 proof of strengthening: g | i and g | u, so g | i(2f+1)−2um; quotient = (i/g)(2f+1) − 2(u/g)m is odd−even = odd ≠ 0, so |·| ≥ g and LHS ≥ Ng. Hence 2u−(N−2)i ≤ Ng excludes same-row double blocking. Status: A03 TEST (needs second seat / A00).
- Q5: rambling (mixes thresholds) but conclusion "local BLOCKED ≠ ¬G" agrees; A03 hcheck confirms all four deletions succeed.
- Q6 GAP REJECTED: with round k = F_{k-1}\F_k, round-1 removals have a direct edge to a success (distance 1); by induction a node at distance d is removed exactly at round d (not earlier, since all its H-neighbours have distance ≥ d−1 and none were outside F_{d-2}). "恰为 k" is correct; at most a wording note on round indexing.
- Q7/Q8 IDEA, no concrete exclusion; Q8 predicts a 3-step example exists (no example given).

# A03 note on Kimi R43 (Standard thinking; first High run stuck, stopped)
- Q1–Q6 TEST; Q3 gives the same odd-quotient proof of the strengthened (P) (now A03 + Kimi + Opus neon_P_gcd + Neon). Q6 TEST confirms "exactly k" (rejects Qwen's GAP).
- Q7 IDEA candidate (a,b,c)=(2,3,4), N≥6: already falls in Neon's named exclusion (a|c, gcd(a,b)=1, b≤N−a, c≤(N−1)a) — pending A00.
- Q8 IDEA: chain x→y→z→s with same-row double blocks (N−2)x<2y, (N−2)y<2z; predicts 3-step example. No instance.
- Opus v15 compiled by A03: rc=0, 0 errors, no sorry, warnings only.
