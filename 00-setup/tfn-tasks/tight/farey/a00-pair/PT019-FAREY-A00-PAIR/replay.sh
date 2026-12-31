#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$*" in ""|quick|lean) ;; *) echo 'usage: sh replay.sh [quick|lean]' >&2; exit 2;; esac
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I check.py > "$tmp/out"
cmp test.out "$tmp/out"
cat "$tmp/out"
if [ "$*" = lean ]; then
  lean --version
  for file in Double Pair; do
    lean "lean/$file.lean" > "$tmp/$file"
    lower=$(printf '%s' "$file" | tr '[:upper:]' '[:lower:]')
    cmp "lean/$lower-axioms.txt" "$tmp/$file"
    cat "$tmp/$file"
  done
fi
echo 'PAIR REPLAY OK'
