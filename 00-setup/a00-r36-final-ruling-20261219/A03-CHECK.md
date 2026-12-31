# A03 check — A00 R36 final ruling (step ③), 2026-12-19 18:58
zip sha c08c341dde70ccc82f168d1d3dd3e03167f8d35a43bcc2d45314131e584c72d9; SUMS 30/30; inner merged = 11bcb894 (A03).
replay.sh --full x2: rc=0, identical logs; D10 path records 7 OK; original + patched A02 replay OK.
Patch diff: c16n.Nk / bounds36.Nk iterative; c16n.search explicit stack (generator frames). A03: patched extract vs brute 600 (QUICK on/off, 115 empty) 0 mismatch; N=10, 9 rows of 200-bit speeds -> HIT.
Ruling: R36-V, R36-G, R36-C/D, (E)(W), A02 Thm 1 + FirstValid, (L1)-(L4), D12a, cubic bit cost (f★, P=max(N,m0+1)), Lean v8 three PROOF; 1/12 relaxation CE; simple-threshold-seed CE; Nk recursion CE; A02 original f table TEST/GAP; E OPEN.
