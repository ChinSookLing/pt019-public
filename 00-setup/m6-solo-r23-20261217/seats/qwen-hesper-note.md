# Qwen R23 card (Fast, https://chat.qwen.ai/c/c4a789e2-32ec-467c-8b0a-3c956b1053c3) — non-human review
Verdicts: 1 GAP, 2 OK, 3 OK, 4 GAP, 5 GAP.
Hesper:
- 1: misreads "dw" as a floor value d_w=⌊wt⌋; in R22 it is d·w (integer product) mod v. Qwen itself confirms wJ≤uv(R−s)≤Bv. No counterexample. Rejected.
- 4: GAP only "because item 1 GAP"; Qwen says the framework is otherwise sound. Rejected with item 1.
- 5(c): Qwen measures the exit from s; correct exit is from phase (N−1)/N=1−1/N at t=1/N to phase 1+1/N: t=(1+1/N)/(N−1)=1/N+2/[N(N−1)] exactly, as stated. Qwen error. Rejected.
Net: no substantive GAP.
