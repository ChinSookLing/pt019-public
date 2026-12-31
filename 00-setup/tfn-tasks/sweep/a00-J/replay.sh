#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
    python3 -B -E -s audit.py > "$tmp/audit.$n"
    cmp audit.txt "$tmp/audit.$n"
    echo "J exact $n OK"
done
if [ -n "${LEAN:-}" ]; then
    "$LEAN" --version
    "$LEAN" PacketJ.lean > "$tmp/axioms"
    cmp axioms.txt "$tmp/axioms"
    echo 'J Lean local 10 OK'
else
    echo 'No Lean run. Set LEAN to the absolute path of Lean 4.16.0 to include it.'
fi
sh TAIL-fixed/replay.sh
sh I-fixed/replay.sh
base=$(pwd)
(
  cd I-fixed
  for s in hv s51 b31; do
    if [ "$s" = b31 ]; then set -- 5 6; else set --; fi
    python3 -B -E -s "$base/hv-A03/$s.py" "$@" > "$tmp/$s.out"
    cmp "$base/hv-A03/$s.out" "$tmp/$s.out"
    echo "Hesper $s OK"
  done
)
echo 'J replay OK'
