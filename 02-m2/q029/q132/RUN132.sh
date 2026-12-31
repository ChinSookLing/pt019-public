#!/bin/bash
# PT019-Q132: cl7chain_v4 (plane7 v3) runs, 2 lanes (sandbox only, WEB OFF). Wall cap ~50 min.
cd "$(dirname "$0")/logs"; : > rc.txt
Q126=/tmp/pt019a/02-m2/q029/q126/logs; Q111=/tmp/pt019a/02-m2/q029/q111/logs
job() { t=$(date +%s); timeout $1 python3 -I ../run132.py "${@:3}" > $2.log 2> $2.err; echo "$2 rc=$? wall=$(( $(date +%s) - t ))s" >> rc.txt; }
( job 1500 replay45 replay replay45 $Q126/chain45.out all; job 1200 replay46 replay replay46 $Q111/chain46.out all
  job 300 edge nat edge 3 20 edge; job 300 w6 nat w6 1 2000 w6 ) &
( job 1500 chain46 chain 46 8 chain46 $Q111/chain46.out; job 1500 chain45 chain 45 8 chain45 $Q126/chain45.out
  job 400 stress nat stress 2 3000 stress ) &
wait; echo DONE >> rc.txt
