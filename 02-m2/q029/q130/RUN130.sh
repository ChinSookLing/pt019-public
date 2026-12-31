#!/bin/bash
# PT019-Q130: cl7chain_v3 regression + directed dim 0/4/5 via dispatch7; 2 lanes (sandbox only, WEB OFF). Wall cap ~45 min total.
cd "$(dirname "$0")/logs"; : > rc.txt
job() { t=$(date +%s); timeout $1 python3 -I ../run130.py "${@:3}" > $2.log 2> $2.err; echo "$2 rc=$? wall=$(( $(date +%s) - t ))s" >> rc.txt; }
( job 1500 replay45 replay replay45 1,3,4,5,13,6,7,23,14,0,16,9,2,20,15,21,18,17 ) &
( job 120 bad bad bad; job 300 edge nat edge 3 20 edge; job 300 w6 nat w6 1 2000 w6; job 400 stress nat stress 2 3000 stress
  job 700 dir5 dir 5 130 30 dir5 600; job 700 dir4 dir 4 130 30 dir4 600; job 500 dir0 dir 0 130 30 dir0 400 ) &
wait; echo DONE >> rc.txt
