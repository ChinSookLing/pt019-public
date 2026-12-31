#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Scale.lean > "$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c "^'Scale\." "$tmp/actual")" -eq 17
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo 'SCALE TEST 17 local statements OK'
