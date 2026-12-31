#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
t=$(mktemp)
trap 'rm -f "$t"' EXIT
python3 -B verify29e.py > "$t"
diff -u expected.txt "$t"
echo PASS
