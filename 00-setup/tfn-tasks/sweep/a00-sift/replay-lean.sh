#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
leanbin=${LEAN:-lean}
"$leanbin" --version
"$leanbin" Sift.lean >"$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c 'depends on axioms' "$tmp/actual")" -eq 9
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo 'SIFT TEST 9 local statements OK'
echo 'CROSSINGS replay follows'
sh base/replay-lean.sh
