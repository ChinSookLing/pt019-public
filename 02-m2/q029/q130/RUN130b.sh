#!/bin/bash
# PT019-Q130: remaining chain45 lines (larger R7 families), one process per line so partial results persist; stop at ~1400 s
cd "$(dirname "$0")/logs"; : > rc_b.txt; while pgrep -f "run130.py replay replay45 " > /dev/null; do sleep 5; done; T0=$(date +%s)
for i in 10 12 22 8 11 19; do left=$(( 1400 - ($(date +%s) - T0) )); [ $left -le 60 ] && { echo "replay45_$i skipped (wall cap)" >> rc_b.txt; continue; }
  t=$(date +%s); timeout $left python3 -I ../run130.py replay replay45_$i $i > replay45_$i.log 2> replay45_$i.err; echo "replay45_$i rc=$? wall=$(( $(date +%s) - t ))s" >> rc_b.txt; done; echo DONE >> rc_b.txt
