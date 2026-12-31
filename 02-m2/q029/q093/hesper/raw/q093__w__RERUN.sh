#!/bin/sh
# PT019-Q093-A02 (Opus): rerun every TEST of this card. Layout: ../a49 (frozen A49), ../a49v2 (poly45 v2 + identical selector/lattice), ./ (this dir).
# Needs python3 (>= 3.9, CPython, default recursion limit 1000) and sha256sum. About 3 minutes; RERUN_LONG=1 adds about 5 minutes.
set -e
cd "$(dirname "$0")"
(cd .. && sha256sum -c w/SHA256SUMS.src)
python3 -I -c "import sys; assert sys.getrecursionlimit() == 1000, sys.getrecursionlimit()"
diff -u --label a49/poly45.py --label a49v2/poly45.py ../a49/poly45.py ../a49v2/poly45.py > poly45-v2.diff.re || true
cmp poly45-v2.diff poly45-v2.diff.re && rm poly45-v2.diff.re
python3 -I q093.py bytes > bytes.out
python3 -I callgraph.py ../a49 > callgraph.out
python3 -I callgraph.py ../a49v2 >> callgraph.out
python3 -I q093.py eq > eq.out
python3 -I q093.py rule 2 400 > rule.out
python3 -I q093.py degen 3 30000 > degen.out
python3 -I q093.py chord 4 300 > chord.out
python3 -I q093.py long > long.out
python3 -I q093.py select a49 990 999 1000 1001 1100 1101 > select_a49.out
python3 -I q093.py select a49v2 990 999 1000 1001 1100 1101 1500 3000 10000 > select_a49v2.out
# optional (about 5 minutes): one input past CPython's 4300-decimal-digit str limit, to show select() itself never converts to str
if [ "${RERUN_LONG:-0}" = 1 ]; then python3 -I q093.py select a49v2 25000 > select_a49v2_25000.out; fi
cat bytes.out callgraph.out eq.out rule.out degen.out chord.out long.out select_a49.out select_a49v2.out
