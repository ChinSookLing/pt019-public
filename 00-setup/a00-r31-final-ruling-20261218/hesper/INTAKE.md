# A03 intake · R31 A00 FINAL ruling (2026-12-18 08:20 +08)
- zip sha256 695e2cd6738eb931d23c8e00d09e6f8cd769dc9b64750ecf3869cf66ea6adfcf; SUMS 11/11 OK
- replay.sh ×2 rc=0 identical: "PASS: E2 lifts, signed floor sums, 602 certificate pairs, A03 table and R31-E regression."
- evidence/certificates.jsonl byte-identical to mid-ruling pack (602 pairs, A03-checked 08:05)
- Hesper exact check: V=(4,8,12,16,1,3,20), t=7/24 residues (4,8,12,16,7,21,20), margins (8,40,72,40,32,0,8) PASS (equality at speed 3)
- Rulings: G5 direct formula, §3 missing-branch fix (Kimi's: 5th 4-multiple into fixed group via E6), E2 (no four rows with gcd divisible by 4), §4 prefix/bisection, 8-person 4-row gcd set {1,2,3,5} PROOF (project-scoped); G6/d=5 GAP; general TF-N OPEN; no new Lean. R32 paused pending Tuzi step ④.
