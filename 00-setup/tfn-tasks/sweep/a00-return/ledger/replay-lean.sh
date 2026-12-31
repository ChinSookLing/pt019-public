#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bin=${LEAN:-lean}
"$bin" --version
"$bin" Ledger.lean > "$tmp/actual"
cmp axioms.txt "$tmp/actual"
test "$(grep -c "^'Ledger\." "$tmp/actual")" -eq 18
if grep -E 'sorryAx|error:|warning:' "$tmp/actual"; then exit 1; fi
echo "LEDGER TEST 18 local statements OK"
if [ "${1:-full}" != quick ]; then sh mix/replay-lean.sh; fi
