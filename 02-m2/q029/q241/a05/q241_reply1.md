# DeepSeek PT019-Q241 — Reply 1 (G1/G2/G3)

Chat URL: https://chat.deepseek.com/a/chat/s/15140bfd-d44d-43ad-a155-f56891ac8a32
Chat title: "Q241 G1 G2 G3" · DeepThink ON · Search OFF · 6/6 attachments uploaded
Page notice on the sent message: "Length limit reached. DeepSeek can only read the first 61%."
Header shown by DeepSeek: "Thought for 130 seconds"
Reply text below is reconstructed from the rendered answer (MathML math normalized to \\( ... \\)); wording is verbatim.

---

以下为只读、关网结果；未改任何冻结文件。状态词仅用 TEST/GAP/COUNTEREXAMPLE。

## G1 · rel_valid 精确代价与 B5 的 [R1] 表达

TEST。令
- \(𝑟=len⁡(𝑥)\)，
- \(𝑚=𝑟−1=len⁡(𝐵𝑠)\)，每行长度 \(𝑟\)，
- \(𝑃=(𝑚2)\)。

rel_valid(Bs,x) 源文本为：
python
if not all(any(b) and dot(b,x)==0 for b in Bs) or M.rank_exact(Bs)!=r-1: return False _, D2 = gso(Bs); det=F(1) for d in D2: det *= d return det == sum(c*c for c in x) and gcd(*Bs[0])==1

### G1.1 前置检查与短路出口

