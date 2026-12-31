#!/bin/bash
# PT019-Q099: rerun each RERUN.sh in a clean copy (generated outputs deleted first), then sha256sum -c the zip's own SHA256SUMS
# NOTE: the first Q099 run (rerun/rerun99.log) also deleted q066/loops.tsv by mistake; restored, then 9/9 (q066.check2). q066/loops.tsv is a static input
# (not written by bounds.py) and must stay. Q052/Q055 'const' needs numpy, hidden by -I in this sandbox: see rerun99b.sh.
cd "$(dirname "$0")"; rm -rf rerun; mkdir rerun
for n in Q052 Q055 Q058 Q066; do l=$(echo $n | tr Q q); cp -r ../srczip/$n/A/$l rerun/$l; [ -f ../srczip/$n/B/$l/RERUN.sh ] && cp ../srczip/$n/B/$l/RERUN.sh rerun/$l/
  (cd rerun/$l && rm -f *.out hkz_levels.tsv lll1_runs.tsv); done
cd rerun; : > rerun99.log
for l in q052 q055 q058 q066; do
 ( s=$(date +%s); cd $l; sh RERUN.sh > ../$l.rerun.stdout 2> ../$l.rerun.stderr; rc=$?
   sha256sum -c SHA256SUMS > ../$l.check 2>&1; c=$?
   echo "$l RERUN rc=$rc sha256sum-c rc=$c OK=$(grep -c ': OK$' ../$l.check) FAIL=$(grep -vc ': OK$' ../$l.check) wall=$(( $(date +%s)-s ))s" >> ../rerun99.log ) &
done; wait; echo DONE >> rerun99.log
