#!/bin/bash
# PT019-Q099 runner: zr99.py on the Q095 chain inputs (sample 49/50 12) and stress (zr 7 400, zr 8 3000); cap 1500 s per job
cd "$(dirname "$0")"; mkdir -p logs; : > logs/rc.txt
run() { name=$1; shift
  ( s=$(date +%s); Q089_TSV=logs/$name.a49.tsv Q092_F5TSV=logs/$name.f5.tsv Q095_FTSV=logs/$name.fchk.tsv \
      Q099_OUT=logs/$name.frz.tsv Q099_CHAIN=logs/$name.noscan.tsv timeout 1500 python3 -I zr99.py "$@" > logs/$name.out 2> logs/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> logs/rc.txt ) & }
run chain6  sample 49 12
run chain6b sample 50 12
run zr7     zr 7 400
run zr8     zr 8 3000
wait
