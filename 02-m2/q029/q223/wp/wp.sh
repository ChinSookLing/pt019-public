#!/bin/bash
cd "$(dirname "$0")/run"; mkdir -p ../wp
lane() { h=$1
  for c in "chain6 sample 49 12" "chain6b sample 50 12" "chain6s sample-signed 49 12" "edge edge 2 20"; do set -- $c; n=$1; shift
    s=$(date +%s); timeout 3000 python3.12 -I ../wprobe.py chain6_v10.py ../wp/$h.$n.json "$@" > ../wp/$h.$n.out 2> ../wp/$h.$n.err; echo "$h $n rc=$? wall=$(( $(date +%s)-s ))s" >> ../wp/rc.txt; done; }
: > ../wp/rc.txt; lane h1 & lane h2 & wait; echo DONE >> ../wp/rc.txt
