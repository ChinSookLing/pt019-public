# Hesper verify Q207-A02 (2026-12-11 08:20 +08, CPython 3.12.16, WEB OFF)
- ls312.py 207 3000 on 3.12.16: model comparison sequence == sorted() in all 3000 → listsort binding for 3.12.16 holds (TEST); Opus OPEN item 1 closed at TEST level.
- s407.py ×2 identical; output equals Opus 3.12.3 except interpreter string: C(295240)=34,934,068; total 2,953,947,552; L80 widths 15/15/20; rank(four) 10/8/11.
- ctr207.py ×2 identical; equals Opus 3.12.3 except interpreter string (BINARY_SUBSCR {60:1,62:4}; no arithmetic op).
- zr207 not rerun (needs full frozen module dir); arithmetic spot-check: 220Φ_V2(50)+A(3)=945,442,084 ✓.
- Note: ls312 prints merge bound 3m+6 (tighter than doc's 4m+12; doc bound still valid).
- Items for A00: K2 = 14 (card 1+6 wrong); n(n−1)/2 COUNTEREXAMPLE n=3; site 407 envelope; site 410 β 105→50 optional; Lemma CM/ZD; β_ZR; 373/376 arithmetic 0, 389 → Q177 CP03 row 27.
