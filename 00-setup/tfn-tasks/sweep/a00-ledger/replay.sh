#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  for f in tail rates check; do
    python3 -B "$f.py" > "$tmp/$f.$n"
    cmp "$tmp/$f.$n" "$f.out"
  done
  echo "LEDGER TEST $n OK"
done
if [ "${1:-full}" != quick ]; then sh mix/replay.sh; fi
