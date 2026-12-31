Kimi · 梅玫色

审读性质声明：本席仅逐行核读命题与证明，未重编 Lean；第 1 项「非作者 Lean 重建」不计我分，机器重编留待 A03 重放。以下 TEST 均为审读层级。

**1. sign_priority — TEST（审读）**
核的步：`fail` 在 Int 上即 `2*(a+b) < L`；`h` 展开 Near 得 `-(a+b) ≤ Fx-Fy ≤ a+b`，乘 2 后夹出 `-L < 2Δ < L`。纯线性，omega 把 `Fold L x`、`Fold L y` 当原子即可闭合，连 `L>0` 都不需要（`a+b<0` 时 h 自相矛盾，定理空虚真）。实际命题只给严格差界 `|2Δ| < L`，未断言 Fold 相等、未扩为方向唯一——与卡面告诫一致，无过述。

**2. box_cover — TEST（审读）**
实际命题是鸽笼覆盖，不是 §5.1 文字里「做等格证明」的全部：`f` 在 `[0,m)` 单射（inj 只要求 `0≤i<j<m`）、值域含于 `[0,m)`，则每个 `q∈[0,m)` 被击中。核了三步：(i) Nodup 经 `pairwise_map` + `pairwise_lt_range` + inj 传导，三个 omega 目标（`0≤i`、`i<j`、`j<m.toNat → ↑j<m`）成立；(ii) 反证中 `sub` 到 `erase q` 的表，`mem_erase_of_ne` 方向正确，证人 `(f i).toNat` 由 ran 给出；(iii) `size_subset` 得 `m.toNat ≤ m.toNat − 1`，hm 保证 `m.toNat ≥ 1`，Nat 上 omega 矛盾。辅助引理 size_subset（第七份声明）亦核：`nodup_cons` 拆包、`erase` 长度由 `length_pos_of_mem` 兜底，归纳正确。注意：§5.1 的 `standard / fill_missing / family_grid / reduced_grid` 均不在本 Six.lean，不属本次范围。

**3. cell_range — TEST（审读）**
核的步：`D=m*H`、`H>0`、`m≥1 ⟹ D>0`（`Int.mul_pos`）；取模用 `emod_nonneg`（只需 `D≠0`）与 `emod_lt_of_pos` 得 `0 ≤ x%D < D`；下界 `ediv_nonneg`，上界 `ediv_lt_iff_lt_mul` 的 `.mpr` 方向（`a/H < m ⟺ a < m*H`）。边界为严格 `<`，与半开格子 `[cH, cH+H)` 一致；负 x 由 Euclidean emod 自动兜底，无符号陷阱。

**4. distinct_cells — TEST（审读）**
核了关键三处：(i) 局部引理 `f` 给出半开格 `[Q, Q+H)`（`emod_add_ediv` + `mul_comm` 后 omega 以乘积原子闭合）；(ii) `rw [e] at b` 后 b、c 迫使两余数同格，故 `|j*t%D − i*t%D| < H` 严格；(iii) 取 `k := j*t/D − i*t/D`，两次 `sub_mul`、两次 `mul_comm` 把 p 化为 `j*t%D − i*t%D ≤ -H ∨ ≥ H`——mul_comm 正是为与 r、s 的 `D*(·/D)` 原子对齐——omega 矛盾。只需 `H>0`，连 `D>0` 都不用；Away 为闭界（取等合法）不受影响，因同格内差严格小于 H。

**5. prefix_hits — TEST（审读）**
核的步：ran 由 cell_range 逐点给出；inj 与 box_cover 的 `0≤i<j<m` 完全对齐，差 `v=j−i` 满足 `1≤v<m`（omega 两步）交给 Prefix。结论实为「`i*t`（`0≤i<m`）这 m 个倍数击中全部 m 格」。

**6. last_box — TEST（审读）**
核了夹逼的真正着力点：(i) 以 `q := cell D H (m*t)` 调 prefix_hits，hq 由 cell_range 给出；(ii) `i≠0` 时 `m−i ∈ [1,m)` 落在 Prefix 范围，distinct_cells 与 f 矛盾——故 `i=0` 是唯一可能，这步是本命题的核心；(iii) 展开 cell 后经 `zero_mul / zero_emod / zero_ediv` 化 f 为 `0 = (m*t%D)/H`，再经 `ediv_lt_iff_lt_mul`（c=1）与 `one_mul` 得严格 `m*t%D < H`。边界方向正确：格 0 ⟺ 余数 `< H`，非 `≤`。

**范围告诫（防过度放大）**：本 Six 只是 §5.1 的整数格基础设施（符号差界＋鸽笼覆盖＋分格＋末格夹界）；§5.1 的数论主体（`vz ≤ 2θ` 迫 `v ≤ 4`、gcd 约化、实数等距）及 §5.2/§5.3 各条均不在本批，Six 全过不得记为 5.1 闭合。`#print axioms` 预期为 propext / Quot.sound / Classical.choice 量级，无 sorryAx、无 native_decide——以 A03 重放输出为准。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账