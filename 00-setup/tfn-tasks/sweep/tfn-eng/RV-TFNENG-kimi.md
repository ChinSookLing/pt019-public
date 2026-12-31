Kimi · 梅玫色

1. **左滑论证纸面重建（不计分）** — TEST。固定 D，行 v（记 m=|v|）的安全条件 N·min(r, D−r) ≥ D（r = a·m mod D）等价于 t = a/D 落在该行闭弧 [(qN+1)/(Nm), ((q+1)N−1)/(Nm)]，q = ⌊a·m/D⌋。取各行左端点之最大者 L = (q₀N+1)/(Nm₀)：最大性给出 L ≥ 每行左端点；L ≤ a/D（即 S0.1）且 a/D ≤ 每行右端点（即 Sm.2），故新时刻 (q₀N+1, Nm₀) 对全部行安全，允许取等。fwd/bwd/slide 与此逐步对应；bwd 先锁 q = ⌊P/D⌋ 再分 r ≤ D−r 两情形，无缺环。m₀ 由解 (a,D) 经 exists_max 构造，非「预先固定的选择对所有行同时成立」——防绕圈条款不触发。

2. **负数速度与 % 语义** — TEST。Int.emod 非负性由 emod_nonneg / emod_lt 在 bwd 锁定；rc_neg 走 fwd→neg→bwd，q ↦ −q−1 恰为负数的 floor 商；rc_abs 把带符号行化归 |v|，候选表用 natAbs 与此一致。未发现负数使 Accept 语义分叉的漏洞。

3. **k 范围 0..|v|** — TEST。k = ⌊a·m₀/D⌋ < m₀（因 a < D），endpoint 内已证 k < x0.natAbs，range(m+1) 尚有一格余量，无越界。

4. **右边界候选 (kN−1, Nm)** — TEST（附观察，非漏洞）。endpoint 只构造左边界见证，右边界候选对完备性无贡献；N=2 时 2k−1 = 2(k−1)+1，右候选与相邻左候选重复。仅影响成本：rowCands_length 上界 2(|v|+1) 可压至 |v|+1。soundness 不受影响（逐候选 acceptB 把关）。

5. **空表 / 零速度 / 规格依赖** — TEST（附依赖声明）。hne 依赖冻结规格的 hlen（length = N−1）与 hN（N ≥ 2）；hnz 排除 x=0（否则 N·|x| = 0，rowCands 为空且 D=0 使 % 退化）。此三条由 Input 规格供给、非本档自证；若规格日后放宽，slide 的 exists_max（需非空）与 rc_abs（需非零）是第一断裂点。

6. **COUNTEREXAMPLE 尝试** — 未找到。尝试角度：(a) 令左滑见证 k = m 越界——被 a < D 排除；(b) 全行仅右端点取等的解——左滑见证仍通过（bwd 允许取等）；(c) 重复速度、异号同行（v 与 −v）——ms 取 max 不受重数影响；(d) 使 F 返回 none 而实际有解的输入——依 endpoint 不存在。

7. **末项：F_total_of_WHY 化归评估** — TEST（一处释义待裁）。形式化归成立：停机为结构递归（无前提）、F_sound 无条件、endpoint 档内已证，唯一具名前提为 WHY（TFN_Exists）；公理仅 propext / Classical.choice / Quot.sound。隐藏假设清单：负速度（已处理）、取等（≤ 贯通，已处理）、a<D（filter + hcE 双重保证）、N≥2 与空表（规格供给）、零速度（规格供给）、重复速度（无害）。两点须明示：(i)「显式」由扫描实现——铁律载「扫描只作对照或有限证书」，F_N 作为扫描取时器是否满足 TF-N「显式公式」之释义，留 A00/Tuzi 裁定（GAP·释义层，不影响本档逻辑正确性）；(ii) D12a 未声称——候选数 Θ(Σ|v|)、对位长为指数，本档自报层 2，与声明一致。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账