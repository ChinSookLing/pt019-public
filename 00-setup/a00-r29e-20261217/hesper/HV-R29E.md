# Hesper check · A00 R29-E + DEFS v1-RC1 · 2026-12-17 21:50 +08
- zip sha256 b93975e5f5edf07e1537e7739b81acc1c300e86dfeab7a9283f7835c2e1ccae3; SHA256SUMS 5/5 OK
- replay.sh ×2, CPython 3.12.16: PASS both, outputs identical (diff 0)
- Hand checks (non-author TEST, not PROOF):
  - G1: votes per mover ≤ g_v⌈2e_v/N⌉ (open interval, length 2e/N); sum ≥ D ⇒ some e ≤ b⌈2e/N⌉; h−1<2e/N ⇒ (N−2b)h<N ⇒ h≤⌊(N−1)/(N−2b)⌋ ⇒ e≤M_b. OK. Needs 2b<N and |I|+1<N (b≥1). N≥4b ⇒ M_j=j OK.
  - N=8: M=(1,2,9). Outer-profile table recomputed D=1..18: vote cap ≥ D exactly for D∈{1,2,3,4,5,6,9,10}. Matches §4.1.
  - G2: d=N+1=3b, radius d/N=1+1/N ⇒ ≤3 integers; 3 integers ⇒ middle within 1/N ⇒ v (‖vs‖≥1/N′>1/N) blocks ≤2; total ≤3b−1=d−1. OK. Requires b≥2 so N′<N.
  - Example V=(9,18,27,36,5,7,8), N=8: 1/d (d=2..8) all fail; s=1/6 safe for (1,2,3,4,5) at N=6; good k = {3,4,6,8}; first k=3 ⇒ t=19/54; margins (18,90,162,90,50,146,26). OK.
- Open points for A02/A00: D∈{1,2} cases (D=2 outer row may be fixed); core discovery ≤2^(N−1) subsets is not poly in N (flagged by A00, matters for D12).
