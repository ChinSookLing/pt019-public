# Qwen answer — PT-019 TF-N | R35 A02 C16R cost bound, non-author review (A02 PROOF draft)

Chat URL: https://chat.qwen.ai/c/8ffefc31-ac06-4069-b26f-a7a514c2fe91
Chat title (auto): "C16R Cost Bound Review"
Model: Qwen3.7-Plus, mode = Thinking, Web search OFF. Signed in as [redacted].
Attachments sent (5): PT019-R35-A02.md (16.9 KB), c16r.py.txt (16.0 KB), sel35.py.txt (2.7 KB), r35.out.txt (7.8 KB), c16l-old.py.txt (7.8 KB)
Answer status: complete ("Thinking completed", Copy/Regenerate controls shown).

## Verdict summary
1. 对 (correct) — §1.3 vertex lemma, incl. lo=hi case
2. 对 (correct) — §1.3 degeneration step (unimodular W), no points lost / no points added
3. 对 (correct) — §1.4 exchange termination ⇒ P′ ⊆ c+(2k+3)(S−c)
4. 对 (correct) — §1.4 regular-simplex geometry, Babai/LLL bounds, B_k table values all match
5. 对 (correct) — §1.5 N(k) recursion and N₅, N₆; bound independent of digit length L
6. 对 (correct) — §1.6 digit/bit cost, no hidden exponential growth
7. 对 (correct) — applicability to arbitrary input; A00 challenge family not affected by old C16L lower bound
8. 无 (none) — no failed equality, counterexample, or necessary patch; c16r.py matches the main text
OVERALL: TEST

## Full verbatim answer (as rendered on the page)

以下逐题审读，全部基于所附五份文件手算/对照，未跑程序。

---

## 1. 顶点引理 — **对**

P′ = {x ∈ ℝ^k : lo ≤ o + Bx ≤ hi} 是 2K 条不等式定义的有界多胞形。任一顶点必有 k 条线性无关的活跃约束；每条活跃约束形如 (o+Bx)[r]=lo[r] 或 =hi[r]，且**同一坐标 r 至多贡献一条独立约束**（lo[r]≠hi[r] 时 lo、hi 不能同时活跃；lo[r]=hi[r] 时两者是同一方程，只算一条）。故 k 条独立活跃约束必来自 k 个**相异**坐标。

枚举遍历 C(K,k)·2^k 种"选 k 个坐标 + 每坐标选 lo/hi"，对每种解 k×k 系统并回代 2K 条约束检验，恰巧覆盖所有的顶点。lo=hi 时两种选边给出同一方程，解相同，`set` 自动去重，无误。代码 `vertices` 中 `inverse(AS) is None` 跳过奇异子矩阵、`out.add(x)` 去重，均与论证一致。

---

## 2. 退化步 — **对**

顶点仿射秩 < k 时，P′ 含于超平面 {a·x = β}（a 为差空间的本原法向量，β = a·v₀ 对所有顶点同值）。P′ 中所有格点必满足 a·x = β：

- β ∉ ℤ：显然无格点。
- β ∈ ℤ：`unimod_first(a)` 给出幺模 W 使 aᵀW = (1,0,…,0)。令 y = W⁻¹x，则 a·x = y₁。子格 {x ∈ ℤ^k : a·x = β} 与 {y ∈ ℤ^k : y₁ = β} 一一对应，后者同构于 ℤ^{k−1}。

代码中 `o2 = amb(o, B, β·w₀)`、`B2 = [amb(0, B, w_j)]_{j=1..k−1}` 正是把环境格限制到该超平面。**不丢点**（P′ 中格点全在此超平面）、**不增点**（递归仍检盒约束）。正确。

---

## 3. 交换停止 ⇒ P′ ⊆ c+(2k+3)(S−c) — **对**

停止时对所有顶点 p 与所有 i 有 |λ_i(p)| ≤ 2，故 λ_i(p) ≥ −2。λ_i 是仿射函数，P′ 是顶点的凸包，故对任意 x ∈ P′，λ_i(x) 是 λ_i(p) 的凸组合，仍 ≥ −2。

点 x 落在 c + ρ(S−c) 内 ⟺ 对所有 i 有 λ_i(x) ≥ (1−ρ)/(k+1)。取 ρ = 2k+3，右端 = (1−2k−3)/(k+1) = −2。故 λ_i(x) ≥ −2 对所有 i 成立 ⟹ x ∈ c+(2k+3)(S−c)。推导无误。

---

## 4. 正则单纯形几何与 B_k 表 — **对**

边长 1 的正则单纯形（Q-度量下）：
- 外接球半径 R_c = √(k/(2(k+1)))，内切球半径 r = 1/√(2k(k+1))，比 R_c/r = k。✓
- Babai 误差 ≤ ½√Σ‖b*_i‖²_Q。δ=3/4 时 ‖b*_i‖² ≤ 2‖b*_{i+1}‖²，故 Σ ≤ (2^k−1)‖b*_k‖²。✓
- 若 ‖b*_k‖ ≤ 2r/√(2^k−1)，则 Babai 距离 ≤ ½·√(2^k−1)·‖b*_k‖ ≤ r，落入 S 的内切球 ⊆ S ⊆ P′，早已返回。故进入分层者必有 ‖b*_k‖ > 2r/√(2^k−1)。✓
- 末坐标跨度 ≤ diam_Q(P′)/‖b*_k‖ < 2(2k+3)R_c / (2r/√(2^k−1)) = (2k+3)·k·√(2^k−1)。整数层数 ≤ ⌊…⌋+1 = B_k。✓

