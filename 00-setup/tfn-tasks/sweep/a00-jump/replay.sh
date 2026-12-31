#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
python3 -I check.py > "$tmp/first"
python3 -I check.py > "$tmp/second"
cmp "$tmp/first" "$tmp/second"
cmp "$tmp/first" test.out
cat test.out
echo "Python TEST OK x2"
