#!/bin/bash
# PT019-Q126: directed A49 sets (Q090 fib 56, pad/gcd 15, plane-low 35) through cl7chain_v2, A49 v2 only (v1 contrast not rerun)
cd "$(dirname "$0")"; : > logs/rc_dir.txt
for fam in pl fib pad; do t=$(date +%s); PT019_Q111_A49=v2 timeout 1500 nice -n 5 python3 -I long126.py $fam logs/long_v2_$fam.tsv > logs/long_v2_$fam.out 2> logs/long_v2_$fam.err; echo "long v2 $fam rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc_dir.txt; done; echo DONE >> logs/rc_dir.txt
