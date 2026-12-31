#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in 1 2; do
  python3 -B sift_check.py >"$tmp/test$i"
  cmp sift.out "$tmp/test$i"
  echo "SIFT TEST replay $i OK"
done
echo 'CROSSINGS replay follows'
sh base/replay.sh