手算 B_k 表：

| k | (2k+3)k√(2^k−1) | ⌊·⌋+1 |
|---|---|---|
| 2 | 14√3 ≈ 24.249 | **25** |
| 3 | 27√7 ≈ 71.435 | **72** |
| 4 | 44√15 ≈ 170.41 | **171** |
| 5 | 65√31 ≈ 361.90 | **362** |
| 6 | 90√63 ≈ 714.35 | **715** |

全部吻合。
---

## 5. 节点上界 N_k 及 N₅、N₆ — **对**

递推 N(0)=N(1)=1，N(k) ≤ 1 + B_k·N(k−1)：

- N(2) = 1 + 25 = 26
- N(3) = 1 + 72·26 = 1873
- N(4) = 1 + 171·1873 = 320 284
- N(5) = 1 + 362·320 284 = **115 942 809** ✓
- N(6) = 1 + 715·115 942 809 = **82 899 108 436** ✓

每层分支 ≤ B_k（只依 k），深度 ≤ K，退化步只生 1 子节点。故 N_K 只依维数，**与数位 L 无关**。代码 `solve_row` 中 `assert used <= Nk(m+1)` 亦落实此断言。

---

## 6. 数位与位成本，无隐藏指数增长 — **对**

逐层跟踪最大数位 β_k：

- 顶点（Cramer）：γ_k = k(β_k + log k) + L′ + 1 = O_k(β_k + L′)。
- 单纯形 E、E⁻¹、Q 的 Gram：O(k·γ_k) = O_k(β_k + L′)。
- 交换次数：vol 每次 ≥ 翻倍，vol(P′)/vol(S₀) 的对数 = O(k·γ_k)，故交换 O_k(γ_k) 次。
- LLL（Gram 输入，R34 已裁标准性质）：换位 O(k²·σ)、中间数位 O(kσ)、输出变换 W 数位 O(kσ)，其中 σ = O(k·γ_k) = O_k(β_k + L′)。
- 子节点基 = W 组合父基再欧氏 LLL：β_{k−1} ≤ β_k + O(kσ) + k = O_k(β_k + L′)。
- 偏移经欧氏 Babai 拉回盒心：数位 ≤ max(L′, β_k) + k = O_k(β_k + L′)。

每层 β 的增量是 O_k(L′) 的加法项，深度 ≤ K，故 β_0 = O_K(L′)，无指数叠加。每节点主成本为 LLL：O(k²·σ) 次换位 × O((kσ)²) 位/次 = O_K((1+L)³)。整题 ≤ m·N_K·O_K((1+L)³)。

---

## 7. 适用域与 A00 挑战族 — **对**

- 成本界 N_K、B_k、O_K((1+L)³) 的推导未对输入做任何特殊假设（只要求 n≥2、U 为正整数），故对任意输入成立。默认组合（C24c 在前）与关快层模式共用同一界，因为快试点只省时、不入证明最坏情况。
- A00 族 r = 1024+60z 的下界 2⌊r/30⌋−1 是针对旧 C16L 的整盒投影分层策略。C16R 改为"真切片重取整 + 单纯形度量"，算法本质不同，该下界不适用。r35.out 中 z = 0, 1, 10, …, 2²⁰⁰ 一律 1 节点（Q-Babai 首试即中），与论证一致。

---

## 8. 失效等式 / 反例 / 必要修补 — **无**

逐项对照 `c16r.py` 与主文 §1.2：

- 快试点开关 `QUICK=True`、欧氏 LLL+Babai、盒内即返：一致。
- `vertices`：C(K,k)·2^k 候选、`inverse` 判奇异、全约束检验、`set` 去重：一致。
- `simplex_round`：贪心取仿射无关顶点 → 交换至所有 |λ_i| ≤ 2 → 返 (S, Einv) 或 None：一致。
- 退化步：`nullvec` 取法向量、`primitive_int` 本原化、`beta.denominator != 1` 判空、`unimod_first` 幺模补全、`o2 = amb(o, B, β·w₀)`、`B2` 取后 k−1 列：一致。
- 满维分层：Q-内积 `ip(u,v) = (nu·nv + Σnu·Σnv)/2`（即 G=(I+J)/2）、`lll_ip`、`babai`、`Bn` 环境基、`order` 自中心向外、子偏移欧氏 Babai 拉回：一致。
- `solve_row` 中 `assert used <= Nk(m+1)`、`Bk` 用 `isqrt` 精确整数平方根：一致。

未发现失效等式、反例或者主文/代码不符之处。次要观察：主文列表只到 k=6（对应 d=6 入口的 K=6），然而公式和代码对任意 k 均适用（K=7 时 B₇=1342、N₇≈1.11×10¹⁴），不构成缺口。

---

## 总体判定

**TEST**

八条推导逐条手算复核均成立；代码与主文完全一致；成本界只依维数、对任意输入成立；A00 挑战族确实不受旧 C16L 下界影响。PROOF 裁定权属 A00，本审读作为非作者复核，给出 TEST。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
