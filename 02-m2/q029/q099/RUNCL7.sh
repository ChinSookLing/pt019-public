#!/bin/bash
# PT019-Q099: g2 chain under passive instrumentation; stdout must equal Q058 chain7a.out / chain7b.out
cd "$(dirname "$0")"; mkdir -p logs
( timeout 1800 python3 -I cl7path99.py 45 8 > logs/cl7a.out 2> logs/cl7a.err; echo "cl7a rc=$?" >> logs/rc_cl7.txt ) &
( timeout 1800 python3 -I cl7path99.py 46 8 > logs/cl7b.out 2> logs/cl7b.err; echo "cl7b rc=$?" >> logs/rc_cl7.txt ) &
wait
