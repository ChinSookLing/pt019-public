set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
python3 audit28.py | diff -u expected.txt -
echo PASS
