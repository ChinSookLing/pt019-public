# DeepSeek PT-019 R36-A02 (Opus C line) non-author review — dispatched 2026-12-19 ~18:40 +08

Chat URL: https://chat.deepseek.com/a/chat/s/dcc068bd-8e93-47b7-934f-b336c6cd22b8
Chat title: R36审读挑战逐项
Settings: New chat, DeepThink ON, Search OFF. Signed-in account: Chin Sook Ling.
Attachments uploaded: R36-A02.md (MD 15.42KB), extract36.py.txt (TXT 3.48KB), c16n.py.txt (TXT 18.71KB), bounds36.py.txt (TXT 6.3KB)
Thinking time: "Thought for 102 seconds". No usage-limit banner, no error, no looping; answer streamed to completion (copy/regenerate/read-aloud + Usage cost controls present).
Note: text below is the answer as rendered on the page (Markdown ** emphasis is not carried in the page's text layer); nothing is omitted.

---

实际读到的附件范围：我读到的是 R36-A02.md 全文（§1–§7）、extract36.py.txt 全文、c16n.py.txt 全文、bounds36.py.txt 全文。未提供/未独立读到：TFN_R36_v8.lean、r36.py、r36.out、d10.jsonl、replay.sh、SHA256SUMS、lib/ 原件、R35 的 C16R-REVIEW.md/RULING.md 原文、DEFS v1 原文。因此下面只做静态推导与小例手算；A03 报告的编译、重放、暴力对照、SUMS 26/26 只作为报告引用，不算我独立复核。

## 1. 定理 1 与维数无关性

判定：部分对；成本/范围上 GAP，且有一个具体 COUNTEREXAMPLE（对“任意列 + f(N)”的成本主张）。

- 在 c16n.py 中未看到 K≤6 的硬编码：solve_row 构造环境维 m+1，search 对任意 k 递归，Bk(k)、Nk(k) 对任意 k 定义；vertices 用 combinations(range(K),k)，没有固定维数上限。故算法层面没有隐含 K≤6 步骤。
- 但主文 §1 写“搜索深度 ≤ K = m + 1 ≤ N”。这只在相异速度数 m=|U|≤N−1 时成立。Extract_N 的定义和 §3 又明确允许列长 ≠N−1。例如 V=(1,2), N=2：U={1,2}, m=2, K=3>N=2。§3 自己把 (1,2), N=2 → EMPTY 列为内部门槛例。此时判定仍可终止，但主文的 N_K 节点界、f(N)=max_{2≤K≤N} 不覆盖 K=3。
- 所以：定理 1 的判定正确性可仍对任意有限 K 成立，但“任意列 V”的成本界与 K≤N 的终止/节点界表述不一致；f(N) 对 (1,2),N=2 未定义覆盖。R35 原文未附，无法独立核其“维数无关”签审范围；本附件只能确认代码无 K≤6 硬限制。

状态：GAP（成本范围）/ COUNTEREXAMPLE（V=(1,2),N=2 对 K≤N 与 f(N) 定义）。

## 2. C16N 的教科书式 LLL 与 R35 分支界

判定：对（静态 TEST）。

- lll_ip 每次对当前 i 先 for j in range(i-1,-1,-1): red(i,j)，再做 Lovász 判别。red 取 q=round(mu[i][j])，完整尺寸约化后 |μ_ij|≤1/2。
- 不交换时 Bn[i] ≥ (δ−μ²)Bn[i−1]，δ=3/4，|μ|≤1/2，故 Bn[i] ≥ (3/4−1/4)Bn[i−1]=1/2·Bn[i−1]，即 ‖b*_{i−1}‖²≤2‖b*_i‖²。交换更新公式是标准 LLL 公式，输出仍为 δ=3/4 的约化基。
- R35 的分支界 B_k 若只依赖“尺寸约化 |μ|≤1/2 + 正交长比 ≤2 + 正交长不增”，则原样适用。附件中 search 的分层确实只用了约化基的末 Q-正交分量与顶点投影区间。 但 R35 原文未附，不能独立确认其分支界是否还用了旧增量次序的额外中间性质；这是引用核验点，不是本附件代码的反例。

状态：对 / TEST（静态）；R35 原文核验为 GAP（引用未附）。

## 3. §2.1 (L1)–(L4)

判定：L1、L2、L3 对；(L4) 的“全程 (3/2)^k 增长”有 GAP；μ 分母 ≤B₀^k 对。

- (L1) 对。d_i 是整数；尺寸约化不改 d_i；换位使 d_{i−1} 至少乘 4/3 下降。次数 ≤ k(k−1)/2 · log₂B₀ / log₂(4/3) ≤ (5/4)k(k−1)log₂B₀。系数 1/log₂(4/3)≈2.409，乘 k(k−1)/2 得 1.2045 k(k−1)≤1.25 k(k−1)。
- (L2) 对。 交换后 新 Bn_{i−1}=旧 Bn_i+μ²旧 Bn_{i−1}<(3/4)旧 Bn_{i−1}， 新 Bn_i=旧 Bn_{i−1}·旧 Bn_i/新 Bn_{i−1}≤旧 Bn_{i−1}。故最大正交长不增；尺寸约化不改正交化。
- (L3) 对，但需注明 λ_max 是初始 Gram 的。 初始每个向量平方长 ≤B₀，初始 Gram 的迹 ≤kB₀，故 λ_max≤kB₀，det≥1，λ_min≥(kB₀)^{-(k−1)}。输出 ‖b_i‖²≤(1+(i−1)/4)B₀≤kB₀；把输出向量写成初始基的整数坐标 w，则 Q(w)=‖b_i‖²≤kB₀，故 ‖w‖²≤(kB₀)^k。若把 λ_max 误用于输出 Gram，会多出因子 k；主文应写明是初始 Gram。
- (L4) 分母对，但“全程”增长论证有 GAP。 d_j μ_ij 为整数且 d_j≤B₀^j≤B₀^k，故 μ 分母 ≤B₀^k，对。 但主文的 (3/2)^k(√k·B₀^{k/2}+1) 递推只覆盖一次完整尺寸约化中连续 red 的累积。Lovász 交换后，新的 μ_{i,i−1}=m·Bn_{i−1}/Bnew，其中 m=旧 μ_{i,i−1}，Bnew=Bn_i+m²Bn_{i−1}。若 |m| 很小而 Bn_i 很小，可使 Bnew≈m²Bn_{i−1}，于是新 μ 放大到约 1/|m|。非零有理 m 的分母 ≤B₀^k，故可出现 |μ| 达 B₀^k 量级，而不是 B₀^{k/2}。随后尺寸约化会把它降回，但过程最大位长必须计入交换瞬间。 表中 Q_mu_bits 可能因 2kσ+… 保守而仍够，但 §2.1(L4) 的“全程”论证本身不完整，需要补交换后界或改按 d_j 分母界直接估。

状态：GAP（L4 全程增长）；其余对 / TEST。

## 4. §2.2 表：γ、交换次数、α、unimod_first、b_{k−1}

判定：对（静态式界，保守）；α 的展开是小 GAP。

- 顶点位长 γ：A_S 元素位长 ≤b，右端 lo/hi−o 位长 ≤max(b,H)+1；Cramer/Hadamard 给 γ=kM+⌈k lg k/2⌉+2，M=b+H。这是 H 的线性式，合法且偏宽。
- 单纯形交换次数：每次交换体积比 >2；vol P'≤2^{k(γ+1)}，vol S₀≥2^{-2kγ}/k!，故次数 ≤3kγ+k+lg(k!)。对。
- 退化步 α：差向量通分后取子式，位长 α=k(2(k+1)γ+1)+⌈k lg k/2⌉+1，是 H 的线性式；推导在附件中只写“行通分后取子式”，属未展开但保守。对（GAP：证明未展开）。
- unimod_first 的 W：每次 gcd 合并两列，贝祖系数位长至多 α+O(1)，共 k−1 次，故 W 位长 ≤(k−1)(α+1)。对。
- 递推 b_{k−1}：lmax(child_bits, flat_child_bits) 在不可比时取和，保持 aH+c 线性；复合后系数只依 (K,k)，但可极大（主文给的 b₂≈1.3×10²²H 与此一致）。对。
- 注意：b_{k−1} 线性成立的前提是每一步常数系数不随 H；这里所有 lg k、lg K、k! 都是常数，满足。

状态：对 / TEST；α 子式推导为小 GAP（未展开，不影响线性性结论）。

## 5. §2.3 成本换算、k(N)=3、f(N) 是否计入 D3/D2

判定：k(N)=3 对；D3/D2 形式上“计入”但 extra 写法不精确；大 GAP/COUNTEREXAMPLE 仍是 K>N。

- 单次有理运算 30(2Z+2)²：学校乘法/长除/gcd 的 O(Z²) 宽界，常数 30 很宽，静态上可接受。
- H≤(1+L)(lg N+1) 对（L≥0）：H=L+lgN+1≤(L+1)(lgN+1)。于是 aH+c≤[a(lgN+1)+c](1+L)。ops_k 是 H 的线性式，Z_k 是 H 的线性式，(2Z+2)² 是 H 的二次式，乘起来 H³，故 k(N)=3 成立。
- f(N) 确实加了 extra：代码 extra=2*K*cop(F(lg(N)+2)) + m*cop(F(2))，名义上对应两次 D3 验收与 D2 gcd。但这里 cop 的位长参数写成 lg(N)+2 和 2，不是 H 或 L 的线性式；不能直接由 §2.3 的 aH+c 换算说明。由于最终乘 (1+L)^3，对 L≥1 这些常数项可能仍足够覆盖 O(L²) 的 D3/gcd，但证明上需改写：例如 Z_D3≈H、Z_gcd≈L，或明确给出常数比较。小 GAP。
- 大 GAP/COUNTEREXAMPLE：f(N)=max_{2≤K≤N}。对 V=(1,2), N=2，K=3>N=2，f(2) 不覆盖。§3 自己列此例为内部门槛 EMPTY；故“Cost(N,L)≤f(N)(1+L)^3 对任意非空列 V”按定义未证，且按 K=3 的节点界系数很可能超过 f(2)（f(2)≈2^53，而 K=3 的逐 K 系数由递推可能更大）。至少是定义缺口。
- 另：L 需明确是“最大元素位长”还是“总输入位长”。若列很长而 L 取总位长，H 定义与列数关系会变；若 L 取最大位长，则 K 由列数决定，正是上述缺口。

状态：k=3 对 / TEST；f(N) 范围 GAP / COUNTEREXAMPLE（(1,2),N=2）；extra 位长写法小 GAP。

## 6. §3 完整输入与 D1–D3 一致性

判定：判定层对 / TEST；有两个附注 GAP。

- 负号：D3 用 r=[v*a%D for v in V]，Python 负数取模给非负余数；min(r,D−r) 与 |v| 相同。对。
- 重复：U=sorted(set(abs(v)))，D3 在原列重验；重复行不改变条件。对。 附注：extract 默认 N=len(V)+1；若未显式给 N，重复行会改默认门槛。主文“重复不改门槛”应限定为显式 N 固定；否则是小 GAP。
- 公因数：decide 内除 g，返回 t=F(a,D)/g，D3 用原列。对。
- 等号：盒为闭盒 lo/hi 含端，D3 M≥0，等号通过。对。
- N=2：D=2u，例 (5)→1/10 手算：r=5*1 mod10=5，min(5,5)=5，2*5−10=0，通过。对。
- 列长≠N−1：主文明确只作内部 (N,U) 调用，不宣称属于 Ω_N（D1）；判定上 decide(U,N) 门槛用 N，不用 |U|+1。对。 但 V=(1,2),N=2 同时是 K=3>N 的成本反例；判定与 D3 一致，成本界不一致。

状态：对 / TEST（判定层）；默认 N 重复影响与 K>N 成本为 GAP。

## 7. §4 FirstValid_N

判定：对 / TEST。

- first_valid 顺序执行 rules：返回 None 记 MISS 继续；返回候选 t 后立即用 d3 重验，合法则 HIT，不合法记 BAD-CERT 并继续；表末固定调用 extract。
- 保证只依表末：若 ExistsSafe_N(V)，前面规则全部失手（MISS 或 BAD-CERT）后，由定理 1 的 Extract_N 交证。对。
- 失手路径成本：所有失败规则都执行后才到表末，故总成本是 Σ 规则成本 + Extract 成本；前提是每条规则有自己的 c_i(N)(1+L)^{k_i} 界。主文定理 2 的写法对。
- 小注意：first_valid 不捕获规则抛异常；规则表需满足 D5“只回证书或 MISS，不抛”。这是规则表契约，不是本代码反例。

状态：对 / TEST。

## 8. §5 缺口声明

判定：D12b OPEN 准确；“E 仍是唯一缺口”表述夸大，GAP。

- N_N 由 B_k≈2k²2^{k/2} 递乘，量级 2^{Θ(N²)}；f(N) 超多项式。D12b（对 N 统一多项式）确实 OPEN。D12a 的直接候选数 ≤3(N−1)N_N 与 L 无关，但 N_N 超多项式；主文没有宣称实务便宜。对。
- “E 仍是唯一缺口”若指“条件式归约的存在性假设”，可以这样说；若指整个项目唯一未完成，则不准确。至少还有：
  1. D12b OPEN；
  2. Lean 只形式化 ScaleLift，闭弧左端引理与 C16N 几何未进 Lean；
  3. §2.1(L4) 的全程过程界有 GAP；
  4. 任意列 K>N 时 f(N) 未覆盖；
  5. R35 原文未附，维数无关签审范围需核。
- 因此建议改为“E 是存在性主缺口；D12b 与上述证明/形式化缺口另列”。

状态：D12b OPEN 对；‘唯一缺口’为 GAP（表述夸大）。

## 汇总

| 项 | 判定 | 状态 |
|---|---|---|
| 1 维数无关/K≤6 | 无 K≤6 硬步骤；但有隐含 K≤N 成本范围缺口 | GAP / COUNTEREXAMPLE（(1,2),N=2） |
| 2 教科书 LLL | 输出满足 \|μ\|≤1/2、正交长比 ≤2；分支界可原样用（待 R35 原文） | 对 / TEST |
| 3 (L1)–(L4) | L1/L2/L3 对；L4 全程增长有缺口；分母界对 | GAP（L4） |
| 4 §2.2 表 | γ、交换次数、α、W、递推均线性；α 推导未展开 | 对 / TEST（小 GAP） |
| 5 §2.3 与 f(N) | k=3 对；extra 写法不精确；K>N 不覆盖 | GAP / COUNTEREXAMPLE |
| 6 §3 输入 | 判定层与 D1–D3 一致；默认 N 重复与 K>N 成本附注 | 对 / TEST（附 GAP） |
| 7 FirstValid_N | 失手成本、BAD-CERT、只依表末均成立 | 对 / TEST |
| 8 §5 缺口 | D12b OPEN 准确；“E 唯一缺口”夸大 | GAP（表述） |

最需要 A00 裁定的两点：

1. Extract_N 声称“任意列 V”，但成本界 f(N)=max_{K≤N} 只在 |U|≤N−1 时覆盖；(1,2),N=2 是现成反例。要么把成本界改为 max_{K≤max(N,|U|+1)} 或分情况，要么限制 Extract_N 的成本主张域。
2. §2.1(L4) 的 (3/2)^k 是单次尺寸约化界，不是含 Lovász 交换的全程界；需补交换后 μ 放大界，或直接改用 d_j 分母界给过程位长。
