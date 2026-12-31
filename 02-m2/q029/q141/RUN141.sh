#!/bin/bash
# PT019-Q141: Q133 sec 1 bound bound to the current chains' int_kernel entries (sandbox only, WEB OFF). 2 lanes.
cd "$(dirname "$0")/logs"; : > rc.txt
Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q111=/tmp/pt019a/02-m2/q029/q111/logs; B6=/workspace/work/pt019/q109/run/out
j7() { t=$(date +%s); lab=$2; timeout $1 python3 -I -B ../drive141.py cl7 $lab "${@:3}" > $lab.log 2> $lab.err; echo "$lab rc=$? wall=$(( $(date +%s) - t ))s" >> rc.txt; }
j6() { t=$(date +%s); lab=$2; Q089_TSV=$PWD/$lab.a49.tsv Q092_F5TSV=$PWD/$lab.f5.tsv Q095_FTSV=$PWD/$lab.fchk.tsv Q101_CHAIN=$PWD/$lab.chain.tsv \
  timeout $1 python3 -I -B ../drive141.py cl6 $lab "${@:3}" > $lab.out 2> $lab.err; r=$?
  cmp -s $lab.out $B6/${lab#c6_}.out && s=SAME || s=DIFF; echo "$lab rc=$r wall=$(( $(date +%s) - t ))s stdout_vs_q109=$s" >> rc.txt; }
( j7 900 c7_chain45 chain 45 8 cl7/chain45 $Q126/chain45.out; j7 1200 c7_chain46 chain 46 8 cl7/chain46 $Q111/chain46.out
  j7 300 c7_replay45 replay cl7/replay45 $Q126/chain45.out all; j7 300 c7_replay46 replay cl7/replay46 $Q111/chain46.out all
  j7 200 c7_edge nat edge 3 20 cl7/edge; j7 200 c7_w6 nat w6 1 2000 cl7/w6; j7 400 c7_stress nat stress 2 3000 cl7/stress ) &
( j6 900 c6_chain6 sample 49 12; j6 900 c6_chain6b sample 50 12; j6 900 c6_chain6s sample-signed 49 12
  j6 200 c6_edge edge 2 20; j6 200 c6_e0 e0 1 300; j6 200 c6_zr7 zr 7 400; j6 400 c6_zr8 zr 8 3000 ) &
wait; echo DONE >> rc.txt
