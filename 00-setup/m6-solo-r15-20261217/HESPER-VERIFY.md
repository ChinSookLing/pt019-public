# Hesper verify — M6 A00 SOLO R15 (+R15–R19 plan), 2026-12-17
- Zip sha256 55e9661a3d4ea754046cb957a42c85bfed704cea5846d1057a7b069b32c5d14a (two uploads identical).
- SHA256SUMS 11/11 OK.
- Replay x2 in clean dirs, CPython 3.12.16: run15/check15/control15 .txt and receipts.json byte-identical to package (07c8f1ca, 8ec0ff43, ec6fcb35, 6b763b32).
- Independent spot check (hesper_check15.py, not importing package code): N11 20329/304920 equality min fold 27720; R14§7 57/20500480 equality 1281280; 1/363 strict (min 33), residues 281/298/99; N16 s0 misses only speed 1; 788537/10250240 = s0+1/13 equality 640640; (1,2,3) N=4 votes 3,0,1,0; D=15 orders 5,3,5,5,5,5,3,3,5,1; §2 bound 4(2N+1/N)/(3N-4)<=3-1/N fails N=14, holds N=15,16.
- Status: IDEA (derivation, single seat) / TEST (replay). Not a non-author review. No Lean. TF-N OPEN.
