#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python3 audit.py >"$tmp/check"
diff -u trace.txt "$tmp/check"
cat "$tmp/check"
leanbin="${LEAN:-lean}"
"$leanbin" --version
"$leanbin" Window.lean >"$tmp/log" 2>&1 || { cat "$tmp/log"; exit 1; }
diff -u lean.txt "$tmp/log"
cat "$tmp/log"
echo PASS
