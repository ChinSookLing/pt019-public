# Hesper verify — A00 EXTRA24 review + prime layer lift, 2026-12-17 15:15 +08
- Zip sha256 130ad22395aa0c7777bbaec67acb4772117e485c3bdfc7ba4bd0d4d1dd242ba5; SUMS 15/15; inner Sol zip 705564ba (= archived e2bebfd).
- Replay x2 (CPython 3.12.16): replay_a00, challenge, treecheck outputs byte-identical to shipped.
- Hesper independent: N=18 P=10 s=-1/20 V=(1,10^16) vetoes k=0,1 only (one unit) — COUNTEREXAMPLE to extending Sol strict <1/4 bound, confirmed. C_r/N0(r) table r=1..6 recomputed: (2,6),(12,10),(24,18),(720,18),(1440,50),(60480,50) matches. §4.2 lower-bound construction rebuilt at N=18: P=8 and P=3 grids fully blocked, only zero-class row blocks k=0 — confirms 8|C, 3|C forced.
- Claims (not re-derived by Hesper): three-exception threshold lowered N>=42 -> N>=18 via prime layer lift; general C_r formula. Layer24.lean uncompiled draft. IDEA/TEST. 不開 Q. TF-N OPEN.
