# A03 check — A02 Opus R35 (C16R), 2026-12-19 10:48
- zip sha 851a032419533c4170698d35f188f8ec559fb1507ac8424000ac5ca7398c91ef; SHA256SUMS 23/23 OK.
- replay.sh x2: both "PT019-R35-A02 replay OK", rc=0, logs identical (d10 1100 rows).
- A03 independent brute (full grid D=n*lcm(U), not via left-endpoint lemma) vs c16r.decide: 1,200 random cases (m=2..5, n=2..m+2, entries<=14), 300 empty, 0 mismatch; every HIT time re-verified exact.
- Lean v7 TFN_R35_v7.lean: Lean 4.16 narrow imports, lake env lean rc=0, 6m16s, no warnings (div_le_div_iff₀ fix took), no sorry/axiom (only in comments).
- Cost bound (B_k, N5≈1.16e8, N6≈8.3e10) = PROOF draft, needs two-seat review + A00 ruling.
