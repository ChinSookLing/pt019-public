#!/bin/sh
# PT019-Q213: re-run of jobs 13-18 (U ... 0) after the final test213.py fixed a print-format bug in U(build=0) (TypeError at the last
# line, after every reported value had been printed); same caps as run213.sh.  sh rerun213.sh OUTDIR
D=$(cd "$(dirname "$0")" && pwd); n=1
while read -r job; do
  if [ $n -ge 13 ] && [ $n -le 18 ]; then
  ( ulimit -v 2000000; timeout 1200 python3 -I -B -u "$D/test213.py" $job > "$1/$(printf %02d $n).txt" 2> "$1/$(printf %02d $n).err" ); echo "job $n rc=$? : $job (rerun)" >> "$1/rc.txt"; fi
  n=$((n+1)); done < "$D/jobs213.txt"
echo RERUNDONE >> "$1/rc.txt"
