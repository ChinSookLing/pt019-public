#!/bin/bash
cd /tmp/t6; s=$(date +%s)
T6_TARGET=chain6_v10.py bash v10u_1/RUNT6.sh swap_v2.py; echo "v10u_1 $(( $(date +%s)-s ))" >> sets.txt
bash v9_1/RUNT6.sh chain6_v9.py; echo "v9_1 $(( $(date +%s)-s ))" >> sets.txt
T6_TARGET=chain6_v10.py bash v10u_2/RUNT6.sh swap_v2.py; echo "v10u_2 $(( $(date +%s)-s ))" >> sets.txt
bash v9_2/RUNT6.sh chain6_v9.py; echo "v9_2 $(( $(date +%s)-s ))" >> sets.txt
echo ALLDONE >> sets.txt
