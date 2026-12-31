#!/bin/bash
# PT019-Q230 tables (deterministic; run twice, SHA compared).  Same namespace rule as RUN230.sh (archive seen at /tmp/pt019a).
#   bash RUNTAB230.sh CP04_DIR   with runs/h1, runs/h2 already present (CP04_DIR = unzip of q173/gptc-final/PT019-Q173-GPT-C.zip -> PT019-Q173-GPT-C-CP04)
set -e; H=/tmp/pt019a/02-m2/q029/q230; Q=/tmp/pt019a/02-m2/q029; CP=$1; PY="nice -n 10 python3.12 -I -B"; cd $H
for h in h1 h2; do $PY hash230.py runs/$h $Q/q211/cmp211.py > hash230_$h.txt; done
for k in 1 2; do
  rm -rf runs/h1.tables runs/h2.tables
  $PY sum230.py runs/h1 $Q/q224/runs/h1/q $Q/q211/cmp211.py > sum230_h1.txt
  $PY sum230.py runs/h2 $Q/q224/runs/h1/q $Q/q211/cmp211.py > sum230_h2.txt
  $PY mk_ld230.py $CP $Q/q225/a02/pack/k225.py > ld230.out
  mkdir -p cp04err; $PY mk_cp04err230.py $CP $Q/q132/cl7chain_v4/d4cl7.py $Q/q218/cl7chain_v6-lr7/d4cl7.py cp04err > cp04err/receipt.txt
  rm -rf tables; mv runs/h1.tables tables; mv runs/h2.tables tables_h2
  (sha256sum sum230_h1.txt sum230_h2.txt ld230.out cp04err/* tables/* hash230_h1.txt hash230_h2.txt) > TABLES-RUN$k.sha256
  diff <(cd tables && sha256sum *) <(cd tables_h2 && sha256sum *) > /dev/null && echo "run$k: tables from h1 == tables from h2"
  rm -rf tables_h2
done
cmp TABLES-RUN1.sha256 TABLES-RUN2.sha256 && echo "tables run1 == run2"
cmp sum230_h1.txt sum230_h2.txt && echo "sum h1 == h2"
diff <(grep TOTAL hash230_h1.txt) <(grep TOTAL hash230_h2.txt) && echo "hash TOTAL h1 == h2"
