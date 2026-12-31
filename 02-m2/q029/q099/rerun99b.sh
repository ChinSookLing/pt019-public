#!/bin/bash
# PT019-Q099 rerun B: same command lines as the reconstructed RERUN.sh (Q052, Q055), in fresh copies, except the numpy
# 'const' step runs as `python3` (no -I) because numpy is only in the sandbox user site (-I hides it). All other steps -I.
cd "$(dirname "$0")/rerun"; : > rerun99b.log
mk() { rm -rf $1; cp -r ../../srczip/$2/A/$3 $1; (cd $1 && rm -f *.out); }
mk q052n Q052 q052; mk q055n Q055 q055
( s=$(date +%s); cd q052n
  python3 -I zrd4.py lll 1 2000 > lll.out; python3 zrd4.py const > const.out; python3 -I zrd4.py stress 2 3000 > stress.out
  python3 -I zrd4.py chain 49 12 > chain_a.out; python3 -I zrd4.py chain 50 12 > chain_b.out
  sha256sum -c SHA256SUMS > ../q052n.check 2>&1; echo "q052n rc=$? OK=$(grep -c ': OK$' ../q052n.check) wall=$(( $(date +%s)-s ))s" >> ../rerun99b.log ) &
( s=$(date +%s); cd q055n
  python3 -I g1.py inv 1 5000 > inv.out; python3 -I g1.py lll 2 2000 > lll5.out; python3 g1.py const 3 200000 > const4.out
  python3 -I g1.py stress 4 3000 > stress5.out
  sha256sum -c SHA256SUMS > ../q055n.check 2>&1; echo "q055n rc=$? OK=$(grep -c ': OK$' ../q055n.check) wall=$(( $(date +%s)-s ))s" >> ../rerun99b.log ) &
wait; echo DONE >> rerun99b.log
