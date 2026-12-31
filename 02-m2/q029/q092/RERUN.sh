#!/bin/bash
# PT019-Q092 replay (TEST, no network, no K11). Needs: ../PT019-Q049-A02.zip (49aba8da...), cl7load v3.1 at
# /workspace/work/pt019/q029/g3/q067v3/cl7load.py (7272416b...) and the A49/C45/F5-INT packages named in its MANIFEST
# (F5-INT zip 66e2cfc7..., f5int.py 8ac56bce...), plus ../q089/logs (Q089 baseline) and ../q089/nocall.py (9ca8b5d4...).
set -e; cd "$(dirname "$0")"
echo "49aba8dae7d6436ffd5f68b3e83703a3118e1f63839c66c4a56e3337f262ef65  ../PT019-Q049-A02.zip" | sha256sum -c
echo "9ca8b5d448004fe60e729fe4ecba8c55f4e7eb475261d809b1f857a82fdb1a42  ../q089/nocall.py" | sha256sum -c
if [ ! -d q049 ]; then mkdir q049 && (cd q049 && unzip -q ../../PT019-Q049-A02.zip); fi
(cd q049 && sha256sum -c --quiet SHA256SUMS)
sha256sum -c --quiet SHA256SUMS
rm -rf rerun; mkdir -p rerun/logs && cd rerun && ln -s ../q049 q049 && cp ../chain6_v3.py ../compare.py ../routes.py ../zrfail.py ../RUNALL.sh .
./RUNALL.sh
python3 -I compare.py > logs/compare.out; python3 -I ../../q089/nocall.py chain6_v3.py > logs/nocall.out
Q089_LOGS=../../q089/logs python3 -I routes.py > logs/routes.out; python3 -I zrfail.py > logs/zrfail.out
for f in chain6 chain6b chain6s edge e0 zr zr7 zr8 compare nocall routes zrfail; do cmp logs/$f.out ../logs/$f.out && echo "$f.out identical"; done
for f in chain6 chain6b chain6s edge; do cmp logs/$f.a49.tsv ../logs/$f.a49.tsv && echo "$f.a49.tsv identical"; done
for f in chain6 chain6b chain6s edge zr7 zr8; do cmp logs/$f.f5.tsv ../logs/$f.f5.tsv && echo "$f.f5.tsv identical"; done
for f in chain6 chain6b chain6s; do cmp logs/$f.kc2.tsv ../logs/$f.kc2.tsv && echo "$f.kc2.tsv identical"; done
