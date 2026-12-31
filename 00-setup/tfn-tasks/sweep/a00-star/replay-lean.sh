#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Star.lean > "$tmp/check"
cmp axioms.txt "$tmp/check"
test "$(grep -c "^'Star\." "$tmp/check")" -eq 27
if grep -E 'sorryAx|error:|warning:' "$tmp/check"; then exit 1; fi
echo 'STAR Lean 27 local declarations OK'
