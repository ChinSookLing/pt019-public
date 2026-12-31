#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -IB check.py > "$tmp"
cmp expected.txt "$tmp"
cat "$tmp"
