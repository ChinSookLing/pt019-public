#!/bin/sh
# RV-KEY-8 第一节复现（A02 Opus）。用法：sh replay.sh /path/to/PT019-KEY-8-A00
# 默认：named、o4（约 1 分钟）；FULL=1 另跑 o23、o3b、o5（约 30–60 分钟）。
set -e
A=${1:?需要 A00 原包目录}
cd "$(dirname "$0")"; mkdir -p rerun
chk(){ cmp "rerun/$1" "out/$1" && echo "OK $1"; }
python3 -I named.py > rerun/named.out; chk named.out
python3 -I o4.py > rerun/o4.out; chk o4.out
if [ -n "$FULL" ]; then
  python3 -I o23.py "$A" > rerun/o23.out; chk o23.out
  python3 -I o3b.py "$A" > rerun/o3b.out; chk o3b.out
  python3 -I o5.py "$A" > rerun/o5.out; chk o5.out
fi
echo "全部逐字节一致"
