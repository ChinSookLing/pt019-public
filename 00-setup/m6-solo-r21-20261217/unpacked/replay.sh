#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python3 -V
if test -f SHA256SUMS; then sha256sum -c SHA256SUMS; fi
tmp=$(mktemp -d)
echo "$tmp"
cp ./*.py "$tmp/"
for name in audit21 hard21 check21 layers21; do
  (cd "$tmp" && python3 -B "$name.py" >"$name.txt")
  cmp "$tmp/$name.txt" "$name.txt"
  echo "$name identical"
done
cmp "$tmp/hard21.json" hard21.json
echo 'hard21.json identical'

