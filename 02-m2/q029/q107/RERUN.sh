#!/bin/sh
# PT019-Q107-A03 (Hesper): rerun.  Layout: ./q093 = unzipped PT019-Q093-A02.zip (sha256 adecff10...e5f2), ./q107.py, ./logs.
# CPython >= 3.9.  Each command below stays under ~110 s on a 2-core sandbox; CH cells can run in parallel.
set -e; cd "$(dirname "$0")"
echo "a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e  q093/a49v2/poly45.py" | sha256sum -c
(cd q093/w && python3 -I q093.py degen 3 30000 > ../../logs/opus-degen.rerun.out && cmp degen.out ../../logs/opus-degen.rerun.out)
(cd q093/w && python3 -I q093.py chord 4 300 > ../../logs/opus-chord.rerun.out && cmp chord.out ../../logs/opus-chord.rerun.out)
python3 -I q107.py dc 1071 30000 > logs/dc.out
python3 -I q107.py cells | grep -v '^#' > logs/cells.txt
while read s b p; do python3 -I q107.py ch 107 $s $b $p logs/ch/${s}_${b}_${p}.tsv > /dev/null; done < logs/cells.txt
python3 -I q107.py chsum $(while read s b p; do echo logs/ch/${s}_${b}_${p}.tsv; done < logs/cells.txt) > logs/ch.out
tail -n 3 logs/dc.out logs/ch.out
