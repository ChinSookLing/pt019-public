#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
sh sol/replay.sh
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -IB audit.py > "$tmp"
cmp test.out "$tmp"
cat "$tmp"
