#!/bin/bash
# PT019-Q119: natural chain runs with the sys.monitoring PY_START counter (setprofile variant exceeded the wall cap), 2 lanes
cd "$(dirname "$0")"
for s in 45 46; do ( t=$(date +%s); timeout 1500 python3 -I q119prof.py naturalmon chain $s 8 logs/nat_chain$s 2> logs/nat_chain$s.err; echo "naturalmon chain $s 8 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt ) & done; wait
