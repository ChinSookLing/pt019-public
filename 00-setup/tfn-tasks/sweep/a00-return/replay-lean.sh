#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
sh compile.sh > "$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c "^'TurnBack\." "$tmp/actual")" -eq 14
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo 'RETURN TEST 14 local implications OK'
if [ "${1:-full}" != quick ]; then
    sh ledger/replay-lean.sh
    sh sift/replay-lean.sh
fi
