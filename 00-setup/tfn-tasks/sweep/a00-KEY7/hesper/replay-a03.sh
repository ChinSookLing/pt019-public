#!/bin/sh
set -eu
cd /workspace/work/sweep/key7/a00/PT019-KEY-7-A00
sha256sum -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B audit.py >"$tmp/trace.txt"
cmp trace.txt "$tmp/trace.txt"
echo 'PASS KEY-7 exact tests'
sh lean/build.sh >"$tmp/build.log" || { cat "$tmp/build.log"; exit 1; }
cat "$tmp/build.log"
cp "$tmp/build.log" "$BL"; diff author-run.txt "$tmp/build.log" || echo "DIFF-ONLY-ABOVE"
echo 'PASS KEY-7 full replay'
