#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
for row in Path("SHA256SUMS").read_text().splitlines():
    checksum, filename = row.split("  ",1)
    if sha256(Path(filename).read_bytes()).hexdigest()!=checksum:
        raise SystemExit('SHA mismatch: '+filename)
print("SHA256SUMS OK")
PY
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
{ python3 -I p1.py && python3 -I check.py; } > "$tmp"
cmp "$tmp" test.out
cat "$tmp"
