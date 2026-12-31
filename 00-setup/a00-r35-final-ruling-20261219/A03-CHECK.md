# A03 check — A00 R35 final ruling (step ③), 2026-12-19 11:55
- zip sha 8c6bb8c4d286a834b12a8c6f4d6d277679a933da533bcc446cfe568bb7c1ce8e; SHA256SUMS 11/11; inner merged zip = bbebf10b (A03 original).
- replay.sh --full x2: rc=0, logs identical; original and patched A02 outputs match r35.out and d10.jsonl.
- Patch = iterative egcd only (diff checked). A03: iterative vs original recursive egcd identical on 20,000 random signed pairs; Bezout holds on 4000-bit inputs; patched c16r QUICK=False vs brute 400 cases 0 mismatch.
- Ruling: R35-L/P, three families, R35-B, C16R correctness+cost (revised), C23 entry, Lean v7 PROOF; original recursive implementation COUNTEREXAMPLE (recursion limit); DeepSeek vertex GAP rejected. Stop-loss items met; A00 advises keep extraction route. R36 awaits Tuzi step ④.
