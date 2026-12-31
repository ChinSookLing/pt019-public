#!/bin/bash
# PT019-Q111: directed A49 plane tests through the real chain interface (g2cl7.w6 and the threefcl7.certify adapter)
cd "$(dirname "$0")"; : > logs/rc_long.txt
for fam in fib pad pl; do for v in v2 v1; do t=$(date +%s); PT019_Q111_A49=$v timeout 1500 nice -n 5 python3 -I long111.py $fam logs/long_${v}_$fam.tsv > logs/long_${v}_$fam.out 2> logs/long_${v}_$fam.err; echo "long $v $fam rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc_long.txt; done; done; echo DONE >> logs/rc_long.txt
