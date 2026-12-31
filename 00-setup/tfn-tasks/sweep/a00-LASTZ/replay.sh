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
for pair in Chain:11 Z:16 Rank:4 Slot:4 Tick:1 Count:6 Capacity:6 Window:5 Ledger:5 Back:5 Owners:5 Pair:8 Origin:5 Residue:3 Sample:3 Cover:5 Steps:3 Cascade:1 Small:2 Main:3 Orbit:4 Triple:3 Wide:5 Lift:4 Middle:3 Limits:3 Meter:6 Forest:3 Readout:3 Band:6 Density:4 Margin:3 Attach:5 Credit:4 Combine:3 Dyad:2 Shift:2 Witness:3 Exit:5 Guard:5 Balance:4 Sectors:3 Quota:5 Cluster:4 Six:3 Backstop:2
do
  mod=${pair%:*}
  count=${pair#*:}
  (cd "$tmp" && LEAN_PATH=. "$lean_bin" -o "$mod.olean" "$mod.lean" > "$mod.log") || { cat "$tmp/$mod.log"; exit 1; }
  cmp "axioms-$mod.txt" "$tmp/$mod.log"
  if grep -E 'sorryAx|error:|warning:' "$tmp/$mod.log"; then exit 1; fi
  test "$(grep -c "^'" "$tmp/$mod.log")" -eq "$count"
  echo "TEST Lean $mod $count"
done
echo 'PASS. 167 inherited and 31 new public theorems. LASTZ (conditional D3) verified. The unrestricted statement remains open.'
