#!/bin/bash
# PT019-Q111: fresh stand-in baseline (frozen Q058 g2.py, read-only, -B) in this environment, for the comparison
cd "$(dirname "$0")"; F=/workspace/work/pt019/q029/q099/frozen/q058; O=$PWD/logs/standin
for s in 45 46; do ( cd $F; t=$(date +%s); timeout 1500 python3 -I -B g2.py chain $s 8 > $O/chain$s.out 2> $O/chain$s.err; echo "standin chain $s rc=$? wall=$(( $(date +%s) - t ))s" >> $O/rc.txt ) & done; wait; echo DONE >> $O/rc.txt
