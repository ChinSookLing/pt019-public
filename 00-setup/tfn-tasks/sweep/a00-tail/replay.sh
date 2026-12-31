#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  python3 -B -E -s replay.py > "$tmp/replay$n"
  cmp results.txt "$tmp/replay$n"
  echo "TAIL exact replay $n OK"
done
if [ -n "${LEAN:-}" ]; then
  "$LEAN" --version
  "$LEAN" Tail.lean > "$tmp/lean"
  cmp axioms.txt "$tmp/lean"
  echo "TAIL Lean 16 local declarations OK"
else
  echo "Lean omitted. Set LEAN to the absolute path of Lean 4.16.0 to include it."
fi
