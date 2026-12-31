#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Mix.lean > "$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c 'depends on axioms' "$tmp/actual")" -eq 16
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo 'MIX TEST 16 local statements OK'
sh base/replay-lean.sh
