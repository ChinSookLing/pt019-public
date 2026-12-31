# A02 Opus R34 intake 2026-12-19 07:33
sha 86b839930576559d8591e65aa354b271ed750e05cc18fceb9244f5c0be0698cf; SUMS 21/21; replay x2 rc=0 identical; lib = R33 originals (c27 = R33 c27.py).
C16L (fixed-dim lattice decide+extract, LLL+Babai+layered search) wired as guarantee layer after C24c into 8-person C23. Regressions: A00 CE 1 -> child 41/72, parent 257/432; CE 2 -> child 559/1008, parent 1567/6048 (A03 exact: min margins 14/27, 811/756).
A03 independent: C16L EMPTY/HIT vs own brute over D=n*lcm(U), 2500 random small cases (m 2..5, n varied), 259 empty, 0 mismatch.
Cost: top/leaf/LLL/bitlen proven draft; middle-layer branch count bound OPEN (R35).
Lean v6 (TFN_R34_v6.lean): A03 compile Lean 4.16 narrow imports rc=0, 6m36s, one deprecation warning (div_le_div_iff), no sorry/axiom. accept_row_iff, acceptL_iff_safeL, acceptSound_holds, inst_accept_iff.
Inclusion-exclusion W' = R26 §2 (tree bound, CE (1,3,4,5,7)) -> not redeveloped.
