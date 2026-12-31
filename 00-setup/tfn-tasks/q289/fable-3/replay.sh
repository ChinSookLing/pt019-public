#!/bin/sh
# PT019-Q289-FABLE-3 replay (own program, no network): reruns the checks and compares the output byte by byte (about 10 seconds).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE"
sha256sum -c SHA256SUMS > /dev/null || { echo "SHA256SUMS MISMATCH"; exit 1; }
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
python3 -I gridcompare.py > "$W/a" 2>&1 || true
if cmp -s "$W/a" out/gridcompare.out; then echo "OK    gridcompare.out"; echo "ALL OK"; else echo "DIFF  gridcompare.out"; echo "MISMATCH"; exit 1; fi
