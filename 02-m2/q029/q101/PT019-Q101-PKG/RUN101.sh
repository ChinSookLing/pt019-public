#!/bin/bash
# PT019-Q101 replay (TEST). Needs only python3 (stdlib) + unzip/sha256sum. Runs the seven Q049 sec-8 commands with chain6_v5.py.
# usage: bash RUN101.sh [pilot]     (pilot = small check, ~1-2 min)
set -euo pipefail; cd "$(dirname "$0")"
sha256sum -c --quiet INPUT.sha256 && echo "INPUT sha: all OK"
rm -rf ext out; mkdir -p ext/a49 ext/c45 ext/f5int out
python3 - <<'PY'
import zipfile
for z, d in (('zips/PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip', 'ext/a49'),
             ('zips/PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip', 'ext/c45'),
             ('zips/PT008-TFN-F5-INT-v1.0.zip', 'ext/f5int')):
    zipfile.ZipFile(z).extractall(d)
PY
: > out/rc.txt
run() { name=$1; shift
  ( s=$(date +%s); Q089_TSV=out/$name.a49.tsv Q092_F5TSV=out/$name.f5.tsv Q095_FTSV=out/$name.fchk.tsv Q101_CHAIN=out/$name.chain.tsv \
      timeout 7200 python3 -I chain6_v5.py "$@" > out/$name.out 2> out/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> out/rc.txt ) & }
if [ "${1:-}" = pilot ]; then
  run p_chain6 sample 49 2; run p_edge edge 2 2; run p_zr zr 7 40
else
  run chain6  sample 49 12; run chain6b sample 50 12; run chain6s sample-signed 49 12
  run edge edge 2 20; run e0 e0 1 300; run zr7 zr 7 400; run zr8 zr 8 3000
fi
wait
python3 -V > out/python.txt 2>&1
(cd out && sha256sum $(ls | grep -v -e '^rc.txt$' -e '^python.txt$' -e '\.err$' -e '^OUT.sha256$' | sort) > OUT.sha256)
cat out/rc.txt
if [ "${1:-}" != pilot ] && [ -f EXPECTED.sha256 ]; then (cd out && sha256sum -c ../EXPECTED.sha256 2>&1 | sed 's/^/expect: /' | tail -40) || true; fi
