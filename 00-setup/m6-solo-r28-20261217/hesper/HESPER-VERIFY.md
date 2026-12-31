# Hesper verify R28 (TEST, non-author)
- zip sha256 c48da436b8806dd3196648c6b070c0be56a1a615d2463a685f5287ea1c86ebd5; SUMS 6/6 OK; replay.sh x2 PASS, identical.
- §3.1: 7(1-cos(pi/11))=0.28355 <= 7pi^2/242=0.28548 < 0.29 < 1-sqrt2/2=0.29289 OK.
- Min B for Prop B: N=5:20, 6:13, 7:11, 8..11:10.
- Example u=(1,2,3,72,2520,27720,304920): sum 335238 < 28^6=481890304; ratios 24,35,11,11; each term >10x prefix sum; every d in 2..8 divides some term. Exact search: open safe point at t=618311/4878720 (midpoint grid 1/(2*8*304920)), positive length confirmed.
- §4: 481890304*(7/28)^2 = 30118144 OK.
- §2.4: max_t min||kt|| k=1..3 = 1/4 at t=1/4; k=1..4 = 1/5 at t=1/5 OK.
- Not re-derived: Prop A proof cases, Prop B Fejer-kernel inequality, Prop C collision/minor bound.
