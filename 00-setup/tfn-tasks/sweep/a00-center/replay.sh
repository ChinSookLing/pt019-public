#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
    python3 -B verify.py > "$tmp/verify.$n"
    cmp verify.out "$tmp/verify.$n"
    echo "CENTER exact replay $n OK"
done
