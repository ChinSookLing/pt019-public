#!/bin/bash
# PT019-Q112: Q111 RUNLONG rerun under python3.13 (same jobs; two lanes v2 / v1)
cd "$(dirname "$0")"; : > logs/rc_long.txt
lane() { v=$1; for fam in fib pad pl; do t=$(date +%s); PT019_Q111_A49=$v timeout 1500 python3.13 -I -B long111.py $fam logs/long_${v}_$fam.tsv > logs/long_${v}_$fam.out 2> logs/long_${v}_$fam.err; echo "long $v $fam rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc_long.txt; done; }
lane v2 & lane v1 & wait; echo DONE >> logs/rc_long.txt
