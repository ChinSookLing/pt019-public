#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in 1 2; do
  python3 -B -E -s audit.py > "$tmp/result.$i"
  cmp trace.txt "$tmp/result.$i"
  echo "TEST rational $i"
done
if [ -n "${LEAN:-}" ]; then
  "$LEAN" --version
  "$LEAN" Chain.lean > "$tmp/lean"
  cmp axioms.txt "$tmp/lean"
  if grep -q sorryAx "$tmp/lean"; then exit 1; fi
  test "$(grep -c "^'Chain\." "$tmp/lean")" -eq 11
  echo 'TEST Lean core 11'
else
  echo 'Lean not run. Supply LEAN as the path to Lean 4.16.0.'
fi
