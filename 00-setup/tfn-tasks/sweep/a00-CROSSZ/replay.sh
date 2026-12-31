#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in 1 2
do
    python3 -B -E -s audit.py > "$tmp/trace.$i"
    cmp trace.txt "$tmp/trace.$i"
    echo "TEST $i PASS"
done
lean_bin=$(command -v "${LEAN:-lean}") || { echo "Lean 4.16.0 required" >&2; exit 1; }
case "$lean_bin" in
  /*) ;;
  *) lean_bin="$(pwd)/$lean_bin" ;;
esac
"$lean_bin" --version
"$lean_bin" --version | grep -q 'version 4\.16\.0'
cp ./*.lean "$tmp/"
for pair in Chain:11 Z:16 Rank:4 Slot:4 Tick:1 Count:6 Capacity:6 Window:5 Ledger:5 Back:5 Owners:5 Pair:8 Origin:5
do
  mod=${pair%:*}
  count=${pair#*:}
  (cd "$tmp" && LEAN_PATH=. "$lean_bin" -o "$mod.olean" "$mod.lean" > "$mod.log") || { cat "$tmp/$mod.log"; exit 1; }
  cmp "axioms-$mod.txt" "$tmp/$mod.log"
  if grep -E 'sorryAx|error:|warning:' "$tmp/$mod.log"; then exit 1; fi
  test "$(grep -c "^'" "$tmp/$mod.log")" -eq "$count"
  echo "TEST Lean $mod $count"
done
echo 'PASS. 42 inherited and 39 new public theorems. The density estimates are on paper. The full Z statement remains open.'
