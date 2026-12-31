#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
d=$(mktemp -d)
trap 'rm -f "$d/out"; rmdir "$d"' EXIT
for task in check26 audit26 families26; do
 python3 -B "$task.py" > "$d/out"
 cmp "$task.txt" "$d/out"
 echo "$task PASS"
done
