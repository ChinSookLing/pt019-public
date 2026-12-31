#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
d=$(mktemp -d)
trap 'rm -f "$d/a" "$d/b"; rmdir "$d"' EXIT
python3 -B audit24.py > "$d/a"
python3 -B check24.py > "$d/b"
cmp "$d/a" audit24.txt
cmp "$d/b" check24.txt
echo PASS
