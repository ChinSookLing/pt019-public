#!/bin/sh
# RV-KEY-6 复现（A02 Opus）。默认（约 3 分钟）：sanity、§4.3/§4.4、Probe 与 (6.3)；需 A00 原包路径作参数以重跑 rd.py。
# 用法：sh replay.sh [/path/to/PT019-KEY-6-A00]；`FULL=1` 另跑 fam 与定向 A（约 1 小时）。
set -e
cd "$(dirname "$0")"; mkdir -p rerun
for c in fam sanity adv advb; do gcc -O2 -o rerun/$c $c.c; done
chk(){ cmp "rerun/$1" "out/$1" && echo "OK $1"; }
rerun/sanity > rerun/sanity.out; chk sanity.out
rerun/adv 1 5 9 > rerun/adv_B.out; chk adv_B.out
rerun/advb 1 5 9 > rerun/adv_Bb.out; chk adv_Bb.out
rerun/adv 2 8 12 > rerun/adv_C.out; chk adv_C.out
python3 -I eq.py > rerun/eq.out; chk eq.out
[ -n "$1" ] && { python3 -I rd.py "$1" > rerun/rd.out; chk rd.out; }
if [ -n "$FULL" ]; then
  for a in "5 60 3000" "6 30 800" "7 16 600" "8 12 300" "9 12 200"; do rerun/fam $a; done > rerun/fam.out; chk fam.out
  rerun/adv 0 5 9 > rerun/adv_A.out; chk adv_A.out
fi
echo "全部逐字节一致"
