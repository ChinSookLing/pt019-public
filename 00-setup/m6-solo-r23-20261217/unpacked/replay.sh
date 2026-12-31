#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
python3 test23.py > run1
python3 more23.py > run2
python3 check23.py > run3
cmp results.txt run1
cmp more.txt run2
cmp check.txt run3
sha256sum -c SHA256SUMS
echo PASS
