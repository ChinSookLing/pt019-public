# PT019 · R36-A02 非作者审读卡（A03 Hesper）— Qwen 作答（新聊天）

Chat URL: https://chat.qwen.ai/c/16177075-f076-45e9-ae1b-eed1e648d94a
Settings: New chat · 模型 Qwen3.7-Plus · Thinking 模式 · Web search 未启用（关网）
Attachments uploaded: R36-A02.md (15.4 KB), extract36.py.txt (3.5 KB), c16n.py.txt (18.7 KB), bounds36.py.txt (6.3 KB)
Source: tab.text() of the completed answer + message-level Copy (clipboard). Zero-width layout characters inserted by the page's inline-math rendering have been removed; visible text is verbatim.

---

附件范围：R36-A02.md 全文、extract36.py.txt 全文、c16n.py.txt 全文、bounds36.py.txt 全文。逐项手算推导如下。

## 1. 定理 1 与维数 K 无关性

**对。** 实际读到：c16n.py 的 `vertices()` 用 `combinations(range(K), k)` 枚举 k 个环境坐标，`simplex_round()` 只依赖 k，`Bk(k)` 与 `Nk(k)` 对任意 k 定义，递推到 k=1、k=0 终止。md §1 列出的四个依赖（真切片顶点枚举的秩论证、退化步幺模参数化、分层顶点极值覆盖、秩归纳）均不含 K 的硬编码上界。代码中无任何 `if K <= 6` 类分支。

**TEST**：R2 实测 N=9、10 与 256/512 位输入全部 HIT（md R4），已跨 K=6。

## 2. C16N 的教科书式 LLL 与 R35 分支界

**对。** 实际读到 c16n.py `lll_ip`：

```python
while i < k:
    for j in range(i - 1, -1, -1): red(i, j)   # 先对全部 j<i 尺寸约化
    if Bn[i] < (delta - mu[i][i-1]**2) * Bn[i-1]:  # 再 Lovász 判别
```

- 尺寸约化后 `|μ_{ij}| ≤ 1/2` 对所有 j<i 成立（`red` 中 `q = round(μ)` 保证）。
- Lovász 条件 δ=3/4 给出 `‖b*_{i-1}‖² ≤ 2‖b*_i‖²`（标准推导：换位后新 `‖b*_{i-1}‖² = C + μ²B < δB`，新 `‖b*_i‖² = BC/(C+μ²B) ≥ C/δ ≥ C/(3/4)`，重索引即得）。
- 分支界 B_k 依赖 `simplex_round` 产出 S ⊆ P' ⊆ c+(2k+3)(S-c)，这仅由重心坐标 ≥ −2 保证，与 LLL 变体无关。

**TEST**：md R2 的 160,693 次计量中 Q-LLL 换位数、坐标位长均满足 §2.1 上界。

## 3. §2.1 (L1)–(L4) 手算核验

**(L2) 正交长不增：对。** 换位时新 `‖b*_{i-1}‖² = C + μ²B < δB ≤ B`（δ=3/4），新 `‖b*_i‖² = BC/(C+μ²B) ≤ BC/C = B`。故 `‖b*_j‖² ≤ B₀` 恒成立。

**(L3) λ_min 下界：对。** 由正交分解 `‖b_i‖² = ‖b*_i‖² + Σ_{j<i} μ²_{ij}‖b*_j‖² ≤ B₀ + (i-1)·(1/4)·B₀ = (1+(i-1)/4)B₀ ≤ kB₀`。故 `λ_max ≤ kB₀`，`det G ≥ 1`（整正定），`λ_min ≥ det G / λ_max^{k-1} ≥ (kB₀)^{-(k-1)}`。整系数坐标界 `|w_r|² ≤ (kB₀)^k` 由 `‖w‖² ≤ λ_max · ‖c‖²` 与 Cramer 界得出。

**(L4) (3/2)^k 增长：对。** 初始 `|μ_{ij}| ≤ ‖b_i‖/‖b*_j‖ ≤ √(kB₀)·√(d_{j-1}) ≤ √k·B₀^{k/2}`。每次约化 `μ_{il} ← μ_{il} - q·μ_{jl}`，`|q| ≤ |μ_{ij}|+1/2 ≤ max|μ|+1/2`，故 `max|μ|` 至多变为 `(3/2)max|μ| + 1/4`。k 步后 `|μ| ≤ (3/2)^k(√k·B₀^{k/2}+1)`。

**μ 分母 ≤ B₀^k：对。** `d_j·μ_{ij}` 为整数（Gram-Schmidt 标准性质），`d_j = Π_{l≤j} ‖b*_l‖² ≤ B₀^j ≤ B₀^k`，故分母 ≤ B₀^k。

## 4. §2.2 表核验

**顶点位长 γ：对。** Cramer 法则解 k×k 系统，Hadamard 界 `|det| ≤ (√k·2^M)^k = k^{k/2}·2^{kM}`，故 `γ ≤ kM + ⌈(k lg k)/2⌉ + 2`。

**单纯形交换次数 3kγ+k+lg(k!)：对。** `vol P' ≤ 2^{k(γ+1)}`（盒界），`vol S₀ ≥ 2^{-2kγ}/k!`（顶点坐标分母 ≤ 2^{2γ}，行列式 ≥ 1/2^{2kγ}）。每次交换体积至少翻倍，故交换数 `≤ lg(vol P'/vol S₀) ≤ k(γ+1) + 2kγ + lg(k!) = 3kγ + k + lg(k!)`。

