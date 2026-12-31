#!/bin/bash
# PT019-Q095 replay (TEST, no network, no K11). Needs: ../PT019-Q049-A02.zip (49aba8da...), cl7load v3.1 at
# /workspace/work/pt019/q029/g3/q067v3/cl7load.py (7272416b...) and the A49/C45/F5-INT packages named in its MANIFEST
# (F5-INT zip 66e2cfc7..., f5int.py 8ac56bce...), plus ../q092/logs (Q092 baseline for compare95.py).
set -e; cd "$(dirname "$0")"
echo "49aba8dae7d6436ffd5f68b3e83703a3118e1f63839c66c4a56e3337f262ef65  ../PT019-Q049-A02.zip" | sha256sum -c
echo "7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0  /workspace/work/pt019/q029/g3/q067v3/cl7load.py" | sha256sum -c
echo "d22cbc0068d196313c42aeeab4063918b004a1c33a44ca52d86e4093e7ba77ad  ../q092/chain6_v3.py" | sha256sum -c
if [ ! -d q049 ]; then mkdir q049 && (cd q049 && unzip -q ../../PT019-Q049-A02.zip); fi
(cd q049 && sha256sum -c --quiet SHA256SUMS)
sha256sum -c --quiet SHA256SUMS
(cd ../q092 && sha256sum -c --quiet SHA256SUMS)
rm -rf rerun; mkdir -p rerun/logs && cd rerun && ln -s ../q049 q049 && cp ../chain6_v4.py ../compare95.py ../nocall95.py ../RUNALL.sh .
./RUNALL.sh
Q092_LOGS=../../q092/logs python3 -I compare95.py > logs/compare95.out; python3 -I nocall95.py chain6_v4.py > logs/nocall95.out
for f in chain6 chain6b chain6s edge e0 zr7 zr8 zr compare95 nocall95; do cmp logs/$f.out ../logs/$f.out && echo "$f.out identical"; done
for f in chain6 chain6b chain6s edge; do cmp logs/$f.a49.tsv ../logs/$f.a49.tsv && echo "$f.a49.tsv identical"; done
for f in chain6 chain6b chain6s edge zr7 zr8; do cmp logs/$f.f5.tsv ../logs/$f.f5.tsv && echo "$f.f5.tsv identical"; done
for f in chain6 chain6b chain6s zr7 zr8; do cmp logs/$f.fchk.tsv ../logs/$f.fchk.tsv && echo "$f.fchk.tsv identical"; done
