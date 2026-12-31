#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  python3 -B verify.py > "$tmp/verify.$n"
  cmp "$tmp/verify.$n" verify.out
  echo "HALF TEST $n OK"
done
(cd ledger && python3 -B tail.py) > "$tmp/tail"
cmp "$tmp/tail" ledger/tail.out
echo "LEDGER moment constants TEST OK"
