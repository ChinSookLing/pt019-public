#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${LEAN:-lean}" --version
"${LEAN:-lean}" Relay.lean > "$tmp/axioms"
cat "$tmp/axioms"
cmp axioms.txt "$tmp/axioms"
