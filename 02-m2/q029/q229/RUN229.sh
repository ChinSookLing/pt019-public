#!/bin/bash
# PT019-Q229 driver: bash RUN229.sh  -- runs test229.py twice (h1, h2), python3.12 -I -B -u, assertions on; stdout compared byte for byte.
H=/tmp/pt019a/02-m2/q029/q229; PY="python3.12 -I -B -u"; cd $H; mkdir -p runs/h1 runs/h2
for h in h1 h2; do $PY test229.py > runs/$h/test229.out 2> runs/$h/test229.err; echo "rc=$?" > runs/$h/rc.txt; done
for h in h1 h2; do (cd runs/$h && sha256sum test229.out rc.txt > SHA.txt && echo "TOTAL $(cat SHA.txt | sha256sum | cut -d' ' -f1)" >> SHA.txt); done
cp runs/h1/SHA.txt hash229_h1.txt; cp runs/h2/SHA.txt hash229_h2.txt
cmp -s hash229_h1.txt hash229_h2.txt && echo "h1=h2 $(tail -1 hash229_h1.txt)" || echo "h1!=h2"
