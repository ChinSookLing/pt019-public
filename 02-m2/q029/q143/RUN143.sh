#!/bin/bash
# PT019-Q143 reproduce. Run inside a copy of the Q137 run tree (frozen/q052, cl7/, ext/, zips/ = Q109 package bytes) with
# q137/chain6_v7.py (2a784d77...) and the q143 scripts beside it. Python 3.12.16, no network.
set -e; cd "$(dirname "$0")"; mkdir -p logs
Q143_WALL=100 python3 -I enum143.py 2 1.0 logs/enum_L2.tsv > logs/enum_L2.out 2>&1      # exhaustive echelon enumeration, LMAX=2
grep CAND logs/enum_L2.tsv | cut -f1 > logs/cand_L2.txt
Q143_TSV=logs/run143_L2.tsv python3 -I run143.py -f logs/cand_L2.txt > logs/run143_L2.out 2> logs/run143_L2.err   # full v7 path
python3 -I dump143.py logs/cand_L2.txt > logs/dump143.out                                          # all relations, ordered
python3 -I drops143.py logs/cand_L2.txt > logs/drops143.out 2>/dev/null                            # diagnostic: drop 0..3
