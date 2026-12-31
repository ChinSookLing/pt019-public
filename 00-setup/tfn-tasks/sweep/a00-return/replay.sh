#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
    for f in constants examples; do
        python3 -B "$f.py" > "$tmp/$f.$n"
        cmp "$tmp/$f.$n" "$f.out"
    done
    echo "RETURN TEST $n OK"
done
if [ "${1:-full}" != quick ]; then
    sh ledger/replay.sh
    sh sift/replay.sh
fi
