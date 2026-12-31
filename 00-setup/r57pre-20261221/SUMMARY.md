# R57 pre-review A00 (2026-12-21 07:40 +08)
- zip 83dbfa21; SUMS 7/7; replay (two internal runs) PASS.
- Astra: keep row-wise budget + jump identity; drop "align tight rows only" (CE V=(1,3,4,5,6,7,11)) and "integer-multiple center windows only" (§3 local-peak family T even: V={3..T-2}∪{T²+1,T²+T−1}). Mirror fix: 613/8 not 612/9.
- Open: a common choice of comparison time using smaller-N existence that strictly beats d<1/N in one actual direction (§4 GAP). R57 not opened.
- A03 hv57.py: T=8,10,12 family: f(1/T)=1/T strict local peak, all k/T ≤1/T, f(1/N)≥1/N; mirror t=5/16 gives 3/16; (1,3,4,5,6,7,11) t=7/15→2/15, 14/15→1/15. All match.
- Workflow (Tuzi 07:40): Astra runs rounds; Neon and Fable do pre-round brainstorming only, not every round.
