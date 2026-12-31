# AB356-360 (Astra A00, TEST) Hesper check 2027-01-01
- zip sha f0f1f084 matches; md sha 2d790ed1 matches; SHA256SUMS OK
- run.sh x2 rc=0, identical; diff vs replay.log only lean arch line (aarch64 vs x86_64); no sorry, axioms propext/Quot.sound only
- Hesper exact spot checks (hv.py): X 9/56 D3 (16,88,160,104,32,0,8) PASS; X no safe a/q q<=16; V8 17/72, V9 5/54, (1,11,12) 19/48 PASS; V8 pair eq 32=160i+128c+288d no solution; W (B=12252240) no safe grid q<=18, t=1/2+1/(5B) PASS; (1,3,4,7) thr 1/4 and (1,3,4) thr 1/3 no rational point q<1200; even-N family N=8..14 M=floor((N-1)^2/2), solvable (not first NO).
- Status: TEST (author), awaiting two-seat review. WHY/TF-N/D12a OPEN.
