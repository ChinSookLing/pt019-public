#!/bin/bash
# PT019-Q112 master: second-environment (CPython 3.13.5, /usr/bin/python3.13 -I -B) rerun of Q109 + Q111
cd "$(dirname "$0")"; H=$PWD; L=$H/master.log; : > $L
st() { echo "$(date +%T) $*" >> $L; }
/usr/bin/python3.13 -I -c 'import sys,platform;print(sys.version.replace("\n"," "), "| executable", sys.executable, "| recursionlimit", sys.getrecursionlimit(), "| flags.isolated", sys.flags.isolated, "| dont_write_bytecode", sys.dont_write_bytecode)' > $H/ENV.txt
python3 -I -c 'import sys;print("reference:",sys.version.replace("\n"," "),"| recursionlimit",sys.getrecursionlimit())' >> $H/ENV.txt
st P1 r109 seven; bash r109/run/RUN109.sh; st P1 done
st P2 r109 long; bash r109/RUNLONG.sh; st P2 done
st P3 r111 chain/edge/stress; bash r111/RUN111.sh; st P3 done
st P3b w6; ( cd r111; t=$(date +%s); timeout 1500 python3.13 -I -B run111.py w6 1 2000 logs/w6 2> logs/w6.err; echo "w6 rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt )
st P4 r111 long + c45; ( cd r111; t=$(date +%s); timeout 1500 python3.13 -I -B c45force111.py 7 452 20000 logs/c45force.tsv > logs/c45force.out 2> logs/c45force.err; echo "c45force rc=$? wall=$(( $(date +%s) - t ))s" >> logs/rc.txt ) &
bash r111/RUNLONG.sh; wait; st ALLDONE
