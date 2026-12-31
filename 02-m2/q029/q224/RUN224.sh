#!/bin/bash
# PT019-Q224 driver: bash RUN224.sh OUTDIR   (python3.12 -I -B, assertions on, no -O; ONE lane, every job strictly sequential, same machine)
#  q/   Q221 job set through rt224.py (v6-lr7 + FP1): run132 edge, run132 replay45, test218 D xs0chain 55/60/100  (Q222-A00 sec. 2)
#  a/   Q218 test218.py jobs (q218/jobs218.txt) through fp224.py, ulimit -v 3000000 as RUN218.sh
#  t/   Q211 T4/T5 jobs (q211/jobs211.txt) through fp224.py -> q218/test218t.py, ulimit -v 2000000, Q211_MEMCAP=2GB as RUN218.sh
#  r/   Q211 RUN211R regression (q132/run132.py jobs + mode218 v5 jobs) through fp224.py, same names / timeouts as RUN218.sh
# stdout deterministic; wall clock / loadavg only in .err, *.rt.json, rc.txt (excluded from h).  Hash: python3.12 -I hash224.py OUTDIR
H=/tmp/pt019a/02-m2/q029/q224; Q218=/tmp/pt019a/02-m2/q029/q218; Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q111=/tmp/pt019a/02-m2/q029/q111/logs
RUN132=/tmp/pt019a/02-m2/q029/q132/run132.py; PY="python3.12 -I -B"
O=$(mkdir -p "$1" && cd "$1" && pwd); mkdir -p $O/q $O/a $O/t $O/r; : > $O/rc.txt
st() { echo "$1 rc=$2 wall=$(( $(date +%s) - $3 ))s load=$(cut -d' ' -f1-3 /proc/loadavg)" >> $O/rc.txt; }
cd $O/q
t=$(date +%s); timeout 1800 $PY $H/rt224.py edge $RUN132 nat edge 3 20 edge > edge.log 2> edge.err; st q_edge $? $t
t=$(date +%s); timeout 1800 $PY $H/rt224.py replay45 $RUN132 replay replay45 $Q126/chain45.out all > replay45.log 2> replay45.err; st q_replay45 $? $t
for e in 55 60 100; do t=$(date +%s); timeout 600 $PY $H/rt224.py xs0_$e $Q218/test218.py D xs0chain $e > xs0_$e.txt 2> xs0_$e.err; st q_xs0_$e $? $t; done
n=1; while read -r job; do k=$(printf %02d $n); t=$(date +%s)
  ( ulimit -v 3000000; FP224_CNT=$O/a/$k.fp.json timeout 1800 $PY -u $H/fp224.py $Q218/test218.py $job > $O/a/$k.txt 2> $O/a/$k.err ); st "a$k" $? $t
  n=$((n+1)); done < $Q218/jobs218.txt
n=1; while read -r job; do k=$(printf %02d $n); t=$(date +%s)
  ( ulimit -v 2000000; Q211_MEMCAP=2GB FP224_CNT=$O/t/$k.fp.json timeout 1800 $PY -u $H/fp224.py $Q218/test218t.py $job > $O/t/$k.txt 2> $O/t/$k.err ); st "t$k" $? $t
  n=$((n+1)); done < /tmp/pt019a/02-m2/q029/q211/jobs211.txt
cd $O/r
job() { t=$(date +%s); FP224_CNT=$O/r/$2.fp.json timeout $1 $PY $H/fp224.py $RUN132 "${@:3}" > $2.log 2> $2.err; st r_$2 $? $t; }
mj() { t=$(date +%s); FP224_CNT=$O/r/m_v6_$1_$2.fp.json timeout 3600 $PY $H/fp224.py $Q218/mode218.py v5 $1 $2 $3 > $O/r/m_v6_$1_$2.out 2> /dev/null; st m_v6_$1_$2 $? $t; }
job 3600 replay45 replay replay45 $Q126/chain45.out all; job 3600 replay46 replay replay46 $Q111/chain46.out all
job 3600 edge nat edge 3 20 edge; job 600 w6 nat w6 1 2000 w6; job 900 stress nat stress 2 3000 stress
job 1200 dir4 dir 4 130 30 dir4 600; job 1200 dir5 dir 5 130 30 dir5 600
for s in 1 2; do mj w6 $s 400; done; for s in 1 2 3; do mj stress $s 300; mj edge $s 4; done
job 3600 chain46 chain 46 8 chain46 $Q111/chain46.out; job 3600 chain45 chain 45 8 chain45 $Q126/chain45.out
for s in 1 2 3; do mj chain $s 1; done
echo DONE >> $O/rc.txt
