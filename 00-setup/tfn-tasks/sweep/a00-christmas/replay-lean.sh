#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
leanbin=${LEAN:-lean}
"$leanbin" --version
"$leanbin" Christmas.lean >"$tmp/c"
"$leanbin" Batch.lean >"$tmp/b"
cmp axioms.txt "$tmp/c"
cmp batch-axioms.txt "$tmp/b"
test "$(grep -c 'depends on axioms' "$tmp/c")" -eq 10
test "$(grep -c 'depends on axioms' "$tmp/b")" -eq 8
if grep -E 'sorryAx|error:|warning:' "$tmp/c" "$tmp/b"; then exit 1; fi
echo 'TEST 18 local Lean statements OK'
