#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
leanbin=${LEAN:-lean}
"$leanbin" --version
"$leanbin" Crossings.lean >"$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c 'depends on axioms' "$tmp/actual")" -eq 16
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo 'TEST 16 local Lean statements OK'
