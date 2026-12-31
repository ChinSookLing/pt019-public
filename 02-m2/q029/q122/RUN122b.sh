#!/bin/bash
# PT019-Q122: A49 per-invocation loop audit: long (Q090 fib 56 + plane-low 35 + pllong 70), directed random search 150 s
cd "$(dirname "$0")"
for job in "long logs/loop_long" "search 150 logs/loop_search"; do ( set -- $job; t=$(date +%s); timeout 1200 python3 -I q122loops.py "$@" > /dev/null 2> logs/$(basename ${@: -1}).err; echo "loops $* rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt ) & done; wait
