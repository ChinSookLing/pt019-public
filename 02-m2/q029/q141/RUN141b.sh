#!/bin/bash
# PT019-Q141 lane B': CL6 primary = chain6_v7 (Q137, 2a784d77...), Q137 RUN137 seven commands, same argv/env.
cd "$(dirname "$0")/logs"; : > rc_b.txt; B7=/workspace/work/pt019/q137/run/out
j6() { t=$(date +%s); lab=$2; Q089_TSV=$PWD/$lab.a49.tsv Q092_F5TSV=$PWD/$lab.f5.tsv Q095_FTSV=$PWD/$lab.fchk.tsv Q101_CHAIN=$PWD/$lab.chain.tsv Q137_R12TSV=$PWD/$lab.r12.tsv \
  timeout $1 python3 -I -B ../drive141.py cl6v7 $lab "${@:3}" > $lab.out 2> $lab.err; r=$?
  cmp -s $lab.out $B7/${lab#c6v7_}.out && s=SAME || s=DIFF; echo "$lab rc=$r wall=$(( $(date +%s) - t ))s stdout_vs_q137=$s" >> rc_b.txt; }
j6 900 c6v7_chain6 sample 49 12; j6 900 c6v7_chain6b sample 50 12; j6 900 c6v7_chain6s sample-signed 49 12
j6 200 c6v7_edge edge 2 20; j6 200 c6v7_e0 e0 1 300; j6 200 c6v7_zr7 zr 7 400; j6 400 c6v7_zr8 zr 8 3000
echo DONE >> rc_b.txt
