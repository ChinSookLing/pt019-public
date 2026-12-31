# PT-019 R66 seats summary (A03 Hesper, 2026-12-22 +08)
Package: PT019-R66-A00-E.zip b55b2c75 (SUMS 0 fail; R66.md, time.py byte-same as Tuzi attachments).
A03: brief PASS; full #1 PASS (10m38s, 1+1 threads; R65 v2 grid dependency replayed); full #2 PASS (identical PASS lines).
A03 spot checks (hv.py): 42 primes 31..239, 280·∏P>38^56; (1,2,3,4,5,7,8,12) no strict at 279 but weak yes, 148/837 margin 36; 92/837 margin 36; 298/2511 margin 171; 3/8 margin 1; AP 1/9 margin 0; 1/336-1/558>1/2151; 1/480-1/482=1/115680; fuzz 300 random 8-speed inputs 0 D3 failures.
Qwen (Fast, paper) Q1 PASS, Q2 PASS, Q3 PASS, Q4 PASS. Notes: Q3 reasoning wandered before landing on correct direction (strict at d ⇒ strict at 3d); Q4 treats Δ min as 279 (fine: Δ ≥ D_p ≥ 279).
Kimi (K3.1 Pro High, static code reading, no execution) Q5 PASS, Q6 PASS. Array bounds A 1075<1088, B d=717≤720; 92/837 residues (148,296,393,245,97,199,347,102).
Not reviewed by seats: §6–8 general (REVIEW.md suggests Fable) — Q7, Q8 open.
Circling check: not circling (data-driven branches). Guard note: §1–5 N=9 is per-N grid enumeration (4.9e11 multisets), does not scale to TF-N; §6–8 are the TF-N-relevant parts.
Status: seat PASS = TEST; awaiting A00 final. TF-N, N=10 global, Lean OPEN.
