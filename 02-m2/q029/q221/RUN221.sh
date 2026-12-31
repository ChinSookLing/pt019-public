#!/bin/bash
# PT019-Q221 driver: bash RUN221.sh OUTDIR   (python3.12 -I, assertions on, no -O; ONE lane, jobs strictly sequential, same machine)
#  a/dir5_cok.txt   test221.py: dim 5 per-site C_ok on the 30 Q218 run132 dir5 inputs from dispatch7.dispatch7 (Q220-A00 sec. 4)
#  r/v6, r/v5       rt221.py runtime reconciliation (Q220-A00 sec. 5): run132 edge, run132 replay45 (v6 and v5), XS[0] chain 2^55/60/100 (v6)
# stdout deterministic; wall clock / peak memory only in .err, *.rt.json, rc.txt (excluded from h).  Hash: python3.12 -I hash221.py OUTDIR
H=/tmp/pt019a/02-m2/q029/q221; Q126=/tmp/pt019a/02-m2/q029/q126/logs; RUN132=/tmp/pt019a/02-m2/q029/q132/run132.py
T218=/tmp/pt019a/02-m2/q029/q218/test218.py; PY="python3.12 -I -B"
O=$(mkdir -p "$1" && cd "$1" && pwd); mkdir -p $O/a $O/r/v6 $O/r/v5; : > $O/rc.txt
st() { echo "$1 rc=$2 wall=$(( $(date +%s) - $3 ))s" >> $O/rc.txt; }
t=$(date +%s); timeout 1800 $PY -u $H/test221.py 30 > $O/a/dir5_cok.txt 2> $O/a/dir5_cok.err; st a_dir5_cok $? $t
for cfg in v6 v5; do
  cd $O/r/$cfg
  t=$(date +%s); timeout 1800 $PY $H/rt221.py $cfg edge $RUN132 nat edge 3 20 edge > edge.log 2> edge.err; st r_${cfg}_edge $? $t
  t=$(date +%s); timeout 1800 $PY $H/rt221.py $cfg replay45 $RUN132 replay replay45 $Q126/chain45.out all > replay45.log 2> replay45.err; st r_${cfg}_replay45 $? $t
done
cd $O/r/v6
for e in 55 60 100; do t=$(date +%s); timeout 600 $PY $H/rt221.py v6 xs0_$e $T218 D xs0chain $e > xs0_$e.txt 2> xs0_$e.err; st r_v6_xs0_$e $? $t; done
echo DONE >> $O/rc.txt
