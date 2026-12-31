#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean --version
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp lean/*.lean "$tmp/"
(
 cd "$tmp"
 export LEAN_PATH="$tmp"
 lean -o TFN_Spec_v02.olean TFN_Spec_v02.lean
 lean -o Farey15.olean Farey15.lean
) > "$tmp/check.log" || { cat "$tmp/check.log"; exit 1; }
cat "$tmp/check.log"
cmp lean.expected "$tmp/check.log"
