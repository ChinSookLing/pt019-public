#!/bin/bash
# Q092 runner: every Q049 sec-8 command (as in Q089), chain6_v2.py -> chain6_v3.py; cap 1200 s per job
cd "$(dirname "$0")"; mkdir -p logs; : > logs/rc.txt
run() { name=$1; shift
  ( s=$(date +%s); Q089_TSV=logs/$name.a49.tsv Q092_F5TSV=logs/$name.f5.tsv Q092_KTSV=logs/$name.kc2.tsv \
      timeout 1200 python3 -I chain6_v3.py "$@" > logs/$name.out 2> logs/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> logs/rc.txt ) & }
run chain6  sample 49 12
run chain6b sample 50 12
run chain6s sample-signed 49 12
run edge    edge 2 20
run e0      e0 1 300
run zr7     zr 7 400
run zr8     zr 8 3000
wait
cat logs/zr7.out logs/zr8.out > logs/zr.out
