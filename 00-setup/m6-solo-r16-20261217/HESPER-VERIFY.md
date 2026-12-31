# Hesper verify — M6 A00 SOLO R16, 2026-12-17
- Zip sha256 697f0816d081450e047c9e8acdc42673bc43227928285f4b91f9514339d401e1. SUMS 12/12 OK. gates15.py = cbc34f89 (R15 original, byte-identical).
- Replay x2 CPython 3.12.16 in clean dirs: run16.txt 722d00cb, receipts16.json fbc8c980, cases16.json bd614ae4, check16.txt 7ced6f2c, control16.txt 735fdfd6 — all identical to package.
- Independent spot check (hesper_check16.py, no package import): §2 table b=1 safe counts 13→9, 11→8, 7→4, 9→2, 8→1, others 0 ✓; b=6006 all 0 ✓; 410021/2050048 = s0+1/5 all-safe, equality ✓; 5125177/10250240 all-safe ✓; 15^m family m=2 (N=75): s0 misses only b, P=5 shift all-safe, exactly 2 H members move ✓; R17 seed N=30 time 4818805993801/72282089880000 all-safe ✓.
- Status: IDEA (single-seat derivation) / TEST (replay). §3 COUNTEREXAMPLE to "release ≤1 always suffices". §5 restricted |B|=1 construction N≥1260 (N≥309 minus 7 ratios). No Lean. TF-N OPEN.
