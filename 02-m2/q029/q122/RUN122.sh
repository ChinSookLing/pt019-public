#!/bin/bash
# PT019-Q122: natural A49 call-graph runs, 2 lanes (sandbox only)
cd "$(dirname "$0")"; : > logs/rc.txt
lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 1500 python3 -I q122prof.py "$@" 2> logs/$(basename ${@: -1}).err; echo "$* rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
lane "cl6 edge 2 20 logs/nat6_edge" "cl6 sample 49 12 logs/nat6_chain49" "cl7 stress 2 300 logs/nat7_stress" &
lane "cl7 edge 3 20 logs/nat7_edge" "cl7 chain 45 8 logs/nat7_chain45" "cl6 sample-signed 49 12 logs/nat6_chain49s" &
wait; echo DONE >> logs/rc.txt
