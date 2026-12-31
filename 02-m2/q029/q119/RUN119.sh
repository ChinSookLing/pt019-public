#!/bin/bash
# PT019-Q119: profiled runs, 2 lanes (sandbox only)
cd "$(dirname "$0")"; : > logs/rc.txt
lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 1700 python3 -I q119prof.py "$@" 2> logs/$(basename ${@: -1}).err; echo "$* rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
lane "natural chain 45 8 logs/nat_chain45" &
lane "force 7 452 20000 logs/force" "natural edge 3 20 logs/nat_edge" "natural stress 2 300 logs/nat_stress" "natural chain 46 8 logs/nat_chain46" &
wait; echo DONE >> logs/rc.txt
