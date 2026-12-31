#!/bin/sh
# 重放 REFUTE-MID。默认（约 4 分钟）：编译 mid.c；重跑四段小范围并逐字比对；重算 detail/nextpos/tight。
# FULL=1：再重跑其余各段（单核约 1.5 小时；N=12 一段约 25 分钟）。
set -e; cd "$(dirname "$0")"; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
gcc -O3 -o mid mid.c
run(){ ./mid $1 $2 $3 $tmp/o_$1_$2_$3.txt 2>>$tmp/log; cmp $tmp/o_$1_$2_$3.txt out/o_$1_$2_$3.txt && echo "N=$1 R=$2 B=$3 OK"; }
run 5 5 40; run 6 6 40; run 7 6 60; run 8 8 30
if [ "${FULL:-0}" = 1 ]; then for a in "5 4 80" "6 5 60" "7 7 40" "8 7 56" "9 8 40" "10 9 40" "11 10 36" "12 11 36"; do run $a; done; fi
python3 -I detail.py 5,2,3,4,7,10 5,1,3,4,9,10 6,1,4,6,7,10,11 7,1,3,4,5,6,11,14 | cmp - out/detail.out && echo "detail OK"
python3 -I nextpos.py out/o_5_5_40.txt out/o_6_6_40.txt out/o_7_7_40.txt out/o_8_8_30.txt | cmp - out/nextpos.out && echo "nextpos OK"
python3 -I tight.py out/o_7_6_60.txt out/o_8_7_56.txt | cmp - out/tight.out && echo "tight OK"
