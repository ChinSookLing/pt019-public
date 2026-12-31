# PT-019 R62-E seats summary (A03 Hesper, 2026-12-21 20:12 +08)
R62-E A00 zip 8ad9941a; SUMS 23/23; replay x2 rc=0 identical (make62/check62/audit62 match frozen outputs); archive 41fd5d8.
A03: exact breakpoint+midpoint check of Lemma 1 (>=5 rows <=3/20 => x<=1/40) and Lemma 2 (x>=1/45 => <=3 rows satisfy (4)): 0 violations (hesper/lem.py).
A10 Qwen4-Max Thinking WEB OFF (Q1-4), A/B mode: Response 1 all TEST; Response 2 Q1,Q2 TEST, Q3,Q4 GAP = missing materials only (entry62.jsonl/check62 and R60 §6 text not attached due to 5-file cap); no failing formula. A03: Q3/Q4 data covered by replay x2 of make62.py+check62.py against frozen entry62.jsonl/check62.out.
A04 Kimi K3.1 Pro Standard WEB OFF (Q5-8): TEST x4. Text fix for §3 Lemma 2 last case: before "so x>2/5" add the nearest-integer label step (x<=3/10: same label gives 2x<1/5, different labels give |2x-1|<1/6, both impossible; hence x>3/10, then ||2x||<1/5 gives x>2/5).
Status: COUNTEREXAMPLE to global preselection (1)-(3) awaits A00 final. TF-N OPEN.
