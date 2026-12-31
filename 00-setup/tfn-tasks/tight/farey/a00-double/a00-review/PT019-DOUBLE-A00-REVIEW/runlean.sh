#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
root=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp lean/*.lean "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
lean --version | grep 'version 4\.16\.0,'
for m in Double D1 Odd TestOdd Arithmetic Labels Count LayerLift Smaller; do
  lean -o "$m.olean" "$m.lean" > "$m.log" 2>&1 || { cat "$m.log"; exit 1; }
  if grep -E 'warning:|error:|sorryAx|ofReduceBool|trustCompiler' "$m.log"; then exit 1; fi
  cat "$m.log" >> all.log
done
cat all.log
cmp "$root/logs/axioms.actual.txt" all.log
echo 'Lean 4.16.0 offline checks OK'
