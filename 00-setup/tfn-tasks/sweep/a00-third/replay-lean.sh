#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Third.lean > "$tmp/check"
cmp axioms.txt "$tmp/check"
test "$(grep -c "^'Third\." "$tmp/check")" -eq 23
if grep -E 'sorryAx|error:|warning:' "$tmp/check"; then exit 1; fi
echo 'THIRD Lean 23 local declarations OK'
