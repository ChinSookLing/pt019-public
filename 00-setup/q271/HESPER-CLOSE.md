# Q271 A04 Kimi — Hesper sort 2026-12-16 22:06 +08
Q-1 (PROOF draft): near-period orbit lemma. m≥2, gcd(m,w)=1, D={old u: m∤u}, h_u=gcd(u,m). If ⌈2m/N⌉ + 2Σ_{u∈D} h_u⌈2m/(h_u N)⌉ < m, every legal s re-admits w at some t=s+k/m. Prime m=p: (2r+1)⌈2p/N⌉<p, needs N≥4r+3; sufficient p>(2r+1)(N−1)/(N−4r−2). Prime dividing exactly q−2 speeds: delete either non-multiple, r=1, condition 3⌈2p/N⌉<p (N≥7: p>3(N−1)/(N−6)).
 Key step: double-end bad set for old u is inside two open arcs of length 2/N centred at ±{us}; grid point count ⌈2M/N⌉. Hesper read: correct.
 Hesper check: hesper_check.py, N=4..9, speeds ≤18, all m≤39 meeting the condition, s on a coarse grid: 14,825 cases, 0 fails (TEST).
Q-2: Hesper's card question was ill-posed (a sole failer at c/N is integer at c/N, so it cannot be re-added there). Kimi's COUNTEREXAMPLE N=4, V=(1,2,3), c=2 correct; exact criterion: t=c/N solves (P)_w iff F_c=∅ and reflected ends pass. Card flaw is Hesper's.
Q-3 COUNTEREXAMPLE to "special orbits suffice" (not to (P)): N=4, V=(1,3,4), w=1, s=1/6: p=2,3 orbits and all c/4 fail; (P) solved by t=3/7.
Status: Q-1 single-seat PROOF draft + Hesper TEST. Needs second seat. Not PROOF.
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
