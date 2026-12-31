#!/bin/sh
# 用法: sh pilot2.sh /dev/shm/xj   同时跑 p=173 的 K=16 第0块 与 K=256 第0块（2 核），每 30 秒取 RSS 峰值
W=${1:-/dev/shm/xj}; export PATH=$W/lean-4.16.0-linux/bin:$PATH
cd $W/proj; L=.lake/build/lib; mkdir -p $L/TF8G/N9
D="--load-dynlib=$L/libTF8G-Grid-1.so --load-dynlib=$L/libTF8G-GridN-1.so --load-dynlib=$L/libTF8G-Grid9-1.so --load-dynlib=$L/libTF8G-Grid9S-1.so --load-dynlib=$L/libTF8G-Grid9A-1.so"
run() { K=$1; m=Z173K${K}_0; f=TF8G/N9/$m.lean
  printf 'import TF8G.Grid9A\ntheorem TF8.z_%s : TF8.grid9ChunkA 173 %s 0 = true := by native_decide\n' $K $K > $f
  s=$(date +%s); lake env lean $D -o $L/TF8G/N9/$m.olean $f & pid=$!; pk=0
  while kill -0 $pid 2>/dev/null; do r=$(ps -o rss= --ppid $pid --pid $pid 2>/dev/null | awk '{t+=$1} END{print t+0}'); [ "$r" -gt "$pk" ] && pk=$r; sleep 30; done
  wait $pid; e=$?; echo "$m exit=$e $(( $(date +%s)-s ))s peak_rss_kb=$pk" | tee -a pilot2.log; }
run 16 & run 256 & wait; date -Iseconds | tee -a pilot2.log
