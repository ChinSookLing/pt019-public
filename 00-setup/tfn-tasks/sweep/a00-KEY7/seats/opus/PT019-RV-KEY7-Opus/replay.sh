#!/bin/sh
# RV-KEY-7 复现（A02 Opus）。用法：sh replay.sh /path/to/PT019-KEY-7-A00
# 默认：定理 C、§4 spread、§6.1 数值与 big13、假初始段穷举（约 20 分钟）；FULL=1 另跑 reader near/far 对抗（约 40 分钟）。
set -e
A=${1:?需要 A00 原包目录}
cd "$(dirname "$0")"; mkdir -p rerun
chk(){ cmp "rerun/$1" "out/$1" && echo "OK $1"; }
python3 -I c4.py > rerun/c4.out; chk c4.out
python3 -I b13.py "$A" > rerun/b13.out; chk b13.out
gcc -O2 -o rerun/solve solve.c 2>/dev/null
python3 -I fake.py 1 20000 | rerun/solve | tail -1 > rerun/fake.out; chk fake.out
if [ -n "$FULL" ]; then
  python3 -I rattack.py "$A" > rerun/rattack.out; chk rattack.out
  python3 -I rfar.py "$A" > rerun/rfar.out; chk rfar.out
  python3 -I rnear.py "$A" > rerun/rnear.out; chk rnear.out
fi
echo "全部逐字节一致"
