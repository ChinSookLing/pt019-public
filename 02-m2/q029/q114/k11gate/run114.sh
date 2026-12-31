#!/bin/bash
# PT019-Q114 core runner (Hesper, A03; TEST). Different-machine rerun of the Q112 set (Q109 + Q111) with the host's python3.
# usage: bash run114.sh TREE PY      TREE = canonical path of a WORKING COPY of kit/q114/pt019 (no symlinks), PY = interpreter
# Same commands/arguments as PT019-Q112 RUN112.sh (python3.13 -I -B there; "$PY -I -B" here):
#   P1 Q109 seven commands (Q049 sec 8: chain6/chain6b/chain6s sample, edge 2 20, e0 1 300, zr 7 400, zr 8 3000), chain6_v6.py
#   P2 Q109 long: q109_long.py v1|v2 x fib|pl|pllong   (Q090 E1/E2 v1 vs v2, plane-low 35, pllong 70)
#   P3 Q111 chain 45 8, chain 46 8, edge 3 20, stress 2 3000;  P3b w6 1 2000
#   P4 Q111 c45force111.py 7 452 20000 (after chain45/46: it reads their .out) + long111.py v2|v1 x fib|pad|pl
# Only change to any file: the five Q111 harness files (cl7chain/{cl7bind,d4cl7,g2cl7,threefcl7}.py, long111.py) carry the
# sandbox prefix /workspace/work/pt019 as an absolute path; it is replaced by TREE in the working copy (sed, recorded with
# before/after SHA-256 and a diff in reloc.txt). Frozen files (q029/q099/frozen/q058, q109/run/{frozen,ext,zips,cl7}) and
# every other file stay byte-identical (checked against KIT.SHA256SUMS before the run by the job script).
set -uo pipefail
TREE=$1; PY=$2; T=$TREE
[[ "$(realpath "$T")" == "$T" ]] || { echo "TREE not canonical: $T"; exit 2; }
L=$T/../master.log; : > "$L"
st() { echo "$(date '+%F %T %Z') $*" >> "$L"; }
# relocation (Q111 harness files only)
{ for f in q111/cl7chain/cl7bind.py q111/cl7chain/d4cl7.py q111/cl7chain/g2cl7.py q111/cl7chain/threefcl7.py q111/long111.py; do
    a=$(sha256sum "$T/$f" | cut -d' ' -f1); cp "$T/$f" "$T/../reloc.orig.tmp"
    sed -i "s#/workspace/work/pt019#$T#g" "$T/$f"
    b=$(sha256sum "$T/$f" | cut -d' ' -f1); echo "$f before $a after $b"
    diff "$T/../reloc.orig.tmp" "$T/$f"; done; rm -f "$T/../reloc.orig.tmp"
  echo "remaining /workspace references in python files (cl7load.py MANIFEST defaults are overridden in memory by chain6_v6 / cl7bind):"
  grep -rn "/workspace" "$T" --include=*.py | sed "s#$T#TREE#" ; } > "$T/../reloc.txt" 2>&1
# environment
{ "$PY" -I -c 'import sys,platform,os;print(sys.version.replace("\n"," "),"| executable",sys.executable,"| recursionlimit",sys.getrecursionlimit(),"| flags.isolated",sys.flags.isolated,"| platform",platform.platform(),"| machine",platform.machine(),"| impl",platform.python_implementation(),"| cpu_count",os.cpu_count())'
  echo "PY=$PY -> $(command -v "$PY")"; uname -a
  grep -m1 'model name' /proc/cpuinfo; grep -E '^(MemTotal|MemAvailable):' /proc/meminfo | tr -s ' ' | tr '\n' ' '; echo; } > "$T/../ENV.txt" 2>&1
P="nice -n 10 $PY -I -B"
# P1 (Q109 RUN109.sh body, interpreter swapped)
p1() { cd "$T/q109/run"; mkdir -p out; : > out/rc.txt
  run() { name=$1; shift
    ( s=$(date +%s); Q089_TSV=out/$name.a49.tsv Q092_F5TSV=out/$name.f5.tsv Q095_FTSV=out/$name.fchk.tsv Q101_CHAIN=out/$name.chain.tsv \
        timeout 7200 $P chain6_v6.py "$@" > out/$name.out 2> out/$name.err
      echo "$name rc=$? wall=$(( $(date +%s) - s ))s" >> out/rc.txt ) & }
  run chain6  sample 49 12; run chain6b sample 50 12; run chain6s sample-signed 49 12
  run edge edge 2 20; run e0 e0 1 300; run zr7 zr 7 400; run zr8 zr 8 3000
  wait
  $PY -V > out/python.txt 2>&1
  (cd out && sha256sum $(ls | grep -v -e '^rc.txt$' -e '^python.txt$' -e '\.err$' -e '^OUT.sha256$' | sort) > OUT.sha256)
  echo DONE >> out/rc.txt; }
# P2 (Q109 RUNLONG.sh body)
p2() { cd "$T/q109"; : > logs/rc_long.txt
  for v in v1 v2; do for f in fib pl pllong; do
    ( s=$(date +%s); timeout 1500 $P q109_long.py $v $f logs/long_${v}_${f}.tsv > logs/long_${v}_${f}.out 2> logs/long_${v}_${f}.err
      echo "$v $f rc=$? wall=$(( $(date +%s) - s ))s" >> logs/rc_long.txt ) &
  done; done; wait; echo DONE >> logs/rc_long.txt; }
# P3/P3b/P4 (Q111 RUN111.sh + w6 + c45force + RUNLONG.sh bodies, as in Q112 RUN112.sh)
p3() { cd "$T/q111"; : > logs/rc.txt
  lane() { for job in "$@"; do set -- $job; t=$(date +%s); timeout 2400 $P run111.py $1 $2 $3 logs/$4 2> logs/$4.err; echo "$4 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; done; }
  lane "chain 45 8 chain45" "edge 3 20 edge" &
  lane "chain 46 8 chain46" "stress 2 3000 stress" &
  wait; echo DONE >> logs/rc.txt
  t=$(date +%s); timeout 1500 $P run111.py w6 1 2000 logs/w6 2> logs/w6.err; echo "w6 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt
  t=$(date +%s); timeout 1500 $P c45force111.py 7 452 20000 logs/c45force.tsv > logs/c45force.out 2> logs/c45force.err; echo "c45force rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt; }
p4() { cd "$T/q111"; : > logs/rc_long.txt
  lane() { v=$1; for fam in fib pad pl; do t=$(date +%s); PT019_Q111_A49=$v timeout 1500 $P long111.py $fam logs/long_${v}_$fam.tsv > logs/long_${v}_$fam.out 2> logs/long_${v}_$fam.err; echo "long $v $fam rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc_long.txt; done; }
  lane v2 & lane v1 & wait; echo DONE >> logs/rc_long.txt; }
st START "$($PY -V 2>&1)"
( st P1 start; p1; st P1 done ) &
( st P2 start; p2; st P2 done ) &
( st P3 start; p3; st P3 done ) &
( st P4 start; p4; st P4 done ) &
wait
st ALLDONE
