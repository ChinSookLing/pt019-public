#!/bin/bash
# PT019-Q126: natural regression on cl7chain_v2 (R7 witness, no C45 fallback), Q111 sizes; 2 cores -> two lanes (sandbox only, WEB OFF)
cd "$(dirname "$0")"; : > logs/rc.txt
lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 2400 python3 -I run126.py $1 $2 $3 logs/$4 2> logs/$4.err; echo "$4 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
lane "chain 45 8 chain45" "edge 3 20 edge" "w6 1 2000 w6" &
lane "chain 46 8 chain46" "stress 2 3000 stress" &
wait; echo DONE >> logs/rc.txt
