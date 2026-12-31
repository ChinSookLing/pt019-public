#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp sift/Sift.lean Return.lean "$tmp/"
bin=${LEAN:-lean}
cd "$tmp"
"$bin" -o Sift.olean Sift.lean > parents.txt
LEAN_PATH="$tmp" "$bin" Return.lean
