#!/bin/bash
# PT019-Q132: directed dim 4/5 sets of Q130 (same seeds/counts) through cl7chain_v4, compared row by row with Q130 (extra R7 check)
cd "$(dirname "$0")/logs"; : > rc_b.txt
job() { t=$(date +%s); timeout $1 python3 -I ../run132.py "${@:3}" > $2.log 2> $2.err; echo "$2 rc=$? wall=$(( $(date +%s) - t ))s" >> rc_b.txt; }
job 600 dir4 dir 4 130 30 dir4 600; job 600 dir5 dir 5 130 30 dir5 600; job 600 dir4b dir 4 1301 150 dir4b 600; job 600 dir5b dir 5 1302 150 dir5b 600
echo DONE >> rc_b.txt
