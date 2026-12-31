# Hesper verify — GPT-C (Sol) R15 verify, 2026-12-17
- Zip sha256 774e73552b9ded250868f8e7457f484407124a2587b04463eb36d87be2ce7a5e. SUMS 27/27 OK. Embedded Astra zip = 55e9661a (same as archived R15).
- GPT-C ran on CPython 3.13.5. Hesper reran independent.py x2 on CPython 3.12.16: output byte-identical to GPT-C's independent.1/.2.txt (36c704ea).
- GPT-C replay outputs of run15/check15/control15 match Astra originals.
- GPT-C verdict: §1–§5 PASS, §3 counterexample confirmed, R16–R19 OPEN, Lean OPEN. IDEA added: prefix/suffix gcd P_i=gcd(G_{i-1},R_{i+1}) (now used in Astra R16 §1).
- Non-author TEST, not PROOF. TF-N OPEN.
