#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for step in 1 2
do
    for name in audit common grid cells span pair
    do
        python3 -B "$name.py" > "$tmp/$name.$step"
        cmp "$name.out" "$tmp/$name.$step"
    done
    echo "THIRD exact replay $step OK"
done
