#!/bin/bash
# PT019-Q124: ZR/kernel natural call-graph + loop audit runs (2 lanes), then directed inputs (sandbox only, WEB OFF)
cd "$(dirname "$0")"; : > logs/rc.txt
lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 1500 python3 -I q124prof.py "$@" 2> logs/$(basename ${@: -1}).err; echo "$* rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
lane "cl6 sample 49 12 logs/nat6_chain49" "cl6 sample-signed 49 12 logs/nat6_chain49s" "cl6 edge 2 20 logs/nat6_edge" "cl6 zr 7 400 logs/nat6_zr7" &
lane "cl7 chain 45 8 logs/nat7_chain45" "cl7 stress 2 300 logs/nat7_stress" "cl7 edge 3 20 logs/nat7_edge" &
wait
lane "direct 240 logs/dir124"
echo DONE >> logs/rc.txt
