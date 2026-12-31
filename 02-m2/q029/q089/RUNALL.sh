#!/bin/bash
# Q089 background runner: every Q049 sec-8 command, chain6.py -> chain6_v2.py; cap 1200 s per job
cd "$(dirname "$0")"; mkdir -p logs; : > logs/rc.txt
run() { name=$1; tsv=$2; shift 2
  ( s=$(date +%s); Q089_TSV=$tsv timeout 1200 python3 -I chain6_v2.py "$@" > logs/$name.out 2> logs/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> logs/rc.txt ) & }
run chain6  logs/chain6.a49.tsv  sample 49 12
run chain6b logs/chain6b.a49.tsv sample 50 12
run chain6s logs/chain6s.a49.tsv sample-signed 49 12
run edge    logs/edge.a49.tsv    edge 2 20
run e0      ""                   e0 1 300
run zr7     ""                   zr 7 400
run zr8     ""                   zr 8 3000
wait
