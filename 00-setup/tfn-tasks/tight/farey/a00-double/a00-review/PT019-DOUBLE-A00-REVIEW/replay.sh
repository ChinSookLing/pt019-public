#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-all}" in quick|lean|all) ;; *) echo 'usage: sh replay.sh [quick|lean|all]' >&2; exit 2 ;; esac
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python3 -I tests/verify.py > "$tmp/check.out"
cmp logs/check.out "$tmp/check.out"
cat "$tmp/check.out"
if [ "${1:-all}" != quick ]; then sh runlean.sh; fi
if [ "${1:-all}" = all ]; then
  python3 -I -m zipfile -e source/PT019-DOUBLE-A02.zip "$tmp/original"
  sh "$tmp/original/replay.sh" > "$tmp/opus.log"
  cmp logs/opus-python.log "$tmp/opus.log"
  cat "$tmp/opus.log"
  python3 -I tests/breakdown.py > "$tmp/breakdown.out"
  cmp logs/breakdown.out "$tmp/breakdown.out"
  cat "$tmp/breakdown.out"
fi
echo 'A00 DOUBLE CHECKS OK'
