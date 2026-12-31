#!/bin/bash
# PT019-Q230 driver: bash RUN230.sh OUTDIR C6RUN   (python3.12 -I -B, assertions on; ONE lane, strictly sequential, nice 10)
# Must see the archive at /tmp/pt019a (Q224 tools hard-code it): run inside a private namespace that binds this clone there, e.g.
#   unshare -rm sh -c 'mount --bind /tmp/pt019a2 /tmp/pt019a && bash RUN230.sh OUT /tmp/q230run'
# C6RUN = copy of the Q178 run tree (chain6_v10.py 33ab17e7 + frozen/ cl7/ ext/ zips/), read-only.
#  q/  CL7 cl7chain_v6-lr7 + FP1 (the Q224 q/ configuration) with Q230 probes: run132 edge (nat edge 3 20), replay45 (Q126 chain45.out all;
#      Q230_GSO_TRACE=1 for the per-gso Fraction-op count)
#  c6/ CL6 chain6_v10: sample 49 12 (USE_ZR True: R2 + B5), sample-signed 49 12 (USE_ZR False: R2 + B7)
H=/tmp/pt019a/02-m2/q029/q230; RUN132=/tmp/pt019a/02-m2/q029/q132/run132.py; Q126=/tmp/pt019a/02-m2/q029/q126/logs
PY="nice -n 10 python3.12 -I -B"; C6=$2
O=$(mkdir -p "$1" && cd "$1" && pwd); mkdir -p $O/q $O/c6; : > $O/rc.txt
st() { echo "$1 rc=$2 wall=$(( $(date +%s) - $3 ))s load=$(cut -d' ' -f1-3 /proc/loadavg)" >> $O/rc.txt; }
cd $O/q
t=$(date +%s); timeout 1800 $PY $H/wp230.py edge $RUN132 nat edge 3 20 edge > edge.log 2> edge.err; st q_edge $? $t
t=$(date +%s); Q230_GSO_TRACE=1 timeout 1800 $PY $H/wp230.py replay45 $RUN132 replay replay45 $Q126/chain45.out all > replay45.log 2> replay45.err; st q_replay45 $? $t
cd $O/c6
t=$(date +%s); timeout 1800 $PY $H/wp230c6.py $C6/chain6_v10.py chain6.json sample 49 12 > chain6.out 2> chain6.err; st c6_chain6 $? $t
t=$(date +%s); timeout 1800 $PY $H/wp230c6.py $C6/chain6_v10.py chain6s.json sample-signed 49 12 > chain6s.out 2> chain6s.err; st c6_chain6s $? $t
echo DONE >> $O/rc.txt
