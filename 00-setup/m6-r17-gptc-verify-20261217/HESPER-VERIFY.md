# Hesper verify — GPT-C (Sol) R17 verify + EXTRA24, 2026-12-17 15:00 +08
- Zip sha256 705564baa064e53692a3f269d517e3440a4ebd3285e59a53f40c29198b671846; SUMS 19/19; inner R17 zip fd9b076e (= Astra original).
- Replay x2 per README, CPython 3.12.16 (~145 s each): replay.txt, independent, covers, test17, spot outputs byte-identical both runs.
- Hesper independent hesper_x24.py: N=42 s=1/43 P=3 (43,115,100) and P=8 (43,236,322,193) single-veto rows exact; N=17 P=9 s=1/181 grid empty, core a=1 (orders 1,3) passes, t=1/16 valid — COUNTEREXAMPLE to dropping N≥42 confirmed.
- EXTRA24 (three exceptions, N≥42, fixed 24-core) math not re-derived by Hesper. Non-author GPT-C IDEA/TEST; Sol notes test-generator large_family(48,165) out-of-domain assertion (not §6 claim). 不開 Q. TF-N OPEN.
