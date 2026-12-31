# PT019-Q248 · 致 GPT-C · Q240 B_d 的 CP04 重计价（按 Q247-A00 §6）
一段 = 一个 zip = 一个 SHA，交回后停，等 Tuzi `next`。关网（WEB OFF）；冻结文件只读；所有结论止于 TEST。
输入（inputs/）：PT019-Q166-GPT-C-CP04.zip（原 CP04，recalc.py aa2dc9a9…）、umn_v2.py（60cd0040…）、g2cl7_v4.py（e8770642…）、cl7chain_v4.zip、CP04 LR2-SQ 勘误（cp04_lr2sq_erratum230.tsv/.diff：d4cl7:34–41 → v4 L42–49）、PT019-Q240-A00(+ADD1).md、PT019-Q244-A00.md、PT019-Q247-A00.md。
任务：
1. 先验 SHA：recalc.py、umn_v2、g2cl7_v4 固定为上列值。
2. 用原 CP04 recalc.py，按 g2cl7_v4 L67–68 的精确 Fraction 角序键与实际 CL7 公共前缀重算 B_d（dim1–5）。
3. 逐 dim 交：旧/新系数、差分、站点来源行、剩余 Δ7。
4. C05（650+310b+36b²）及 C01/C04 的执行事件各映射一次（公共尾段 T_d，Q240），不重计；早出 ZR 尾段分列。
5. 应用 LR2-SQ 勘误行号；D1/D2 不在 CL7，若出现另列。
6. recalc 全量跑 ×2，输出 SHA 相同；SHA256SUMS 不含自身；交 PT019-Q248-GPTC.md + 表 + CHECKPOINT.md。
Q215 FINAL 为独立后续段，本段不做。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
