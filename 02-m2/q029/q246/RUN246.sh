#!/bin/bash
# PT019-Q246 driver: bash RUN246.sh OUTDIR   (python3 -I, assertions on, one lane, sequential). Six Q178 rerun jobs (RUN178.sh argv).
R=/tmp/pt019v/02-m2/q029; H=$R/q246; C6=$R/q178/chain6_v10.py; MF=$R/srczip/Q058/A/q058/m2_first.py; RT=/tmp/q230run
O=$(mkdir -p "$1" && cd "$1" && pwd); : > $O/rc.txt
run() { n=$1; shift; t=$(date +%s); timeout 600 python3 -I $H/k246.py $C6 $MF $RT $O/$n "$@" 2> $O/$n.err; echo "$n rc=$? wall=$(( $(date +%s) - t ))s" >> $O/rc.txt; }
run chain6 sample 49 12; run chain6b sample 50 12; run chain6s sample-signed 49 12; run edge edge 2 20; run zr7 zr 7 400; run zr8 zr 8 3000
echo DONE >> $O/rc.txt
