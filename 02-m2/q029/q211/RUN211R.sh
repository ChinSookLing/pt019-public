#!/bin/bash
# PT019-Q211 regression: sh RUN211R.sh OUTDIR.  (A) the RUN132.sh seven commands + RUN132b.sh dir4/dir5 (same argv, timeouts) run
# through swap211.py (cl7chain_v5-test) on q132/run132.py unchanged; (B) the Q210 T3b frozen modes/seeds, frozen (old) and v5.
# 2 lanes.  rc + wall in OUTDIR/rc.txt.  Compare with cmp211.py.
H=/tmp/pt019a/02-m2/q029/q211; Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q111=/tmp/pt019a/02-m2/q029/q111/logs
mkdir -p "$1"; cd "$1"; : > rc.txt
job() { t=$(date +%s); timeout $1 python3 -I $H/swap211.py /tmp/pt019a/02-m2/q029/q132/run132.py "${@:3}" > $2.log 2> $2.err; echo "$2 rc=$? wall=$(( $(date +%s) - t ))s" >> rc.txt; }
mj() { t=$(date +%s); timeout 1800 python3 -I $H/mode211.py $1 $2 $3 $4 > m_$1_$2_$3.out 2> /dev/null; echo "m_$1_$2_$3 rc=$? wall=$(( $(date +%s) - t ))s" >> rc.txt; }
( job 1500 replay45 replay replay45 $Q126/chain45.out all; job 1200 replay46 replay replay46 $Q111/chain46.out all
  job 300 edge nat edge 3 20 edge; job 300 w6 nat w6 1 2000 w6; job 400 stress nat stress 2 3000 stress
  job 600 dir4 dir 4 130 30 dir4 600; job 600 dir5 dir 5 130 30 dir5 600
  for w in old v5; do for s in 1 2; do mj $w w6 $s 400; done; for s in 1 2 3; do mj $w stress $s 300; mj $w edge $s 4; done; done ) &
( job 1500 chain46 chain 46 8 chain46 $Q111/chain46.out; job 1500 chain45 chain 45 8 chain45 $Q126/chain45.out
  for w in old v5; do for s in 1 2 3; do mj $w chain $s 1; done; done ) &
wait; echo DONE >> rc.txt
