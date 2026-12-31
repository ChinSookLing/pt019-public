#!/bin/bash
# PT019-Q161: Q150 RUN150.sh CL6 seven commands under drive161.py (= drive150 re-pointed to chain6_v8). Sandbox, WEB OFF, stdlib.
cd "$(dirname "$0")"; : > rc.txt
B6=/workspace/work/pt019/q161/run/out
j6() { t=$(date +%s); n=$2; lab=c6_$n
  Q089_TSV=$PWD/$lab.a49.tsv Q092_F5TSV=$PWD/$lab.f5.tsv Q095_FTSV=$PWD/$lab.fchk.tsv Q101_CHAIN=$PWD/$lab.chain.tsv Q137_R12TSV=$PWD/$lab.r12.tsv \
  timeout $1 python3 -I -B ../drive161.py cl6 $lab "${@:3}" > $lab.out 2> $lab.err; r=$?
  cmp -s $lab.out $B6/$n.out && s=SAME || s=DIFF; echo "$lab rc=$r wall=$(( $(date +%s) - t ))s stdout_vs_q161run=$s" >> rc.txt; }
( j6 900 chain6 sample 49 12; j6 200 edge edge 2 20; j6 200 e0 e0 1 300; j6 200 zr7 zr 7 400 ) &
( j6 900 chain6b sample 50 12; j6 900 chain6s sample-signed 49 12; j6 400 zr8 zr 8 3000 ) &
wait; echo DONE >> rc.txt
