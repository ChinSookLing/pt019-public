#!/bin/bash
# PT019-Q154 direct runs (selfcheck154.py == selfcheck152.py byte-identical). WEB OFF, stdlib only.
cd "$(dirname "$0")/logs"
A=/tmp/pt019a/02-m2/q029/q093/hesper/pkg_v2
( s=$(date +%s); timeout 2400 python3 -I -B ../selfcheck154.py direct $A 152 20000 > direct154.out 2>&1; echo rc=$? >> direct154.out; echo "direct rc wall=$(( $(date +%s)-s ))s" >> rc_direct.txt ) &
( s=$(date +%s); timeout 2400 python3 -I -B ../selfcheck154.py direct $A 152 20000 --finite $A/finite.json > direct154_finite.out 2>&1; echo rc=$? >> direct154_finite.out; echo "direct_finite wall=$(( $(date +%s)-s ))s" >> rc_direct.txt ) &
wait; echo DONE >> rc_direct.txt
