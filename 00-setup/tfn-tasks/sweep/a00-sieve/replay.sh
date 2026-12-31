#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
for i in 1 2
do
    python3 -IB check.py > "$tmpdir/$i.out"
    cmp test.out "$tmpdir/$i.out"
done
cmp "$tmpdir/1.out" "$tmpdir/2.out"
printf '%s\n' 'SWEEP-SIEVE TEST OK x2'
