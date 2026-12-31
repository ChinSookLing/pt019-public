# A01 Neon — R42 core (via Tuzi, 2026-12-20 00:27 +08)
1. Same-row double-block threshold: if after deleting j a relaxed component J' has both ends blocked by the same row u', J' is a full safe arc of u', |J'|=(N−2)/(Nu'); being swallowed by j's open arc (width 2/(Nj)) needs j < 2u'/(N−2) ≤ 2w/(N−2). So j ≥ 2w/(N−2) excludes same-row double blocking. PROOF draft → A00.
   (1,3,4,5,9) N=6: delete 4 (<4.5): s=1/2, J'=[25/54,29/54] both ends by 9, inside 4's arc (11/24,13/24); delete 5 (>4.5) succeeds.
   On GLM radius: strong-core radius 2/(N(N−1)w) < 2/(Nj), so radius alone cannot stop j.
2. Proposition A (IDEA): ¬G(w) ⇒ max(H) ≥ 2w/(N−2)? Proposition B: counterexamples to "delete max H" only in window max(H) < 2w/(N−2).
3. Infinite-family scaffold U=(1..q−1)+q+w; directed blocking graph i→H(i), closed failure set needs a cycle (IDEA).
## A03 checks (00:30)
- Lemma example (1,3,4,5,9): hand-verified J'=[25/54,29/54] ⊂ (11/24,13/24), |J'|=4/54=(N−2)/(N·9).
- Proposition A on all 16 A00 failures (edge41.out H masks): 16/16 max(H) ≥ 2w/(N−2). Members of H below threshold: (1,3,4,5,9) 4; (1,4,5,6,7,11) 4 — consistent with "any blocker" being too strong.