对每一行 \(𝑏𝑗\) 定义 \(𝑧𝑗={min⁡{𝑖:𝑏𝑗[𝑖]≠0}+1,𝑏𝑗≠0,𝑟,𝑏𝑗=0.\)
any(b_j) 的整数真值扫描代价为 \(𝑧𝑗\)。若 \(𝑏𝑗≠0\)，再执行 dot(b_j,x)：\(𝑟\) 次整数乘、\(𝑟\) 次整数加（含 sum 起点）。dot 结果非零则 all 立即短路。

| 出口 | 触发条件 | 代价（整数计） | 是否进入 rank_exact | 是否进入 gso/det/gcd |
|---|---|---|---|---|
| E0 | 第 \(𝑗\) 行 \(𝑏𝑗=0\) | \(∑𝑖<𝑗(𝑧𝑖+𝑟𝑀+𝑟𝐴)+𝑧𝑗\) | 否 | 否 |
| E1 | 第 \(𝑗\) 行 \((˙𝑏𝑗,𝑥)≠0\) | \(∑𝑖<𝑗(𝑧𝑖+𝑟𝑀+𝑟𝐴)+𝑧𝑗+𝑟𝑀+𝑟𝐴\) | 否 | 否 |
| E2 | 前置全过，rank_exact(Bs)!=r-1 | 前置全过代价 \(+\) rank_exact(q)，\(𝑞<𝑚\) | 是 | 否 |
| E3 | rank 过，但 det != |x|_2^2 | 前置 \(+\) rank \(+\) gso \(+\) det 乘积 \(+\) sum(c*c) \(+\) 比较 | 是 | gso/det，否 gcd |
| E4 | det==|x|^2 但 gcd(*Bs[0])!=1 | E3 \(+\) 1 次 gcd | 是 | 是，返回 False |
| E5 | 全过 | E4，返回 True | 是 | 是 |

前置全过代价：\(𝐶prepass=∑𝑗=0𝑚−1𝑧𝑗+𝑚(𝑟𝑀+𝑟𝐴).\)

### G1.2 rank_exact(m=r-1 行, r 列) 的精确参数式

m2_first.py L82 的 rank_exact：初始 \(𝑚𝑛\) 个 Fraction(int)；设实际主元数 \(𝑞\)，第 \(𝑝\) 个主元列 \(𝑐𝑝\)，该步消去行数 \(𝑒𝑝=#{𝑖≠𝑝:𝑀[𝑖][𝑐𝑝]≠0},𝐸=∑𝑝=0𝑞−1𝑒𝑝.\)
则 Fraction 运算代价为：

| 项 | 次数 |
|---|---:|
| Fraction(int) 构造 | \(𝑚𝑛\) |
| __truediv__：M[i][c]/M[r][c] | \(𝐸\) |
| __mul__：f*b | \(𝑛𝐸\) |
| __sub__：a-f*b | \(𝑛𝐸\) |
| 主元搜索行测试 | \(∑𝑠𝑝\) |
| 消去条件测试 | \(𝑚𝑞\) 上界 |

若 \(𝑞≠𝑚=𝑟−1\)，立即返回 False，不进入 gso。稠密满秩泛型 \(𝐸=𝑚(𝑚−1)\)；但精确值由主元列与零模式决定，不能只用 \(𝑟\) 给出唯一常数。

### G1.3 gso(Bs) 的 k235 闭式

k235 的 formula(m,n)（此处 \(𝑛=𝑟=𝑚+1\)）：
\(𝑃=(𝑚2),𝑁int=𝑚+𝑚𝑛+𝑃(𝑛+1)+𝑚,𝑁copy=𝑃,𝑀=2𝑛𝑃+𝑚𝑛,𝐴=𝑛𝑃+𝑚𝑛,𝑆=𝑛𝑃,𝐷=𝑃,𝐵=𝑃.\)

| \(𝑚,𝑛\) | \(𝑃\) | __new__/int | __new__/copy | _mul | _add | _sub | _div | __bool__ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(𝑚=3,𝑛=4\)（rank 4 的 Bs） | 3 | 33 | 3 | 36 | 24 | 12 | 3 | 3 |
| \(𝑚=2,𝑛=3\)（rank 3 的 Bs） | 1 | 14 | 1 | 12 | 9 | 3 | 1 | 1 |

### G1.4 det 乘积与 gcd

D2 长度 \(𝑚\)。
- det=F(1)：1 次 Fraction(int)。
- for d in D2: det*=d：\(𝑚\) 次 Fraction 乘。
- sum(c*c for c in x)：\(𝑟\) 次整数乘、\(𝑟\) 次整数加（含 sum 起点）。
- det == ...：1 次比较。
- 若比较为真，gcd(*Bs[0])：1 次多参数 C 级 gcd（可等价看成 \(𝑟−1\) 次二元 gcd）；若比较为假，不调用 gcd。

### G1.5 B5 的 [R1] 精确表达

k235 已给：
- \(𝑚=3\) 时，lll34 内 gso 总数为 \(𝐺lll(3)=2𝑎+3𝑏=2𝑠1+5𝑠2+5,\) 其中 \(𝑠1\) 为 \(𝑘=1\) 层 swap 数，\(𝑠2\) 为 \(𝑘=2\) 层 swap 数，\(𝑠𝑤=𝑠1+𝑠2\)。因此 \(𝐺lll(3)=5𝑠𝑤+5−3𝑠1.\) 所以 \(5𝑠𝑤+5\) 只在 \(𝑠1=0\) 时紧；一般精确式必须带 \(𝑠1\)：\(𝐺lll(3)=5𝑠𝑤+5−3𝑠1=2𝑠1+5𝑠2+5.\)
- \(𝑚=2\) 时：\(𝐺lll(2)=2(𝑠𝑤+1)=2𝑠𝑤+2.\)

B5 的 fail_check 中 gso 入口为：signed_conditions(Mrel) 1 次、rel_valid(Mrel,x) 至多 1 次、lll34(x) 的 \(𝐺lll\)、signed_conditions(Bs) 1 次、rel_valid(Bs,x) 至多 1 次。令 \(𝛿𝑀,𝛿𝐵∈{0,1}\) 表示两个 rel_valid 是否真正走到 gso，则 \(𝐺𝐵5=2+𝛿𝑀+𝛿𝐵+𝐺lll.\)
在 k235 回放的记录行中 rel=1, s_ok=1，故 \(𝛿𝑀=𝛿𝐵=1\)：

| 情形 | \(𝐺𝐵5\) |
|---|---|
| \(𝑚=3,𝑟=4\) | \(9+2𝑠1+5𝑠2=5𝑠𝑤+9−3𝑠1\) |
| \(𝑚=2,𝑟=3\) | \(6+2𝑠𝑤\) |

因此 G_B5 精确式需要 [R1] 给出 \((𝑠𝑤,𝑠1)\)；仅给 \(𝑠𝑤\) 时，\(𝑚=3\) 只能给上界 \(5𝑠𝑤+9\)，等号当且仅当 \(𝑠1=0\)。

## G2 · Fraction _from_coprime_ints 计数约定

TEST。CPython 3.12.16 的 fractions.py 中 _from_coprime_ints 本身跳过 gcd；但 _add/_sub/_mul/_truediv 在调用 _from_coprime_ints 前会做交叉 gcd 约化。因此“结果由 _from_coprime_ints 构造”不等于“没有 gcd 调用”。

### G2.1 gso 中各表达式的路径

| gso 表达式 | 构造路径 | 实际 gcd 倾向 | 固定约定下的槽 | k235 已有槽 | 与 k235 差 |
|---|---|---|---|---|---|
| F(c)，v=[F(c) for c in b] | Fraction(int) 一参直通 | 无 gcd | 1 个构造 SLOT，0 gcd | __new__/int | 0 |
| F(dot(b,bs[j])) | dot 返回 Fraction；F(Fraction) 复制一参 | 无 gcd | 1 个 copy SLOT，0 gcd | __new__/copy | 0 |
| dot(b,bs[j]) 内部 p*q | int * Fraction → _mul | 有交叉 gcd | 每项 1 gcd + 1 MUL | _mul 已计 | \(+1\) gcd/项 |
| dot(...) 的 sum | Fraction + Fraction → _add | 有 gcd | 每项 1 gcd + 1 ADD | _add 已计 | \(+1\) gcd/项 |
| F(dot)/D2[j] | _truediv → gcd 约化后 _from_coprime_ints | 有 gcd（通常 2 次 C gcd） | 1 gcd + 1 DIV | _div 已计 | \(+1\) gcd/结果 |
| mu*s_ | _mul | 有交叉 gcd | 1 gcd + 1 MUL | _mul 已计 | \(+1\) gcd/结果 |
| p - mu*s_ | _sub | 有 gcd | 1 gcd + 1 SUB | _sub 已计 | \(+1\) gcd/结果 |
| c*c in sum(c*c) | _mul | 有 gcd | 1 gcd + 1 MUL | _mul 已计 | \(+1\) gcd/结果 |
| sum(c*c) 的加法 | _add | 有 gcd | 1 gcd + 1 ADD | _add 已计 | \(+1\) gcd/结果 |

固定约定（建议采用）：每个算术结果 _add/_sub/_mul/_truediv 计 1 个 gcd 槽 + 对应 M/A/DIV；Fraction(int) 与 Fraction(Fraction) 只计构造 SLOT，不计 gcd。此约定不是 CPython 实际 gcd 次数（_mul/_div 常为 2 次，_add/_sub 为 1 或 2 次），而是账本约定。

### G2.2 与 k235 每 gso 计数的差

按上述约定，每 gso 的 gcd 槽数 = _mul + _add + _sub + _div：

| \(𝑚,𝑛\) | _mul | _add | _sub | _div | 约定 gcd 槽 | k235 gcd 槽 | 差 |
|---|---|---|---|---|---|---|---|
| \(𝑚=3,𝑛=4\) | 36 | 24 | 12 | 3 | 75 | 0 | +75 |
| \(𝑚=2,𝑛=3\) | 12 | 9 | 3 | 1 | 25 | 0 | +25 |

若把 Fraction(int) 与 Fraction(Fraction) 构造也硬按“每个 Fraction 结果 1 gcd 槽”计，则差变为：\(+(75+33+3)=+111(𝑚=3,𝑛=4),+(25+14+1)=+40(𝑚=2,𝑛=3).\)
这是约定口径差异，不是 CPython 实际 gcd 调用数。
rel_valid 的 det 乘积：\(𝑚\) 次 Fraction 乘 → 约定下 \(+𝑚\) gcd 槽。rank_exact：约定下 \(+𝐸(1+2𝑛)\) gcd 槽（\(𝐸\) 为消去行数），k235 的 per-gso 闭式不含此项，需单列。

## G3 · T 第三形式复算

GAP。附件 k237.py 在可读内容中于 python def G_(w, model): if model == 'C2': return pmul(lin(w * 5 + 处截断，未包含 C02、C05 的系数定义。因此无法用附件中的 k237 系数独立复算。
在可读范围内只能给出条件式 TEST：
- 若 d=4/5 的 \(𝐶05=650+310𝑏+36𝑏2\)，则与题述一致。
- 若 d≤3 的 \(𝑇=𝐶05+𝐶02\) 要等于 Hesper 值 \(1392+660𝑏+78𝑏2,\) 则在 \(𝐶05=650+310𝑏+36𝑏2\) 下必须有 \(𝐶02=(1392−650)+(660−310)𝑏+(78−36)𝑏2=742+350𝑏+42𝑏2.\)
即条件为：\(𝑇=𝐶05+𝐶02=1392+660𝑏+78𝑏2⟺𝐶02=742+350𝑏+42𝑏2.\)
若 k237 的 C02 系数不是 \(742,350,42\)，则题述 Hesper 值出现 COUNTEREXAMPLE；但当前附件截断，不能读取该系数，故 G3 记为 GAP，不能确认。
