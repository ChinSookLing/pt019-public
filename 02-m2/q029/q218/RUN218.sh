#!/bin/bash
# PT019-Q218 joint regression of cl7chain_v6-lr7: bash RUN218.sh OUTDIR   (python3.12 -I, assertions on; 2 lanes)
#  a/  test218.py jobs (jobs218.txt): natural LR7-exit hits (Q213 generator) with old r7_read comparison, directed boundaries, ILL, ACC
#  t/  Q211 T4/T5 jobs (q211/jobs211.txt) through test218t.py (= test211 under swap218), 2 GB address-space cap as in Q211
#  r/  Q211 RUN211R regression (q132/run132.py jobs + g2cl7 mode jobs) through swap218 / mode218; compared by cmp218.py with q211/reg/run1
# stdout per job deterministic; wall times only in rc.txt / .err (excluded from h).  Hash: python3.12 -I hash218.py OUTDIR
H=/tmp/pt019a/02-m2/q029/q218; Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q111=/tmp/pt019a/02-m2/q029/q111/logs; PY="python3.12 -I"
O=$(mkdir -p "$1" && cd "$1" && pwd); mkdir -p $O/a $O/t $O/r; : > $O/rc.txt
laneA() {
  n=1; while read -r job; do t=$(date +%s); ( ulimit -v 3000000; timeout 1800 $PY -B -u $H/test218.py $job > $O/a/$(printf %02d $n).txt 2> $O/a/$(printf %02d $n).err )
    echo "a$(printf %02d $n) rc=$? wall=$(( $(date +%s) - t ))s : $job" >> $O/rc.txt; n=$((n+1)); done < $H/jobs218.txt
  n=1; while read -r job; do t=$(date +%s); ( ulimit -v 2000000; Q211_MEMCAP=2GB timeout 1800 $PY -B -u $H/test218t.py $job > $O/t/$(printf %02d $n).txt 2> $O/t/$(printf %02d $n).err )
    echo "t$(printf %02d $n) rc=$? wall=$(( $(date +%s) - t ))s : $job" >> $O/rc.txt; n=$((n+1)); done < /tmp/pt019a/02-m2/q029/q211/jobs211.txt
}
job() { t=$(date +%s); ( cd $O/r; timeout $1 $PY $H/swap218.py /tmp/pt019a/02-m2/q029/q132/run132.py "${@:3}" > $2.log 2> $2.err ); echo "r_$2 rc=$? wall=$(( $(date +%s) - t ))s" >> $O/rc.txt; }
mj() { t=$(date +%s); timeout 3600 $PY $H/mode218.py v5 $1 $2 $3 > $O/r/m_v6_$1_$2.out 2> /dev/null; echo "m_v6_$1_$2 rc=$? wall=$(( $(date +%s) - t ))s" >> $O/rc.txt; }
laneB() {
  job 3600 replay45 replay replay45 $Q126/chain45.out all; job 3600 replay46 replay replay46 $Q111/chain46.out all
  job 3600 edge nat edge 3 20 edge; job 600 w6 nat w6 1 2000 w6; job 900 stress nat stress 2 3000 stress
  job 1200 dir4 dir 4 130 30 dir4 600; job 1200 dir5 dir 5 130 30 dir5 600
  for s in 1 2; do mj w6 $s 400; done; for s in 1 2 3; do mj stress $s 300; mj edge $s 4; done
  job 3600 chain46 chain 46 8 chain46 $Q111/chain46.out; job 3600 chain45 chain 45 8 chain45 $Q126/chain45.out
  for s in 1 2 3; do mj chain $s 1; done
}
laneA & laneB & wait; echo DONE >> $O/rc.txt
