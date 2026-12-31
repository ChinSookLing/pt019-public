#!/bin/sh
# PT019-Q093 Hesper independent TEST rerun (sandbox, python3 -I, default recursion limit 1000). ~4 min on 2 cores.
set -e
cd "$(dirname "$0")"
sha256sum pkg_frozen/poly45.py pkg_frozen/selector.py pkg_frozen/lattice.py pkg_v2/poly45.py pkg_v2/selector.py pkg_v2/lattice.py
diff -u --label a49/poly45.py --label a49v2/poly45.py pkg_frozen/poly45.py pkg_v2/poly45.py > /tmp/q093_regen.diff || true
echo "9ebd219e6b20ad511dce369c853d8a0b78eaf822d7e0b8523c6f5e8dddedf610  /tmp/q093_regen.diff" | sha256sum -c
python3 -I hesper_q093_test.py eq
for s in 1 2 3; do python3 -I hesper_q093_test.py eq2 $s 40000; done
for s in 11 12 13 14; do python3 -I hesper_q093_test.py rule $s 250; done
python3 -I hesper_q093_test.py sel 21 600
NS=$(cat logs/long_ns.txt)
python3 -I hesper_q093_test.py long pkg_frozen $NS
python3 -I hesper_q093_test.py long pkg_v2 $NS
