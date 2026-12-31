GLM · 靛藍

**1. 左滑论证纸面重建（不计分）**：设 q_m = ⌊a·m/D⌋，行 m 的安全闭弧为 [(q_mN+1)/(Nm), ((q_m+1)N−1)/(Nm)]，由 fwd 知 a/D 落在其内。取 m0 使左边界 c(m0)/(N·m0) 最大（c(m)=q_mN+1），则对每行 m：左边界(m) ≤ t₀ := c(m0)/(N m0) ≤ a/D ≤ 右边界。t₀ ≤ a/D 来自行 m0 的 fwd 下界；a/D ≤ 右边界 来自行 m 的 fwd 上界。故 t₀ 在每行同一闭弧内，bwd 给出 rc，且 t₀ 恰为候选 (kN+1)/(N m0)。与 Lean 中 slide 的结构逐点对应。

**2. fwd — TEST**。下界：hmin1 给 D ≤ N·r，配合 a·x = D·q + r 展开即 (qN+1)D ≤ N·(a·x)；上界：hmin2 给 D ≤ N(D−r)，即 N·r ≤ ND−D，配合 a·x 展开即 N(a·x) ≤ ((q+1)N−1)D。subst 后全部项经 AC 正规化（nrm）成为同底单项式，omega 可闭合。无缺口。

**3. bwd — TEST**。关键步骤 q = q₀（q₀ = (a·x)/D）：由 SafeQ 下界加 r < D 得 N·D·q < N·D·(q₀+1)，上界加 r ≥ 0 得 N·D·q₀ < N·D·(q+1)，两次用 N·D > 0 约去（lt_of_mul_lt_mul_left，hND 已证），夹逼得等式。随后 min 两分支：左支由下界式消去 q₀ND 项得 D ≤ N·r；右支由上界式得 N·r ≤ ND−D 即 D ≤ N(D−r)。h2、h3（r 的 Euclidean 界）使用正确。无缺口。

**4. neg / rc_neg / rc_abs — TEST**。neg：SafeQ(−x, −q−1) 的下界 −N(ax) ≤ (−qN−1)D ⟺ (qN+1)D ≤ N(ax)，上界 ⟺ N(ax) ≤ (qN+N−1)D，恰为原 SafeQ 两式，nrm+omega 足够。rc_abs：正向 case rfl；负向 case 经 rc_neg（作用于 −x 再 −(−x)=x），两方向对称完整。natAbs_neg / natAbs_ofNat 处理正确。

**5. exists_max — TEST**。结构递归三分支正确：singleton 用 tot a a（自反）；cons 分支比较头部与尾最大元，两情形分别用 h 或 tr∘hmax，List.mem_cons 拆分无误。

**6. slide — TEST**。le 是 c(m)/E(m) 的交叉相乘序（E>0 保序）。tr 的证明：两次乘以非负 E 再于中间项衔接，最后用 hE y > 0 约去 E(y)，代换 e1–e3 经 ac_rfl 验证正确。上界链：A := c(m0)·D ≤ a·(N·m0)（即 t₀ ≤ a/D）乘 N·m；U := N(a·m) ≤ ((q+1)N−1)·D 乘 N·m0；两式在 a·m·N²·m0 处衔接（e2 逐项核对成立），得 key 后用 D > 0 约去。下界直接用 hmax（交叉相乘形式）。hcE 用 a < D 乘 N·m0 > 0 再约 D，正确。hc0、hq0 的非负性由 ha、hpos、hD 保证。无缺口。

**7. endpoint — TEST**。(i) k = ⌊(a|x₀|)/D⌋：hq0 由分子非负、D>0 保证，Int.toNat_of_nonneg 给出 hk；(ii) k ≤ |x₀|：由 hcE 除以 N>0，Nat 版用 mul_le_mul_left 反证，正确；(iii) 候选成员性：range 上界 k < m+1、flatMap 首元素 Or.inl rfl、filter 两条件（0 < kN+1 由 omega；kN+1 < N|x₀| 由 hcE 的 exact_mod_cast）；(iv) 行验收：hall 经 rc_abs.mpr 从 |x| 传回 x，push_cast 后与 rowOK 展开式逐项对齐；hE0 由 x₀ ≠ 0 保证。Nat/Int 转换全部有据。无缺口。

**8. rowCands_length — TEST**。length_filter_le + len_fm（每 k 恰两个）+ range 长度 m+1，得 2(|x|+1)。

**9. 末项：F_total_of_WHY 的化归是否完全 — TEST**。是：F 由结构递归定义（停机是定义性质，非额外假设）；F_sound 无条件（自验收不依赖 WHY）；F_total_of_WHY 仅以 TFN_Exists 为唯一具名前提，经已证 endpoint 与 firstOK_complete、F_sound 合成。隐藏假设逐项核查：
- 负速度：由 rc_abs 与 natAbs 候选完整处理，无缺口。
- 取等：fwd/bwd/SafeQ 全程用 ≤ 与闭区间，端点本身即候选，取等合法性保留。
- a<D：acceptB 与 Accept 均强制；slide 的 hcE 需要它，来源明确。
- N≥2：证明只用到 N>0（更强的规格前提无害）。
- 空表：由冻结规格的 hlen（配合 hN）排除，endpoint 内 hne 从规格导出，非未声明假设。
- 小注（非 GAP）：firstOK_complete 不保证返回元属于候选表，但 F_sound 使其不影响结论。

D12a 未声称，与档头预算注释一致。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账