Kimi · 梅玫色

1. fold_shift：**TEST** — aM+aj = a(M+j) ≡ 0 (mod q)，故余数 r+s ∈ {0, q}，两情形下 min(r, q−r) = min(s, q−s) 均成立；omega 处理 Nat.min 可行，rc=0 两遍一致佐证。

2. grid_point：**TEST** — a = ⌈uq/D⌉ 给出 aD ∈ [uq, uq+D−1]，由 D ≤ (w−u)q 得 aD ≤ wq；div_add_mod 与 div_mul_le_self 两端闭合正确，截断减法无碍（D > 0）。

3. wg：**TEST** — 组合正确；safe 恰好编码「[u/D, w/D] 内每个格点 a/q 对 V′ 取等安全」（M+j ≤ N·fold ⟺ N‖vt‖ ≥ 1，与项目取等规则一致）；整段强假设正是防绕圈所需——格点任选皆安全，不存在「预先固定选择对所有行同时成立」的未证命题回退。

4. Lemma S + 推论：**TEST** — Lipschitz 损耗 Rδ = 1/(N(N−1)) 恰好把 1/(N−1) 摊薄到 1/N，算术闭合；推论 M < M+j < 1/L ≤ N(N−1)R/2 正确。附注：t 贴近 0/1 边界时用对称 t ↦ 1−t 在圆周上取弧，结论不变，建议纸面补一句说明。

5. 限度声明：**GAP**（轻微，仅措辞）— 「只管顶行、不可迭代」属实（第二行需 w2+j ≳ N·M > w2+j，不可能；双行删除需大公因子，一般不可得）；但数据只否证了充分条件 L(V′) ≥ 1/(R+c)，否证不了 H 本身——「加法版 H 不成立」应改为「WG 路线不支持 H，H 仍 OPEN、与核心 gap 同难」（卡片正文其实已写 H OPEN，问题措辞超出所证）。

总计：4 TEST + 1 措辞 GAP；WG（Lean 核 rc=0、无 sorry、公理仅 [propext, Quot.sound] + 纸面 Lemma S/推论）作为工具 TEST 通过，是否签 PROOF 归 A00 裁定；H 记 OPEN，不视为被否证。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账