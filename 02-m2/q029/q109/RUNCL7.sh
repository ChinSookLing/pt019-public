#!/bin/bash
cd "$(dirname "$0")"; : > logs/rc_cl7.txt
for s in 45 46; do ( t=$(date +%s); timeout 1500 python3 -I cl7replay109.py $s 4 logs/cl7_$s.tsv > logs/cl7_$s.out 2> logs/cl7_$s.err; echo "seed $s rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc_cl7.txt ) & done; wait; echo DONE >> logs/rc_cl7.txt
