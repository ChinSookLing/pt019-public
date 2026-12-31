#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
for i in 1 2; do
  for f in count read; do
    python3 -B "$f.py" > "$tmp/$f.$i"
    cmp "$f.out" "$tmp/$f.$i"
  done
  echo "BREAK TEST arithmetic and examples $i OK"
done
