#!/bin/sh
set -eu
unset PYTHONOPTIMIZE
cd "$(dirname "$0")"
python3 -V
if test -f SHA256SUMS; then sha256sum -c SHA256SUMS; fi
tmp=$(mktemp -d)
echo "$tmp"
cp ./*.py "$tmp/"
for name in audit22 cases22 auditlift22 check22; do
  (cd "$tmp" && python3 -B "$name.py" >"$name.txt")
  cmp "$tmp/$name.txt" "$name.txt"
  echo "$name identical"
done
for name in cases22.json family22.json; do
  cmp "$tmp/$name" "$name"
  echo "$name identical"
done
