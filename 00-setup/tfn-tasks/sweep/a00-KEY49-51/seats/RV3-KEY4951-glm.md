GLM · 靛藍

以下为三处源码层逐条核对。编译态以 A03/A08 双编 clean 为据，本人仅作纸面核验，不计重建分。

## 一、A00K49.lean（KEY-49）

先记 L = max a.w (2a.s−b.w)、R = min b.w (2b.s−a.w)。核心恒等式：Reach a b t 的可行 x 需同时满足 x ∈ [a.s,b.s] 且 x ∈ [(a.w+t)/2,(b.w+t)/2]，其整数充要条件恰为 L ≤ t ≤ R（t ≥ 2a.s−b.w ⟺ a.s ≤ (b.w+t)/2；t ≤ 2b.s−a.w ⟺ (a.w+t)/2 ≤ b.s）。逐条：

1. `centre_all` — **TEST**。取 x = Clip a b c，2c = a.w+b.w。下界 a.w ≤ 2x−t：若 min c b.s = c 则 2c−t = a.w+b.w−t ≥ a.w（用 t ≤ b.w）；若 Clip = a.s 则用 t ≤ R ≤ 2b.s−a.w 配合 a.s ≤ b.s 得 2a.s−t ≥ a.w。上界对称：Clip ≤ a.s 分支用 t ≥ L ≥ 2a.s−b.w；Clip ≤ c 分支用 t ≥ a.w。全部线性，max/min 由 omega 自动分拆。
2. `reach_iff` — **TEST**。正向由 a.s ≤ x 与 2x−t ≤ b.w 得 t ≥ 2a.s−b.w，由 x ≤ b.s 与 a.w ≤ 2x−t 得 t ≤ 2b.s−a.w；反向Witness即 centre_all。
3. `contains_strong` — **TEST**。a.w ≤ a.s、a.s ≤ b.w 给 L ≤ a.s；对称给 b.s ≤ R。
4. `no_two_cuts` — **TEST**。若 L ≠ a.w 则 2a.s > a.w+b.w，由 b.s ≥ a.s 得 2b.s ≥ a.w+b.w，故 R = b.w。
5. `trapped_iff` — **TEST**。正向经 reach_iff；反向对 t = L、t = R 使用 h，需 L ≤ R（已单独给出，由 Well 经 omega 成立）。
6. `one_window` — **TEST**。R < hi 不成立时 hi 为 Reach 点，取 cover 的 j：j ≤ 0 与 r : hi < hi+j·step 矛盾（step > 0 由 lo < L < hi 与 sep 保证）；j ≥ 1 时 l 给 lo+step < hi，与 sep : hi−lo ≤ step 矛盾。注意 cover 假设本身是结论的平移形式，实用时须另行供给，此处作为引理模式无误。
7. `get_max` — **TEST**。标准表归纳，cons 分支比较头与尾最大值，成员性传递正确。
8. `make_envelope` — **TEST**。l = ⟨max w, max s⟩、r = ⟨min w, min s⟩（以 max(−w) 实现最小化）；六个存在性分支均由 rfl闭合（投影定义性归约）；B 侧不等式经取负后 omega。
9. `envelope_well` — **TEST**。l.w ≤ l.s 用「w-最大元」的 wl；r.s ≤ r.w 用「w-最小元 b」（r.s ≤ b.s ≤ b.w = r.w），析取顺序正确。
10. `monotone` — **TEST**。l.w ≥ a.w、2l.s−r.w ≥ 2a.s−b.w 给 L l r ≥ L a b；对称给 R l r ≤ R a b。
11. `two_rows` — **TEST**。正向三分支：关键在 ¬(lo<l.w) 分支——此时由 lo < L l r 强制 L = 2l.s−r.w 且 2l.s > r.w+l.w，配合 Well 得 2r.s−l.w > r.w，故 R l r = r.w，于是 r.w < hi 自动成立；选 p（p.s=l.s）与 b（b.w=r.w）即 lo < 2l.s−b.w 与 R p b ≤ b.w = r.w < hi，无遗漏情形。反向经 monotone。
12. `trap_width` — **TEST**。m、n 给 L ≤ a.s−z 与 b.s+z ≤ R，三条结论均线性推出。

**计数差异提示**：文件实含 **12** 条定理（`trap_width` 为第 12 条），RV2 所记「11 条」与此不符；若 KEY-49 卡只列 11 条，请 A03 确认 `trap_width` 是否为后补条目。

## 二、A00K50.lean（KEY-50 缺件补核）

前半（`consecutive` 至 `raw_exit`）与 K51 重复部分同核，均 **TEST**：`expand` 恒等式已手工验证（(2−k)·second k = −third k、−2ak(2−k) = 2a·k(k−2) = 2a(second k − k)）；`cancellation` 在 balanced 下 a(a+1) 项归零正确；`weighted_exit`/`raw_exit` 反证结构无缺口（mass ≥ 0 保证 total_mono 方向）。

尾部三条：

1. `count_law` — **TEST**。n·(2·unit) = 2·(n·unit) = 2·period，纯重排。
2. `dual_moments` — **TEST**（数值已手工全验）：
   - u+v+w+z = 624677+1291640+118455+67328 = 2102100 ✓
   - u+2v+5w+6z = 624677+2583280+592275+403968 = 4204200 = 2·2102100 ✓
   - v+10w+15z = 1291640+1184550+1009920 = 3486110 = 10·348611 ✓
   - 10w+20z = 1184550+1346560 = 2531110 = 10·253111 ✓
   - u·14014 = 8754223478 < 4171·2102100 = 8767859100 ✓
   `by decide` 为内核核验，非 native_decide，合规。
