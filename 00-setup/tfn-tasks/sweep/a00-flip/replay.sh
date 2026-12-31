#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B check.py > "$tmp/first"
python3 -B check.py > "$tmp/second"
cmp test.out "$tmp/first"
cmp "$tmp/first" "$tmp/second"
cat "$tmp/first"
echo 'REPLAY OK'
