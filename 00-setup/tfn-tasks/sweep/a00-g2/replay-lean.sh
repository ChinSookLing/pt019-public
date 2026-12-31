#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" TwoDirections.lean > "$tmp/check"
cmp axioms.txt "$tmp/check"
test "$(grep -c "^'TwoDirections\." "$tmp/check")" -eq 28
if grep -E 'sorryAx|error:|warning:' "$tmp/check"; then exit 1; fi
echo 'G2 Lean 28 local declarations OK'