**退化步 α：对。** `α = k(2(k+1)γ+1) + ⌈(k lg k)/2⌉ + 1` 是保守界（含高斯消去增长）。`unimod_first` 每次列合并增长 ≤ 2^{α+1}，k-1 步后位长 ≤ (k-1)(α+1)。

**递推 b_{k-1} 为 H 的线性式：对。** 表中所有子节点位长（β₁、β₂、退化子节点）均为 `b + (仅依 K,k 的项)`。故 `b_k = H + Σ(仅依 K,k 的项)`，是 H 的仿射式。bounds36.py 的 `Lin` 类显式维护此结构。

## 5. §2.3 成本换算与 f(N)

**单次运算 30(2Z+2)²：对（保守）。** 乘法 `(Z+1)²`，长除 `(Z+1)²`，gcd 商位长和 `≤ 2Z+2`，每步 `≤ (2Z+2)(1+商位长)`，合计 `≤ 6(Z+1)² + 4(Z+1)² = 10(Z+1)² ≤ 30(2Z+2)² = 120(Z+1)²`。

**H ≤ (1+L)(lg N+1)：对。** H = L + lg N + 1 ≤ (1+L)(lg N+1)（展开右边 = L lg N + L + lg N + 1 ≥ L + lg N + 1）。

**k(N)=3：对。** 每节点成本 ≤ 30·ops_k·(2Z_k+2)²，ops_k 与 Z_k 均为 H 的线性式，故成本为 H 的三次式。代入 H ≤ (1+L)(lg N+1) 得 (1+L)³ · (仅依 N 的因子)。

**f(N) 含 D3 验收与 D2 gcd：对。** md 显式写出 f(N) = max_K [(K-1)·N_K·max_k 30·ôps_k·(2Ẑ_k+2)² + 两次 D3 验收 + D2 的 gcd]。bounds36.py `f_of_N` 中 `extra = 2*K*cop(F(lg(N)+2)) + m*cop(F(2))` 对应此项。

## 6. §3 完整输入与 DEFS D1–D3 一致性

**对。** 实际读到 extract36.py：

- 负号：`abs(v)` 取绝对值（D2：`‖vt‖ = ‖|v|t‖`）。
- 重复：`set()` 去重（D2：重复行不改变安全性）。
- 公因数：c16n.decide 内除 `g = gcd(U0)`，返回时 `t = F(a,D)/g` 搬回（D2 等价）。
- 等号：盒为闭盒 `lo ≤ x ≤ hi`，D3 验收 `min(M) ≥ 0` 允许等号。
- N=2：代码 `N ≥ 2` 检查通过，`K = m+1 ≤ N` 成立。
- 列长 ≠ N-1：代码用传入的 N，不强制 `N = len(V)+1`；md 明确"不宣称属于 Ω_N（D1）"。

**TEST**：md §3 表格所列 6 类情形均有 r36.out 实例。

## 7. §4 FirstValid_N 保证

**对。** 实际读到 extract36.py `first_valid`：

- 失手路径成本计入：所有规则依序执行，log 记录每次尝试（MISS / HIT / BAD-CERT）。
- BAD-CERT 继续：`if 0 < a < D and min(M) >= 0` 失败则 `log.append((name, 'BAD-CERT'))` 并 continue。
- 保证只依表末项：循环结束后必调用 extract(V, N)，由定理 1 保证 ExistsSafe_N(V) ⇒ HIT。

**TEST**：md R3 八人魔方 400 例随机全部 HIT，来源分布 C01:318, C28:81, Extract_8:1，验证表末兜底。

## 8. §5 缺口声明准确性

**基本准确，有一处渐近记号小误。**

- D12b OPEN：对。`B_k = ⌊(2k+3)k√(2^k-1)⌋+1 = Θ(k²·2^{k/2})`（md 写 Θ(k·2^{k/2}) 略去一个 k 因子，但不影响结论）。`lg N_N ≈ Σ_{k=2}^N lg B_k ≈ Σ (k/2 + 2 lg k) = Θ(N²)`，故 `N_N = 2^{Θ(N²)}`，f(N) 非 N 的多项式。
- E 仍唯一缺口：对。定理 1 是条件式 ExistsSafe_N(V) ⇒ Extract_N(V) = HIT，存在性 E 由独立线路负责，本件不涉。
- 常数极大声明：对。md 明确 f(N) 与 3(N-1)N_N 为保守显式上界，实测远小（R35 单次最多 27 节点，R4 为 1；R2 比值多 ≤ 2%）。

**GAP**：B_k 的渐近记号 Θ(k·2^{k/2}) 应为 Θ(k²·2^{k/2})，但 N_N = 2^{Θ(N²)} 的结论不受影响。

## 总结（页面表格）

| 项 | 判定 | 备注 |
|---|---|---|
| 1. 维数无关 | 对 | 代码与证明均无 K 硬编码 |
| 2. LLL 与分支界 | 对 | 教科书式 LLL 满足标准性质，B_k 不依赖 LLL 变体 |
| 3. (L1)–(L4) | 对 | 手算核验全部通过 |
| 4. §2.2 表 | 对 | 顶点位长、交换次数、退化步、递推均正确 |
| 5. §2.3 成本 | 对 | k(N)=3 成立，f(N) 含 D3/D2 |
| 6. §3 完整输入 | 对 | 与 D1–D3 一致 |
| 7. §4 FirstValid_N | 对 | 失手计入、BAD-CERT 继续、表末保证 |
| 8. §5 缺口 | 对（小误） | B_k 渐近记号略去 k 因子，结论不变 |

总体判定：PROOF草稿可送 A00 终审。B_k 渐近记号建议修正为 Θ(k²·2^{k/2})，其余无实质缺口。
