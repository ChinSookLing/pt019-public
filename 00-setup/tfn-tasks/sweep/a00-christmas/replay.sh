#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  python3 -B check.py >"$tmp/check$n"
  python3 -B batch.py >"$tmp/batch$n"
  python3 -B top.py >"$tmp/top$n"
  cmp test.out "$tmp/check$n"
  cmp batch.out "$tmp/batch$n"
  cmp top.out "$tmp/top$n"
  echo "TEST replay $n OK"
done
