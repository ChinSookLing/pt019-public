#!/bin/sh
# PT019-Q211 test driver: sh run211.sh OUTDIR  -> every line of jobs211.txt in its own python3 -I process, address space capped at
# 2 GB (ulimit -v 2000000 KiB; the table-route jobs end in MemoryError there), stdout to OUTDIR/NN.txt, stderr to OUTDIR/NN.err.
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; n=1
while read -r job; do
  ( ulimit -v 2000000; Q211_MEMCAP=2GB python3 -I -u "$D/test211.py" $job > "$1/$(printf %02d $n).txt" 2> "$1/$(printf %02d $n).err" ); echo "job $n rc=$? : $job"
  n=$((n+1)); done < "$D/jobs211.txt"
