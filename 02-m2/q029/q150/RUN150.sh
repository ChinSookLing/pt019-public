#!/bin/bash
# PT019-Q150: Q137 seven CL6 commands (chain6_v7) + CL7 cl7chain_v4 chain 45x8 / 46x8 (+ edge) under drive150.py observers.
# Sandbox only, WEB OFF, stdlib only, 2 lanes. Stdout compared byte-for-byte with the Q137 / Q126 / Q132 baselines.
cd "$(dirname "$0")/logs"; : > rc.txt
B6=/workspace/work/pt019/q137/run/out; Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q132=/tmp/pt019a/02-m2/q029/q132/logs
j6() { t=$(date +%s); n=$2; lab=c6_$n
  Q089_TSV=$PWD/$lab.a49.tsv Q092_F5TSV=$PWD/$lab.f5.tsv Q095_FTSV=$PWD/$lab.fchk.tsv Q101_CHAIN=$PWD/$lab.chain.tsv Q137_R12TSV=$PWD/$lab.r12.tsv \
  timeout $1 python3 -I -B ../drive150.py cl6 $lab "${@:3}" > $lab.out 2> $lab.err; r=$?
  cmp -s $lab.out $B6/$n.out && s=SAME || s=DIFF; echo "$lab rc=$r wall=$(( $(date +%s) - t ))s stdout_vs_q137=$s" >> rc.txt; }
j7() { t=$(date +%s); lab=$2; timeout $1 python3 -I -B ../drive150.py cl7 $lab "${@:3}" > $lab.log 2> $lab.err; r=$?
  echo "$lab rc=$r wall=$(( $(date +%s) - t ))s" >> rc.txt; }
( j6 900 chain6 sample 49 12; j6 900 chain6b sample 50 12; j6 900 chain6s sample-signed 49 12
  j6 200 edge edge 2 20; j6 200 e0 e0 1 300; j6 200 zr7 zr 7 400; j6 400 zr8 zr 8 3000
  j7 1200 c7_chain45 chain 45 8 cl7/chain45 $Q126/chain45.out; j7 100 c7_edge nat edge 3 20 cl7/edge ) &
( j7 1500 c7_chain46 chain 46 8 cl7/chain46 $Q132/chain46.out ) &
wait; echo DONE >> rc.txt
