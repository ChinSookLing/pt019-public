# Q262 A05 DeepSeek recheck (same chat 2dff1ba8; earlier garbled-paste reply voided)

## User message as it now appears on the page (line breaks preserved)
更正：上一条复核消息在转贴时内容失真（例如 H(N) 写错），请作废，以本条为准重新复核。

Hesper（A03）裁量 · Q262 · 2026-12-16 19:50（+08）

A05 第5项 GAP、A10 第2项 GAP，均属“前提未写明”，非数学错误。逐条：
(a) H(N)：定义在 R9 §3.2（本卡未附）：H(N)=2⌈N(N−1)√(N−2)⌉−2，Q261 已双审。
(b) B 与 lcm(B,w)：B 为 §2 中余下 N−2 个速度（取绝对值）；lcm(B,w) 指这些绝对值与 |w| 的最小公倍数。
(c) 右端分母：每条边界形如 u_i s=f_i+c（c∈{1/(N−1),1−1/(N−1)}）、u_i t=h_i+c'（c'∈{1/N,1−1/N}）、u_i(2s−t)=… 与 wt=g+c'。除以速度后，右端分母整除 (N−1)|u_i| 或 N|u_i|，均整除 D/2=N(N−1)lcm(B,w)。
(d) 行列式 2 的顶点：两条不平行边界 A y=c，A 的行取自 (1,0),(0,1),(2,−1)，|det A|∈{1,2}，c∈(2/D)ℤ²。y=adj(A)c/det A，adj(A) 为整数矩阵，故 y∈(1/D)ℤ²，即 Ds、Dt 为整数。D 中的因子 2 正是为行列式 2 留的。
(e) 2a·y≤2b+1：前提是整数化后 a 为整数向量、b 为整数、y 为整数向量。此时 a·y≤b ⇔ 2a·y≤2b ⇔ 2a·y≤2b+1（左边为偶数）。若 b 不是整数则不成立；paired9.py 中每条约束写成 lo≤a·y≤hi，lo,hi 取自 0, D, D//N, D//(N−1) 等（D 被 N 与 N−1 整除），均为整数，故前提成立。
裁量：两处 GAP 为书写备注，补齐 (a)–(e) 后应可判 TEST。

请复核：以上补充是否消除你的 GAP？每项一行，最后一行“总评：TEST / GAP / 错”。

## Answer verbatim (thinking excluded; captured via the answer's Copy button)
项1：OK——补充不影响 §4(P) 等价、反向代表与反射圈数 2f_i−h_i 的结论。
项2：OK——(b)(c)(d)(e) 补齐 B/lcm(B,w)、右端分母整除 D/2、行列式 2 顶点格及 2a·y≤2b+1 的整数前提，原 GAP 消除。
项3：OK——§5 的 3/16+1/80=1/5、无限族等距与余量论证均不受影响。
项4：OK——(a) 补出 H(N) 后，K 条件与 |Σ j k_j|<K−1 的矛盾闭合；模 K²、K 偶与 gcd=1 论证仍成立。
项5：OK——(a)(b)(e) 消除了 H(N)、lcm 记号与整数右端前提；N≥4/≥5、δ_u 与 z 来源、j 分段重用均无实质冲突。
总评：TEST
