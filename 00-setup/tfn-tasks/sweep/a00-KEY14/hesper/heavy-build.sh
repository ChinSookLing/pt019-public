#!/bin/sh
# A03: compile the A37E import closure, then heavy modules ONE AT A TIME, logging peak RSS via /proc
set -eu
cd /workspace/work/sweep/key14/heavy
L=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
for m in $(cat deps.txt); do [ -f $m.olean ] || LEAN_PATH=. $L -o $m.olean $m.lean > $m.log 2>&1; echo "built $m"; done
for m in $HEAVY; do
  s=$(date +%s)
  LEAN_PATH=. $L -o $m.olean $m.lean > $m.log 2>&1 &
  p=$!; peak=0
  while kill -0 $p 2>/dev/null; do v=$(awk '/VmHWM/{print $2}' /proc/$p/status 2>/dev/null || echo 0); [ -n "$v" ] && [ "$v" -gt "$peak" ] && peak=$v; sleep 1; done
  wait $p && rc=0 || rc=$?
  cmp $m.log ../a00/PT019-KEY-14-A00/lean/axioms-$m.txt && same=SAME || same=DIFF
  echo "HEAVY $m rc=$rc $(( $(date +%s) - s ))s peakVmHWM=${peak}kB log-vs-axioms=$same"
done
