#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2
do
  python3 -B -I audit61.py > "$tmp/audit.$n"
  cmp "$tmp/audit.$n" audit61.out
done
cmp "$tmp/audit.1" "$tmp/audit.2"
cat audit61.out
echo 'PASS: two runs match frozen output, zero new velocity instances'
