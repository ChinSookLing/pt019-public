#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  python3 -B verify.py >"$tmp/test$n"
  python3 -B case.py >"$tmp/case$n"
  cmp test.out "$tmp/test$n"
  cmp case.out "$tmp/case$n"
  echo "TEST replay $n OK"
done
