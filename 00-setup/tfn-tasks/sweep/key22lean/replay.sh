#!/bin/sh
# KEY-22 Lean replay (A03 Hesper). Lean 4.16.0, core only (no Mathlib).
set -eu
cd "$(dirname "$0")/lean"
lb=${LEAN:-lean}
"$lb" --version | grep -q 'version 4\.16\.0,' || { echo 'Need Lean 4.16.0'; exit 1; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp *.lean axioms-*.txt modules.txt "$tmp/"; cd "$tmp"
if grep -nE '(^|[[:space:]])(sorry|axiom|admit|native_decide|unsafe)([[:space:]]|$)' *.lean; then exit 1; fi
for m in $(cat modules.txt); do
  LEAN_PATH=. "$lb" -o "$m.olean" "$m.lean" > "$m.log" 2>&1 || { cat "$m.log"; exit 1; }
  cmp "$m.log" "axioms-$m.txt"; echo "PASS Lean $m"
done
if cat *.log | grep 'depends on axioms' | grep -vE "\[(propext|Classical\.choice|Quot\.sound)(, (propext|Classical\.choice|Quot\.sound))*\]$"; then echo BAD AXIOMS; exit 1; fi
grep -h "GateB.descend_sum\|GateB.minimal_sum\|GateB.all_iff_sum\|GateB.extend_sum" Key22.log
echo 'PASS KEY-22 sum-bound descent (Lean). General existence OPEN.'
