# Hesper verify — A00 Prime review (Sol rules + composite denominators), 2026-12-17 14:50 +08
- Zip sha256 256f207eca364878261c9bc470675123a8acba89133b1d5e9a1b2b4f0d6094e1; SUMS 12/12 OK; inner Sol zip = 50b1ef95 (archived 00-setup/m6-gptc-prime-rules-20261217).
- Replay x2 (fresh copies, CPython 3.12.16, ~78 s each): replay_sol, audit, edge outputs byte-identical to SOL-REPLAY/TEST/EDGE; astra-receipts.json rebuilt identical.
- Hesper independent hesper_check.py (Fraction brute force): §4.1 N=D=7 s=1/8 all 7 cells vetoed, t=1/7 valid (COUNTEREXAMPLE confirmed); N=10 example columns 1,2,4,5 vetoed, 7 gives 71/90; six-column CRT table for 2≤D≤3000: all columns units, multiplicity ≤ w(e), first five distinct for every e outside {2,3,4,5,6,8,10,12}; §5.2 N=74: first five units 1,13,29,41,43 all fail, k3 gives 10263620387/34212067945 valid; §6.3 N=30 D=15 h=5: columns 1–5 fail, 6th passes, t=37265433004801/69872686884000.
- Lean: PrimeTargets.lean did not finish in 100 s on Lean 4.16.0 core (timeout, no result); not compiled. Goals are statements only.
- Math (§3 N≥36, §5 composite five-rule, §6) not re-derived by Hesper. Single-seat A00 IDEA/TEST; 不開 Q. TF-N OPEN.
