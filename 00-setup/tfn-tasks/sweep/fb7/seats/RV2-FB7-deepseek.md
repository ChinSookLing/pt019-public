[DeepSeek] · [#1ABC9C]

逐条核算：

1. aux3 — TEST。x,y<3 且 y≠0 ⇒ y∈{1,2}；若 (x*y)%3=0 且 3∤y，则必有 3∣x，结合 x<3 得 x=0。
2. three_dvd_of_mul — TEST。3 为质数，Euclid 引理直接成立。
3. pow3_dvd_of_mul — TEST。e=0 时 3^e=1，整除平凡；e>0 可对 e 归纳逐次消去 3 因子，且 3∤u 保证因子全留于 m。
4. e2_family — TEST。左侧 N·fold=3；v=1 与 M%3=1 时 fold 均=1，故 3≤3（取等合法）；M=1 重复行不影响。
5. e2_family' — TEST。左侧 N·fold=3；M%3=2 时 fold=min(2,1)=1，3≤3（取等合法）。

第6–11固定见证左侧（D3 各行 N·fold 对 d，按 v 顺序，取等合法）：

6. f_5_10 — TEST。N=5,d=13,a=3；fold：3,6,4,6；N·fold：15,30,20,30，均≥13。
7. f_6_20 — TEST。N=6,d=23,a=4；fold：4,8,11,7,9；N·fold：24,48,66,42,54，均≥23。
8. f_7_30 — TEST。N=7,d=31,a=5；fold：5,10,15,11,6,7；N·fold：35,70,105,77,42,49，均≥31。
9. f_8_40 — TEST。N=8,d=47,a=20；fold：20,7,13,14,6,21,9；N·fold：160,56,104,112,48,168,72，均≥47。
10. tight_5 — TEST。N=5,d=5,a=1；fold：1,2,1,2；N·fold：5,10,5,10，均≥5（5≥5 取等）。
11. tight_6 — TEST。N=6,d=6,a=1；fold：1,3,2,1,3；N·fold：6,18,12,6,18，均≥6（6≥6 取等）。

总计：TEST 11 · GAP 0 · COUNTEREXAMPLE 0 · 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账