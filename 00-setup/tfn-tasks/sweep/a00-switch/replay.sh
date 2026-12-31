#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B check.py > "$tmp/one"
cmp result.txt "$tmp/one"
echo "Single row OK"
if [ "${1:-full}" = full ]; then
  python3 -B link.py > "$tmp/multi"
  cmp link.out "$tmp/multi"
  echo "Multiple rows OK"
fi
if [ -n "${LEAN:-}" ]; then
  "$LEAN" --version
  "$LEAN" Switch.lean > "$tmp/lean"
  cmp axioms.txt "$tmp/lean"
  test "$(grep -c "^'Switch\." "$tmp/lean")" -eq 3
  echo "Lean 3 local declarations OK"
fi
