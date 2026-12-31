#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
    for s in star scale peaks; do
        python3 -B "$s.py" > "$tmp/$s.$n"
        cmp "$s.out" "$tmp/$s.$n"
    done
    echo "STAR exact replay $n OK"
done
