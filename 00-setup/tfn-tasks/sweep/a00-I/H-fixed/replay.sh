#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I audit_h.py > "$tmp/result"
cmp results.txt "$tmp/result"
echo "Exact fractions OK"
if [ -n "${LEAN:-}" ]; then
    "$LEAN" --version
    "$LEAN" Switch.lean > "$tmp/sw"
    cmp switch.axioms "$tmp/sw"
    "$LEAN" ReviewH.lean > "$tmp/rv"
    cmp review.axioms "$tmp/rv"
    echo "Lean local checks 3 + 4 OK"
fi
