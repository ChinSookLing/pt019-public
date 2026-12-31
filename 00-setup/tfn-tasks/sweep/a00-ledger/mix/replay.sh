#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
sh base/replay.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in 1 2; do
  for f in large medium short witness cross; do
    python3 -B "$f.py" > "$tmp/$f.$i"
    cmp "$f.out" "$tmp/$f.$i"
  done
  echo "MIX TEST arithmetic and named inputs $i OK"
done
