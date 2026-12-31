#!/bin/sh
# KEY-16: wait until key15 replays finished and no Lean/replay running (2 checks 30 s apart), then replay x2 sequentially.
cd /workspace/work/sweep/key16
busy() { pgrep -x lean >/dev/null || pgrep -f 'replay-a03.sh' >/dev/null || pgrep -fx 'sh replay.sh' >/dev/null; }
for run in 1 2; do
  while true; do
    grep -q "exit run2" ../key15/logs/run-status.txt 2>/dev/null || [ ! -f ../key15/logs/run-status.txt ] || { sleep 20; continue; }
    busy && { sleep 20; continue; }
    sleep 30; busy && continue
    break
  done
  echo "start run$run $(date +%s)" >> logs/run-status.txt
  sh hesper/memwatch.sh logs/mem-run$run.txt & W=$!
  sh hesper/replay-a03.sh > logs/replay-run$run.log 2>&1; echo "exit run$run $? $(date +%s)" >> logs/run-status.txt
  kill $W
done
