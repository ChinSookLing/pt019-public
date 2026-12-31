#!/bin/sh
# KEY-17: wait until key14/15/16 replays finished and no Lean/replay running (2 checks 30 s apart), then replay x2 sequentially, then masks17 (C++, zig).
cd /workspace/work/sweep/key17
busy() { pgrep -x lean >/dev/null || pgrep -f 'replay-a03.sh' >/dev/null || pgrep -fx 'sh replay.sh' >/dev/null || pgrep -x masks17 >/dev/null; }
pending() { for k in key14 key15 key16; do f=../$k/logs/run-status.txt; [ -f $f ] && grep -q "^start run" $f && ! grep -q "exit run2" $f && return 0; done; return 1; }
for run in 1 2; do
  while true; do
    pending && { sleep 20; continue; }
    busy && { sleep 20; continue; }
    sleep 30; busy && continue
    break
  done
  echo "start run$run $(date +%s)" >> logs/run-status.txt
  sh hesper/memwatch.sh logs/mem-run$run.txt & W=$!
  sh hesper/replay-a03.sh > logs/replay-run$run.log 2>&1; echo "exit run$run $? $(date +%s)" >> logs/run-status.txt
  kill $W
done
while busy; do sleep 20; done
echo "start masks $(date +%s)" >> logs/run-status.txt
( time ./cpp/masks17 > hv/masks17.actual ) 2> logs/masks17.time; echo "exit masks $? $(date +%s)" >> logs/run-status.txt
cmp hv/masks17.actual a00/PT019-KEY-17-A00/masks17.txt && echo "cmp masks OK" >> logs/run-status.txt || echo "cmp masks DIFF" >> logs/run-status.txt
