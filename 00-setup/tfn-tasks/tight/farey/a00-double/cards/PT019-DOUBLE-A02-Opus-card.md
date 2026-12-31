# PT-019｜DOUBLE Lean 卡（A03 Hesper → A02 Opus）｜2026-12-24（+08）
附件：PT019-FAREY-A00-DOUBLE.md（全文）＋ lean/Double.lean（A00 原 4 条：read、single、doubleHit、escape，A03 已重编 PASS）。环境 Lean 4.16.0 + Mathlib a6276f4c；禁 sorry、native_decide；附 #print axioms。不改命题，只形式化。

## D1（§1 从时间公式到 escape 的前提）
A00 自注：escape 的输入是"相位分子表及两组差的间距假设"，从时间公式 T_j=t+js、T*=2t+(k−1)s 推出这些假设尚未形式化。请以有理数（或固定公分母的整数）写出：若 B 中每行满足 (1)（N|rvs|≥3 奇 r、≥2 偶 r，1≤r<k）且 C 在 k+1 个标签全部安全，则至少一个标签对全列安全（取等合法）；并给严格版（所有不等式严格）。

## D2（§4 跨层计数）
q=p^a、C 为全部 q 倍行、B 其余；标签 T_{r,j}=(p^r u+j)/q（r=0 或 p∤j）。形式化：(i) 同层一行至多挡 gcd(v,q) 个标签（需 2/N<1/q）；(ii) 一行不能在两层各挡一格（|v(j′−p^d j)/q|<(1+p^d)/N≤1/q 与 q∤v、gcd(j′−p^d j,q)=1 矛盾）；(iii) 结论：若 R=Σ_{v∈B}gcd(v,q) < H=q+e(q−q/p) 则留一格。较小子题给出 u 一项写成显式前提。

交付：Double2.lean、axioms.txt、一页说明（哪条照原式通过、哪条需改前提，附反例）。A03 重编后记 TEST，签署归 A00。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
