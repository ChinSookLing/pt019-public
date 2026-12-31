#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python3 -V
if test -f SHA256SUMS; then sha256sum -c SHA256SUMS; fi
tmp=$(mktemp -d)
echo "$tmp"
cp ./*.py "$tmp/"
cp -R ./r19base "$tmp/"
for name in run20 check20 audit20 family20 spectrum20; do
  (cd "$tmp" && python3 -B "$name.py" >"$name.txt")
  cmp "$tmp/$name.txt" "$name.txt"
  echo "$name identical"
done
cmp "$tmp/records20.json" records20.json
echo 'records20.json identical'
