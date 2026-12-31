#!/bin/bash
# PT019-Q109 long-input / plane-low regression, v1 (chain6_v5) vs v2 (chain6_v6); python3.13 -I -B, default recursion limit
cd "$(dirname "$0")"; : > logs/rc_long.txt
for v in v1 v2; do for f in fib pl pllong; do
  ( s=$(date +%s); timeout 1500 python3.13 -I -B q109_long.py $v $f logs/long_${v}_${f}.tsv > logs/long_${v}_${f}.out 2> logs/long_${v}_${f}.err
    echo "$v $f rc=$? wall=$(( $(date +%s) - s ))s" >> logs/rc_long.txt ) &
done; done; wait; echo DONE >> logs/rc_long.txt
