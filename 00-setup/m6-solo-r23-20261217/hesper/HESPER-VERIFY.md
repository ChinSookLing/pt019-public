# Hesper verify — A00 M6 SOLO R23 (2026-12-17 +08)
- ZIP sha256 fb03afe598490090729de60cbc46094304bd4bfb8eef562fc407d02a5a340953; SHA256SUMS 13/13 OK.
- replay.sh ×2 in separate copies: PASS both (results/more/check identical).
- Independent chk23.py (Fraction, no solver import), §4 eight-runner case: t and b safe; residues match A00 list (last equality); chain 1→1/8, 840→841/6720, 654998400→s exact (integer phases); all 1336 left endpoints in [s,t) unsafe ⇒ t is global earliest (independently confirmed).
- §5 family N=6,7,8 (m=N²): t=1/(N−2) safe; inequality holds; prefix before last has 1/N safe; last runner integer phase at 1/N.
- Not re-derived: §1 short-window proposition (depends on R22 §1–2), §2 sufficient inequality, §3 invariant proof. Lean Arithmetic23 not compiled. IDEA/TEST; round 5 of R19–R23.
