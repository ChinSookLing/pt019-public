#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Center.lean > "$tmp/output"
cmp axioms.txt "$tmp/output"
test "$(grep -c "^'Center\." "$tmp/output")" -eq 12
if grep -E 'sorryAx|error:|warning:' "$tmp/output"; then exit 1; fi
echo 'CENTER Lean 12 local declarations OK'
