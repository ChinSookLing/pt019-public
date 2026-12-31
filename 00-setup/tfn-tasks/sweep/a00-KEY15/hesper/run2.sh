#!/bin/sh
# wait for other Lean replays to finish, then replay x2 sequentially with memory watch
cd /workspace/work/sweep/key15
for run in 1 2; do
  while pgrep -x lean >/dev/null || pgrep -fx 'sh replay.sh' >/dev/null; do sleep 20; done
  echo "start run$run $(date +%s)" >> logs/run-status.txt
  sh hesper/memwatch.sh logs/mem-run$run.txt & W=$!
  sh hesper/replay-a03.sh > logs/replay-run$run.log 2>&1; echo "exit run$run $? $(date +%s)" >> logs/run-status.txt
  kill $W
done
