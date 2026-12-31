#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B audit.py > "$tmp/trace.txt"
cmp trace.txt "$tmp/trace.txt"
echo "PASS exact integer and rational checks"
lb=$(command -v "${LEAN:-lean}")
case "$lb" in /*) ;; *) lb="$PWD/$lb";; esac
"$lb" --version | grep 'version 4\.16\.0'
cp ./*.lean "$tmp/"
for s in Chain Z GridBridge; do
 (cd "$tmp" && LEAN_PATH=. "$lb" -o "$s.olean" "$s.lean" > "$s.log") || { cat "$tmp/$s.log"; exit 1; }
 cmp "$tmp/$s.log" "axioms-$s.txt"
 if grep -E 'sorryAx|warning:|error:' "$tmp/$s.log"; then exit 1; fi
 echo "PASS $s"
done
