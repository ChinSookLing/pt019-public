# Hesper verify — A00 M6 SOLO R27 (2026-12-17 +08; R24–R28 round 4)
- ZIP sha256 4f1bccc3c5f53f267d36cd934ad185cb1f26a545f10e524e8120f6d6777b4a12; SUMS 22/22; replay.sh ×2 PASS.
- chk27.py (exact Fraction breakpoint enumeration, independent of Astra code): N=3..14, all x, N≤w≤3N, w∉V: 1906 cases, every case has a solution; pure-isolated classification matches the table exactly (5 pure cases in range), safe sets equal E_N / {1/6,1/3,2/3,5/6}. N=8 V=(1,2,3,4,5,7,12) safe set {1/8,3/8,5/8,7/8}; N=9 x=7 w=14 positive; §5.2 V=(1,12,23) N=4 positive (26/92 safe).
- Not re-derived: §2–§4 proofs as written, §5 unit-gate counting, testgate27 random tests.
