#!/bin/sh
# PT019-Q213 driver: sh run213.sh OUTDIR -> each line of jobs213.txt in its own python3 -I -B process, address space capped at 2 GB
# (ulimit -v 2000000 KiB), wall cap 1200 s (timeout), stdout OUTDIR/NN.txt, stderr OUTDIR/NN.err; rc list in OUTDIR/rc.txt
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; n=1; : > "$1/rc.txt"
while read -r job; do
  ( ulimit -v 2000000; timeout 1200 python3 -I -B -u "$D/test213.py" $job > "$1/$(printf %02d $n).txt" 2> "$1/$(printf %02d $n).err" ); echo "job $n rc=$? : $job" >> "$1/rc.txt"
  n=$((n+1)); done < "$D/jobs213.txt"
echo ALLDONE >> "$1/rc.txt"
