#!/bin/bash
# PT019-Q089 replay (TEST, no network, no K11). Needs: ../PT019-Q049-A02.zip (49aba8da...), cl7load v3.1 at
# /workspace/work/pt019/q029/g3/q067v3/cl7load.py (7272416b...) and the A49/C45 packages named in its MANIFEST.
set -e; cd "$(dirname "$0")"
echo "49aba8dae7d6436ffd5f68b3e83703a3118e1f63839c66c4a56e3337f262ef65  ../PT019-Q049-A02.zip" | sha256sum -c
if [ ! -d q049 ]; then mkdir q049 && (cd q049 && unzip -q ../../PT019-Q049-A02.zip); fi
(cd q049 && sha256sum -c SHA256SUMS)
sha256sum -c SHA256SUMS
mkdir -p rerun && cd rerun && ln -sf ../q049 q049 && cp ../chain6_v2.py ../compare.py ../nocall.py . && mkdir -p logs
pids=()
Q089_TSV=logs/chain6.a49.tsv  timeout 1200 python3 -I chain6_v2.py sample 49 12 > logs/chain6.out & pids+=($!)
Q089_TSV=logs/chain6b.a49.tsv timeout 1200 python3 -I chain6_v2.py sample 50 12 > logs/chain6b.out & pids+=($!)
Q089_TSV=logs/chain6s.a49.tsv timeout 1200 python3 -I chain6_v2.py sample-signed 49 12 > logs/chain6s.out & pids+=($!)
Q089_TSV=logs/edge.a49.tsv    timeout 1200 python3 -I chain6_v2.py edge 2 20 > logs/edge.out & pids+=($!)
timeout 1200 python3 -I chain6_v2.py e0 1 300 > logs/e0.out & pids+=($!)
( timeout 1200 python3 -I chain6_v2.py zr 7 400; timeout 1200 python3 -I chain6_v2.py zr 8 3000 ) > logs/zr.out & pids+=($!)
for p in "${pids[@]}"; do wait $p; done
python3 -I compare.py > logs/compare.out; python3 -I nocall.py chain6_v2.py > logs/nocall.out
for f in chain6 chain6b chain6s edge e0 zr compare nocall; do cmp logs/$f.out ../logs/$f.out && echo "$f.out identical"; done
for f in chain6 chain6b chain6s edge; do cmp logs/$f.a49.tsv ../logs/$f.a49.tsv && echo "$f.a49.tsv identical"; done
