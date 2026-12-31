#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for x in bounds adjacent mother child; do
  if [ "$x" = child ] && [ "${1:-}" = quick ]; then
    echo 'quick mode: child.py skipped'
    continue
  fi
  python3 -B -E -s "$x.py" > "$tmp/$x"
  cmp "$tmp/$x" "$x.txt"
  echo "$x TEST"
done
if [ -n "${LEAN:-}" ]; then
  "$LEAN" --version
  "$LEAN" Five.lean > "$tmp/axioms"
  cmp "$tmp/axioms" axioms.txt
  echo 'Lean 4.16.0 local 14 TEST'
else
  echo 'Lean omitted. Set LEAN to the absolute Lean 4.16.0 executable for replay.'
fi
