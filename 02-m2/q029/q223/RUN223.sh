#!/bin/bash
# PT019-Q223 (Hesper A03) regeneration. CPython 3.12.16, -I, asserts on. REPO = archive clone; X = Q173 nested packs
# unzipped (q173/gptc-*/*.zip and q173/PT019-Q173-PACK.zip, one dir per zip); MD = symlinks to q160..q222 *.md (depth <= 2).
# Coverage (cov/full.sh) and width probes (wp/wp.sh) run in a copy of the Q178 run tree (chain6_v10.py 33ab17e7 + frozen/,
# cl7/, ext/, zips/) and never edit a source file.
set -e; REPO=$1; X=$2; MD=$3; OUT=$4; G=$(dirname "$0")/gen; Q=$REPO/02-m2/q029
C2=$X/PT019-Q173-GPT-C-CP02/PT019-Q173-GPT-C-CP02; C4=$X/PT019-Q173-GPT-C/PT019-Q173-GPT-C-CP04
mkdir -p $OUT/cov; cp $(dirname "$0")/cov/cov_*.json $OUT/cov/
python3.12 -I $G/mk_linemap.py $Q/q170/chain6_v8.py $Q/q170/chain6_v9.py $Q/q178/chain6_v10.py $OUT
python3.12 -I $G/mk_refmap.py $OUT $Q/q178/chain6_v10.py $X $MD
python3.12 -I $G/mk_named.py $OUT $Q/q178/chain6_v10.py
python3.12 -I $G/mk_c3.py $C2 $C4 $OUT/c3_layers.tsv
python3.12 -I $G/mk_srcindex.py $REPO $OUT $X $MD
python3.12 -I $G/mk_wmap.py $(dirname "$0")/wp $OUT/c3_layers.tsv $OUT/width_map.tsv
(cd $OUT && sha256sum v8_to_v10_linemap.tsv v8_to_v10_hunks.tsv v8_ref_to_v10.tsv v10_named_lines.tsv c3_layers.tsv source_index.tsv source_keylines.tsv width_map.tsv)
