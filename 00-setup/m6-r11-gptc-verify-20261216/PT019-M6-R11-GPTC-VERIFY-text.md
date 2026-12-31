# GPT-C (Sol) R11 non-author check — text relayed by Tuzi 2026-12-16 21:54 +08 (zip f5eac55b… not yet received)
§3 length theorem: all 8 items PASS (max-deletion quantifier, Chebyshev convex bound/Jensen, N=9 constant (16/5)^3/4=8.192>8, ⌊2N/5⌋, ⌊(N−1)/2⌋, long-run energy >25/81, §3.3, §3.4). 17 H_0≤0 cases with 150 common-base rows: pass. Quantifier caveat: only at the max-deletion position.
§4.1 attack: V=(1,2,3,4,5,7,12,17), N=9, L=9,B=10,p=3; follow11 4 steps None (path −5,4,−9,17). All 2×2 (153) and 3×3 (23,409) Toeplitz minors NSD; with a_j=j, v_j=e(j/8): quadratic form Σ_{|h|<m}(m−|h|)H_h e(h/8) negative at m=8557, strictly positive at m=8558 (exact in Q(√2)). Not a minimal-order claim.
Equivalence: ∀S T_S⪯0 ⟺ H≤0 everywhere; NOT equivalent to no solution (V=(1..N−1) equality family).
follow11.py present in R11 zip, SHA256 06c6238f67afdb24a9001a0e270db6ddac59ed827aae9844d5fca55e31eaa542.
Deliverable: PT019-M6-R11-GPTC-VERIFY.zip SHA256 f5eac55b07d8e01d50d8efaaa02c9104d89c10aff3fd888676827e0d62ffb4e6 (18/18); CPython 3.13.5; 370+330 batches not rerun.
Status: GPT-C TEST only, TF OPEN.
