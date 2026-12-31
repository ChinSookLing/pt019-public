#!/bin/bash
# PT019-Q122: rerun of the loop audit (poly45 egcd counted by backward JUMP events; n=2 LLL bound check added), 2 lanes
cd "$(dirname "$0")"
for job in "long logs/loop_long" "natural logs/loop_natural"; do ( set -- $job; t=$(date +%s); timeout 900 python3 -I q122loops.py "$@" > /dev/null 2> logs/$(basename ${@: -1}).err; echo "loops $* rc=$? wall=$(( $(date +%s) - t ))s (rerun)" >> logs/rc.txt ) & done; wait
