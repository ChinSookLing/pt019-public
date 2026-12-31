#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
d=$(mktemp -d)
trap 'rm -f "$d/a" "$d/b"; rmdir "$d"' EXIT
python3 -B audit25.py > "$d/a"
python3 -B check25.py > "$d/b"
cmp "$d/a" audit25.txt
cmp "$d/b" check25.txt
echo PASS
