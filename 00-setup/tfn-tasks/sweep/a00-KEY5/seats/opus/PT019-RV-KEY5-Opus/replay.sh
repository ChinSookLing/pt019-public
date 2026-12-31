#!/bin/sh
# RV-KEY-5 复现（A02 Opus）。默认：t8、bench 与 A00 两份 C++ 的 N=5–9 行（约数分钟）；
# `sh replay.sh full`：另跑 (5.3) 小盒对照 N=5/6/7 与 C++ 全部十行（约 30 分钟）。
set -e
cd "$(dirname "$0")"
mkdir -p rerun
run(){ out=$1; shift; python3 -I "$@" > "rerun/$out"; cmp "rerun/$out" "out/$out" && echo "OK $out"; }
run t8.out t8.py
run bench.out bench.py
g++ -std=c++17 -O3 -o rerun/tails a00/tails.cpp; g++ -std=c++17 -O3 -o rerun/verify a00/verify.cpp
rows="5 6 7 8 9"; [ "$1" = full ] && rows="5 6 7 8 9 10 11 12 13 14"
for n in $rows; do L=$(awk -v n=$n '$1==n{print $2}' a00/tails.txt)
  for c in tails verify; do rerun/$c $n $L | tail -1 > rerun/${c}_$n.txt; grep "^$n " a00/tails.txt | cmp - rerun/${c}_$n.txt && echo "OK $c N=$n"; done; done
rerun/tails sol | cmp - a00/sol.txt && echo "OK sol"
if [ "$1" = full ]; then for a in "5 14" "6 12" "7 11"; do set -- $a; run t53_$1.out t53.py a00/pack.py $1 $2; done; fi
echo "全部逐字节一致"
