#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B check.py > "$tmp/test1"
python3 -B check.py > "$tmp/test2"
cmp test.out "$tmp/test1"
cmp test.out "$tmp/test2"
echo "Two exact replays matched."
