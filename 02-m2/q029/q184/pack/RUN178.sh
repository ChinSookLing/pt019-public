#!/bin/bash
# PT019-Q178 v10 rerun (Hesper): Q109 RUN109.sh seven commands, same argv/env, with chain6_v10.py (R12 fixed single deletion); + Q161_R12TSV
cd "$(dirname "$0")"; mkdir -p out; : > out/rc.txt
run() { name=$1; shift
  ( s=$(date +%s); Q089_TSV=out/$name.a49.tsv Q092_F5TSV=out/$name.f5.tsv Q095_FTSV=out/$name.fchk.tsv Q101_CHAIN=out/$name.chain.tsv Q137_R12TSV=out/$name.r12.tsv \
      timeout 2400 python3 -I chain6_v10.py "$@" > out/$name.out 2> out/$name.err
    echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> out/rc.txt ) & }
run chain6  sample 49 12; run chain6b sample 50 12; run chain6s sample-signed 49 12
run edge edge 2 20; run e0 e0 1 300; run zr7 zr 7 400; run zr8 zr 8 3000
wait
python3 -V > out/python.txt 2>&1
(cd out && sha256sum $(ls | grep -v -e '^rc.txt$' -e '^python.txt$' -e '\.err$' -e '^OUT.sha256$' | sort) > OUT.sha256)
echo DONE >> out/rc.txt
