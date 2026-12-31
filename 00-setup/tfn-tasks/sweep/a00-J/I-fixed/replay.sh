#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
  python3 -B -E -s verify.py > "$tmp/check.$n"
  cmp results.txt "$tmp/check.$n"
  python3 -B -E -s back.py > "$tmp/back.$n"
  cmp back.txt "$tmp/back.$n"
  echo "packet I exact replay $n OK"
done
if [ -n "${LEAN:-}" ]; then
  "$LEAN" --version
  "$LEAN" PacketI.lean > "$tmp/axioms"
  cmp axioms.txt "$tmp/axioms"
  echo "packet I Lean local 36 OK"
else
  echo "Lean omitted. For Lean use LEAN=/absolute/path/to/lean sh replay.sh (4.16.0)."
fi
sh H-fixed/replay.sh
sh SEP-fixed/replay.sh
