#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
LEAN=${LEAN:-lean}
"$LEAN" --version
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"$LEAN" lean/Flip.lean > "$tmp/axioms"
cmp lean/axioms.txt "$tmp/axioms"
cat "$tmp/axioms"
echo 'LEAN TEST OK'
