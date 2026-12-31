#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-quick}" in quick|lean) ;; *) echo 'usage: sh replay.sh [quick|lean]' >&2; exit 2 ;; esac
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I check.py > "$tmp/out"
cmp test.out "$tmp/out"
cat "$tmp/out"
if [ "${1:-quick}" = lean ]; then
  lean --version > "$tmp/lean"
  lean lean/Scale.lean >> "$tmp/lean"
  cmp lean/axioms.txt "$tmp/lean"
  cat "$tmp/lean"
fi
echo "REPLAY ${1:-quick} OK"