3. `dual_cap` — **TEST**。系数 624677、1291640、118455、67328 均为正，p1 ≤ scale 给首项 ≤ 624677·scale，其余三项 ≤ 0；omega 线性可证。

**备注**：`dual_moments`/`dual_cap` 是纯数值障碍引理，其与 TF 主线的接合（这组矩障碍如何截断某类构造）不在此文件内；若 KEY-50 卡声称更多，属卡层而非源码层缺口。

## 三、A00K51.lean（KEY-51 · strict_gap 源码层）

### strict_gap（主审项）— **TEST（条件式）**

设 l : 100000·low < 19877·90·D，c : 20669·3·D < 100000·cap，hd : 0 < D。

- **第一结论 low < 30·cap**：c 两边乘 30 得 20669·90·D < 100000·(30·cap)；由 hd 得 19877·90·D < 20669·90·D（差 792·90·D > 0）。链合：100000·low < 19877·90·D < 20669·90·D < 100000·30·cap ✓。
- **第二结论 792·(90·D) < 100000·(30·cap−low)**：30·c 与 l 相加：100000·30·cap − 100000·low > (20669−19877)·90·D = 792·90·D ✓。关键常数关系 **792 = 20669 − 19877** 已验算成立，且两个不等号均为严格，故保持严格。
- 全程对原子 low、cap、D 线性，`omega` 足够，无未证引理。

**必须标出的边界**：strict_gap 的两个前提 l、c（即 a=10、r=2 实例化下 100000·low < 19877·90·D 与 20669·3·D < 100000·cap）**不在本文件内证明**。源码层该定理成立；若 KEY-51 卡把 strict_gap 当作无条件结论使用，则前提的成立性仍是 **GAP**（缺在「数值实例化 → l、c 两前提」这一步，需另有件支撑）。

### 其余新增条目（与 K50 重复部分不再列）

- `gain_le` — **TEST**。a+2 ≤ h ≤ k 时各因子非负且分量单调：(h−2)(h−a)(h−a−1) ≤ (k−2)(k−a)(k−a−1) = −P a k，故 P + Hcredit ≤ 0；else 分支归 nonpositive。四个 mul_le_mul 的非负侧条件（0 ≤ h−a−1、0 ≤ k−a、0 ≤ h−2）均由 h ≥ a+2 ≥ 4 保证。
- `boosted_point` — **TEST**。k ≥ 2 走 gain_le；k ≤ 1 时 ¬witness 逼 k=1、charge ≥ 1，且 h ≤ 1 < a+2 使 Hcredit = 0，归 raw_point。
- `adjusted` — **TEST**。恒等式已手工验证：与 expand 直和的差 = −2a(first−2·len) + (a(a+3)−a(a+1))(2·len−first) = 0，用 a(a+3)−a(a+1) = 2a。
- `boosted_exit` — **TEST**。与 weighted_exit 同构，strict 式含 a(a+3)(2·len−first) 修正项，反证闭合。
- `one_charge` — **TEST**。平凡。
- `exact_three` — **TEST**。k=0: 2·12=24；k=1: 1·6=6；k∈{2,3,4}: 0；k≥5: (2−k+k−2)·(k−3)(k−4) = 0。全部手验。
- `tail_exact` — **TEST**。h < k 时若 k ≥ 5，则 4M ≤ 5n ≤ nk < 4M 矛盾（e : n·5 ≤ n·k 经 mul_comm 改写后交 omega，方向正确），故 k < 5、Hcredit 归零，用 exact_three。
- `small_denoms` / `at_three` / `progression_half` — **TEST**（decide，内核核验）。抽验一致：如 17 | 2550、29 | 841、31 | 961、43 | 2752、46 | 2622、40 | 2520；(3·2106) mod 49 = 46 落在 [3,46] 边界内侧；stress 长度 16+6 = 22。
- `positive_denom` — **TEST**。denom r = (r+1)·r 即 consecutive (r+1)。
- `fine_expansion` — **TEST**。展开两边均为 y² − (2r+1)y + r² + r。
- `fine_point` — **TEST**。k=1 分支：fine = charge·r(r+1) = charge·denom，再用 denom ≥ 0 放缩；k ≠ 1 分支：¬witness 逼 k ≥ 2，gain_le 给左边 ≤ 0，右边 price·charge·z(z−1) ≥ 0（z = k−1−r，consecutive）。
- `fine_exit` — **TEST**。denom ≥ 0 下 total_mono + total_scale + adjusted，与 boosted_exit 同构。

## 汇总

| 文件 | 条目 | 裁记 |
|---|---|---|
| A00K49 | 全部 12 条 | TEST（注意：12 条 ≠ 卡记 11 条） |
| A00K50 | `count_law`、`dual_moments`、`dual_cap` | TEST（数值全验） |
| A00K51 | `strict_gap` | TEST（条件式）；前提 l、c 的成立性不在本文件，接卡处 **GAP** |

无 COUNTEREXAMPLE。`two_rows` 的 ¬(lo<l.w) 分支与 `strict_gap` 的 792 常数关系是本次重点复核处，均已逐步验通。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账