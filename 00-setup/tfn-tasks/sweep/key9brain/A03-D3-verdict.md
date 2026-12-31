# A03 D3 verdict on KEY9-BRAIN claimed tables (2026-12-27, exact Fraction arithmetic, d3check.py)

1. Neon (A01) V=(23,24,36,60,147), N=6, p=11: premises OK (gcd 1, residues 1,2,3,5,4 complete, M=147 class N−2, 60 second largest class N−1, a=3, j0=40). Exact safe subsets of W40..W44 are EMPTY; W45 safe segment [43/138, 275/882], both endpoints pass D3 (43/138: v=23 equality). Table itself has solutions (e.g. 1/126). VERDICT: COUNTEREXAMPLE to KEY-9 positional prediction "one of first min(M,N−1)=5 windows has a common safe point" (method counterexample, not a TF-N counterexample).
   Side effect: u=24 (h=7) singly seals both W42 and W43 (41/144<253/882, 263/882<43/144) → refutes GLM's prediction P(b) "a row cannot singly seal adjacent windows" (slow rows u≤M/(N−1)).
2. Kimi (A04) probe N=3 {6,7}: W4 fully blocked, W5 safe segment [16/21, 7/9], both endpoints D3 equality. Confirmed; outside KEY-9 range (N≥6), probe only.
3. Qwen (A10) V={1,3,4,5,9,10} for N=6: invalid (6 speeds, needs N−1=5), no blocking certificate, no claim of failure → not a counterexample.
4. DeepSeek, GLM: predictions only, no tables. DeepSeek's repeat-row prediction is consistent with Neon's table (u=24 repeats with Δh=0=⌊24/147⌋).
