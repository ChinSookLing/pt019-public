#!/bin/sh
# PT019-Q210 test driver: sh run210.sh OUTDIR FIRST LAST  -> runs lines FIRST..LAST of jobs210.txt, one python3 -I process each,
# stdout to OUTDIR/NN.txt (stderr = the Q111 CL7 BIND banner, discarded).  Concatenate OUTDIR/*.txt for the full log.
D=$(dirname "$0"); mkdir -p "$1"
sed -n "$2,$3p" "$D/jobs210.txt" | { n=$2; while read -r job; do
  python3 -I -u "$D/test210.py" $job > "$1/$(printf %02d $n).txt" 2>/dev/null; echo "job $n rc=$? : $job"; n=$((n+1)); done; }
