#!/bin/bash
cd "$(dirname "$0")/run"; mkdir -p ../full
run() { name=$1; shift
  ( s=$(date +%s); Q089_TSV=../full/$name.a49.tsv Q092_F5TSV=../full/$name.f5.tsv Q095_FTSV=../full/$name.fchk.tsv Q101_CHAIN=../full/$name.chain.tsv Q137_R12TSV=../full/$name.r12.tsv \
      timeout 2400 python3.12 -I ../covmon.py chain6_v10.py ../full/cov_$name.json "$@" > ../full/$name.out 2> ../full/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> ../full/rc.txt ) & }
: > ../full/rc.txt
run chain6  sample 49 12; run chain6b sample 50 12; run chain6s sample-signed 49 12
run edge edge 2 20; run e0 e0 1 300; run zr7 zr 7 400; run zr8 zr 8 3000
( s=$(date +%s); PT019_DIAG_PW=1 timeout 2400 python3.12 -I ../covmon.py chain6_v10.py ../full/cov_chain6diag.json sample 49 12 > ../full/chain6diag.out 2> ../full/chain6diag.err; echo "chain6diag rc=$? wall=$(( $(date +%s) - s ))s" >> ../full/rc.txt ) &
( s=$(date +%s); timeout 2400 python3.12 -I ../covmon.py chain6_v10.py ../full/cov_chain6noenv.json sample 49 12 > ../full/chain6noenv.out 2> ../full/chain6noenv.err; echo "chain6noenv rc=$? wall=$(( $(date +%s) - s ))s" >> ../full/rc.txt ) &
wait; echo DONE >> ../full/rc.txt
