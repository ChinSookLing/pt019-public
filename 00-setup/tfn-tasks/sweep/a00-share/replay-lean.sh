#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
L=${LEAN:-lean}
"$L" --version | grep 'version 4.16.0,'
"$L" lean/Share.lean > "$tmp/first" 2>&1 || { cat "$tmp/first"; exit 1; }
"$L" lean/Share.lean > "$tmp/second" 2>&1 || { cat "$tmp/second"; exit 1; }
cmp "$tmp/first" "$tmp/second"
cmp "$tmp/first" lean/axioms.txt
cat "$tmp/first"
if grep -E 'sorryAx|warning:|error:' "$tmp/first"; then exit 1; fi
test "$(grep -c 'depends on axioms' "$tmp/first")" = 18
echo "Lean local TEST OK x2"
