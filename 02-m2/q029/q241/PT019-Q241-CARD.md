# PT019-Q241 · 致 A05 DeepSeek · 补 3 个 GAP（证明草稿/TEST，只读，关网）
冻结文件只读不改。只用附件。请给出公式、推导、计数表；状态词只用 PROOF/TEST/OPEN/COUNTEREXAMPLE/GAP/IDEA（你只能写 TEST/GAP/COUNTEREXAMPLE）。
## G1 · [R1] L438 前置检查的精确形式
chain6_v10.py `rel_valid`（L437–443）：`M.rank_exact(Bs) != r-1` 在 `gso(Bs)` 之前；`any(b) and dot(b,x)==0` 更早，短路。
请写出 rel_valid 的精确代价 = 前置（非零+正交检查，按 r、s）+ rank_exact(m=r-1 行, r 列；m2_first.py L82) + gso(L401) + det 乘积 + gcd。给出各短路出口的分支代价，以及 G_B5 精确式需要的 [R1] 表达（Q238 指出 5sw+5 只在 s1=0 时紧）。
## G2 · Fraction `_from_coprime_ints` 计数约定
CPython 3.12.16 fractions.py 中 `_from_coprime_ints` 跳过 gcd。k235/k237 把 Fraction 运算记为 M/A/SLOT。请核对：gso 中 `F(dot)/D2[j]`、`p - mu*s_`、`sum(c*c)` 各走哪条构造路径（gcd 或 coprime 直通），并给出一个固定约定（建议：每次 Fraction 结果计 1 次 gcd 槽 + 对应 M/A），列出与 k235 计数的差。
## G3 · T 第三形式
Q237-A02 §6：若 C01/C04 移入 B_d，T = C05（+C02 当 d≤3）。请以 k237 的 C02、C05 系数复算：d≤3 应为 1,392+660b+78b²（Hesper 值），d=4/5 为 C05 = 650+310b+36b²。确认或给反例。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
