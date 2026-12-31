# Hesper verify — A00 M6 SOLO R26 (2026-12-17 +08; R24–R28 round 3)
- ZIP sha256 f51a13e75875f71b197ba2cb067123c9c09c435951a59c59f3316cc9eb67ccb2; SUMS 20/20; replay.sh ×2 PASS.
- chk26.py (brute grid, no solver import): §2 R25 example 22/13/10/6 → 5, safe {21,39..42}; tree counterexample V=(1,3,4,5,7) N=6 D=2520: 562; 280/279/159; pairs 62/40/71 → tree −23; full intersection 17, first 420/2520=1/6. §5.2 C=2G_D−G_2D and parity (C odd ⇔ all speeds odd): 627 sets N=3..6, speeds ≤10, 0 failures.
- Not re-derived: §3 Barvinok/Brion proof, LLL descent bound, §4 closed-form families, cones26 correctness beyond replay.
