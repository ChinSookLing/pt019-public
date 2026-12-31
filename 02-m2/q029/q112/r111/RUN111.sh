#!/bin/bash
# PT019-Q111: real CL7 chain (g2cl7) on the Q058/Q099 baselines; 2 cores -> two lanes
cd "$(dirname "$0")"; : > logs/rc.txt
lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 2400 python3.13 -I -B run111.py $1 $2 $3 logs/$4 2> logs/$4.err; echo "$4 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
lane "chain 45 8 chain45" "edge 3 20 edge" &
lane "chain 46 8 chain46" "stress 2 3000 stress" &
wait; echo DONE >> logs/rc.txt
