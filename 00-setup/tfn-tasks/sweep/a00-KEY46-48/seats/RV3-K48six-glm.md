GLM · 靛藍

第 1 项「非作者 Lean 重建」不计分：Six.lean 为 A00-R 重建件，编译重放属 A00-R 职责；以下全部为纸面逐条核对，不代为宣称编译结果。逐条如下。

**1. sign_priority — TEST**

核了三步：

- 假设互斥性：`Near` 两式相加得 `2*(a+b) ≥ 0`；`fail : ¬(L ≤ 2*(a+b))` 即 `2*(a+b) < L`，两者联立自动推出 `L > 0`。故命题无需另设 `0 < L` 前提，负 `L` 情形假设本身不可满足，无 GAP。
- 推导本体：设 `d = Fold L x - Fold L y`（omega 视作原子，未展开 `min`/`%`，原子在前提与结论中语法一致）。由 `h` 得 `d ≤ a+b`，由 `fail` 得 `2*(a+b) < L`，故 `2*d ≤ 2*(a+b) < L`；对称得 `-L < -2*(a+b) ≤ 2*d`。两式均严格，纯线性成立。
- 命题范围核对：结论只是双边严格差界 `|2*(Fold差)| < L`，命题中没有也不应读出方向选择或唯一性；此界不区分 `Fold L x` 大于或小于 `Fold L y`。符合「勿扩为方向唯一」的要求，无越界陈述。

**2. box_cover — TEST**

核了四步：

- 辅助引理 `size_subset`：cons 情形用 `nodup_cons.mp` 拆出 `b ∉ A`，子集转入 `B.erase b`（`mem_erase_of_ne`），`length_erase_of_mem` 配合 `length_pos_of_mem` 后 omega 收尾。归纳结构完整，另记 TEST。
- `Nodup`：`pairwise_map.mpr` + `imp_of_mem` + `pairwise_lt_range`，`inj` 的三个前提 `0 ≤ i`、`i < j`、`j < m` 由 range 成员经 omega 供给（含 `m.toNat` 与 `m` 的换算，`hm : 1 ≤ m` 保证非负），Nat→Int 强制提升在各调用点成立。
- 反证核心：若 `q` 缺席，`S.map g ⊆ (range 升格表).erase q`；`size_subset` 给出 `m.toNat ≤ m.toNat - 1`，与 `hm` 推出的 `m.toNat ≥ 1` 矛盾。
- 备注（非 GAP）：用了 `Classical.byContradiction`，`#print axioms` 应显示 `box_cover`、`prefix_hits`、`last_box` 带 `Classical.choice`；铁律只禁 `native_decide`，不违规。

**3. cell_range — TEST**

核了三步：

- `D > 0`：由 `D = m*H`、`1 ≤ m`、`0 < H` 经 `Int.mul_pos` 得出，取模非负前提齐备。
- 非负侧：`Int.emod_nonneg` + `Int.ediv_nonneg`，两个非负前提分别来自 `x % D ≥ 0` 与 `0 < H`。
- 上界侧：`ediv_lt_iff_lt_mul`（floor 除法下 `n/k < c ↔ n < c*k` 对任意 `n` 成立，仅需 `0 < k`），归约为 `x % D < D`，即 `emod_lt_of_pos`。边界核对：`x % D = 0` 给 `cell = 0`；`x % D = D - H` 给 `cell = m - 1`，严格上界 `< m` 恰好，无 off-by-one。此即「整数取模、整除分格」的格边界，闭合。

**4. distinct_cells — TEST**

核了四步：

- 辅助 `f`：`emod_add_ediv x H` 给 `x = x/H*H + x%H`，配 `0 ≤ x%H < H` 得 `x/H*H ≤ x < x/H*H + H`；`mul_comm` 方向正确。
- 关键代入：`p := a (j*t/D - i*t/D)`，即 `Away` 取 `k = j*t/D - i*t/D`。经 `sub_mul` 与两次 `mul_comm` 后，`r`、`s`（`emod_add_ediv (j*t) D`、`(i*t) D`）把 `j*t - D*(j*t/D)` 收为 `j*t%D`，`i` 侧同理；代数化简无误。此步对任意 `D`（含负值、零）成立，因推导全程未用 `x % D` 的范围，只用 `emod_add_ediv` 恒等式，故命题缺 `0 < D` 前提不构成 GAP。
- 矛盾闭合：`e` 使 `i*t%D` 与 `j*t%D` 落入同一半开格 `[L, L+H)`，故 `|j*t%D - i*t%D| < H` 严格双边；`p` 两分支分别要求 `≤ -H` 与 `≥ H`，各自与一侧严格界矛盾。两分支都处理了，无遗漏。
- 命题本身：只断言不同格，不含 `Away` 的存在性或构造性内容，范围恰当。

**5. prefix_hits — TEST**

核了三步：

- 归约匹配：`f := fun i => cell D H (i*t)`，`ran` 精确由 `cell_range hm hh e _` 提供（`x` 任意，无假设泄漏）。
- `inj` 归约：`box_cover` 要求 `0 ≤ i → i < j → j < m` 下不等；`Prefix` 的两个前提 `1 ≤ j-i`、`j-i < m` 由 omega 从 `i ≥ 0, i < j, j < m` 得出；`distinct_cells` 输出的不等号方向与 `inj` 目标逐字匹配。
- 结论形态：`∃ i ∈ [0, m)`，`cell D H (i*t) = q`，与 `box_cover` 实例化一致，无加强。

**6. last_box — TEST**

核了四步：

- 存在性取得：`prefix_hits` 应用于 `q = cell_range hm hh e (m*t)`，即第 `m` 个倍数自身所在的格号，合法性由 `cell_range` 保证（此处允许 `x = m*t` 超出 prefix 索引范围，`cell_range` 对任意 `x` 成立，无越界）。
- 迫使 `i = 0`：若 `i ≥ 1`，则 `1 ≤ m-i < m`，`a (m-i)` 给 `Away D H ((m-i)*t)`，`distinct_cells` 取 `j = m` 直接与 `f : cell (i*t) = cell (m*t)` 矛盾。索引换算 `j - i = m - i` 正确。
- 化简：`i = 0` 后 `0*t → 0%D → 0/H`，`f` 变为 `0 = (m*t%D)/H`，三次 rewrite 顺序无误。
- 收尾：`ediv_lt_iff_lt_mul` 的 `mp` 应用于 `(m*t%D)/H < 1`（由 `f` 经 omega 得），`one_mul` 后得 `m*t%D < H`。严格号核对：结论是 `< H` 而非 `≤ H`，即第 `m` 个倍数严格落在首格半开区间 `[0, H)` 内，边界含 `0`、不含 `H`，与整格分割的边界约定一致，无 off-by-one。

**总结**：六条命题纸面全部 TEST，无 GAP、无 COUNTEREXAMPLE。两条备注供 A00-R 重放时对照： box_cover/prefix_hits/last_box 的公理依赖含 `Classical.choice`（合规）； 若干收尾依赖 omega 对双变量乘积与 `%`/`/` 混合项的原子化，前提与目标中相关项经 rewrite 后语法一致，纸面无碍，编译层由 A00-R 重放确认。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账