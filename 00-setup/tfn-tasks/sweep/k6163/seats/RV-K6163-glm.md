GLM · 靛藍

## KEY-61（Relay61.lean，15 条）

1. `walk_reach` — TEST — 对 Walk 归纳，start/step 与 Reach 构造子一一对应，无遗漏分支。
2. `reach_walk` — TEST — 反向归纳同构，每步以 `List.append` 单元素构造 Walk，列表存在性随归纳携带。
3. `full_iff_path` — TEST — 两方向均由前两条加终点条件 k=v 直接转写。
4. `last_mem` — TEST — cases 后单元素/append 成员显然。
5. `mem_valid` — TEST — 归纳中 append 成员二分，旧表走归纳假设、新节点走 step 参数。
6. `earlier_trans` — TEST — 交叉相乘传递；x.v>0 由反证（x.v=0 时 hxy 化为 0<0）确立，保证乘法保序。
7. `walk_order` — TEST — `List.pairwise_append` 配「全表先于新节点」的 link 引理，归纳闭合。
8. `no_skip` — TEST — 重点1核心：两交叉差为整数且严格跨过 ⟹ 各 ≥1，乘 u、v 相加恰得 v+u ≤ u(pv−kq)+v(jq−pu) = qΔ ≤ NΔ < v+u 矛盾；q=N 时 q=N+0 分解后 h2 直接生效；Δ>0 与 NΔ<v+u 的严格性均为闭合点；不要求 Δ=1。
9. `hit_prefix` — TEST — 归纳取第一个中心 ≥ p/q 的节点：若严格更晚，前驱与该步构成跨过，`no_skip` 否证；起点分支由 k=0 迫使 p·x.v=0 成立 AtFrac。
10. `forced` — TEST — 终点 k=v 配 p≤q 使末点满足前缀条件，套用 `hit_prefix`。
11. `reduced_divides` — TEST — q | p·x.v 与 q | q·x.v，`dvd_gcd` 加 `gcd_mul_right` 得 q | x.v·gcd(p,q)=x.v，即 q|v（重点1的整除结论）。
12. `mandatory` — TEST — `forced` + `reduced_divides` 组合，量词条件（p≤q, q≤N, gcd=1）齐备。
13. `one_path_all` — TEST — 量词序「任取完整链，再取任何分数」正确：结论是关于已存在链的陈述，不预设对全列的同时选择；配 `walk_order` 得同一链按序承载全部必经中心。
14. `path_has_multiple` — TEST — `mandatory` 取 p=1（gcd 平凡）的推论。
15. `strict_control` — TEST — decide 对照：Δ=2 交接合法且可跨 1/4，验证 q=N+1 处必经结论确实不延伸，边界标注诚实。

## KEY-62（Relay62.lean，31 条）

1. `choose_aux` — TEST — `pick` 归纳维持四条不变量（成员性、q 整除、≤ 初值、对 S 内 q 倍数的最小性），两分支核对无缺。
2. `pick_choice` — TEST — 初值 a∈S 且 q∣a 时四不变量合成 Choice。
3. `choice_unique` — TEST — 双向最小性 + 反对称。
4. `den_dvd` — TEST — gcd 整除右因子后除法闭合。
5. `den_pos` — TEST — den | v 与 v>0 排除 den=0。
6. `reduced_eq` — TEST — num·gcd=k、den·gcd=v 两式重排。
7. `reduced_gcd` — TEST — `Nat.gcd_div` 加 gcd 自除。
8. `den_of_fraction` — TEST — 由 q|v 取 d=v/q，k=p·d，gcd(pd,qd)=d·gcd(p,q)=d，故 den=q。
9. `canon_choice` — TEST — canon 在 den≤N 分支展开即 `pick_choice` 配 `den_dvd`。
10. `uniform_label` — TEST — 同分母两节点的 Choice 唯一 ⟹ 规范标签一致（「同一分母同一标签」的落点）。
11. `canon_node` — TEST — 新节点：时刻不变（he）、分子 ≤ u（hb，用 k≤v）、标签属 S 且最小；den>N 原样返回，Improves 平凡成立。
12. `clock_product` — TEST — clock 定义重排 + `weight_eq`（Relay60，已签）。
13. `improve_clock` — TEST — 同时刻、小速率 ⟹ clock 不变且 weight 不减；乘法保序用两端 v>0。
14. `canon_join` — TEST — 重点2前半：`join_iff` 配 `improve_clock`，速率只减不小 ⟹ 半径 1/(Nv) 不减、中心不动，逐边保严格重叠；需 2≤N，与项目 N≥2 相容。正文的反向反例（2/14 破坏重叠）正确说明方向不可交换。
15. `canon_walk` — TEST — 逐边 `canon_join` 归纳；start 分支由 Improves.1 与 k=0 保起点。
16. `canon_path` — TEST — `canon_walk` + 终点 k=v 经 Improves.1 恢复。
17. `restrict_walk` — TEST — 成员速率限制沿归纳传递。
18. `canonical_on_used` — TEST — 规范源取 l.map Node.v（同一条链实际用过的速率），符合「所有选择取自同一链」。
19. `canon_same_den` — TEST — 以 `den_of_fraction` 验规范节点分母不变，是后续换回 den 的依据。
20. `scale_v` — TEST — gcd·den=v。
21. `scale_k` — TEST — gcd·num=k。
22. `edge_lower` — TEST — 重点2：任意正行列式（注释明示无 det=1 限制），交叉差 ≥1 乘 scale 乘积得 scale x·scale y ≤ Δ。
23. `scale_bound` — TEST — 上式乘 N 加 h2 严格重叠，两个 Join 方向分支对称处理。
24. `exit_lower` — TEST — 除以 scale y>0 得 scale x·(N−den x) < den y；前提为 Join 析取，即只需存在一侧邻点（端点适用）。
25. `shared_cost` — TEST — 式(3)：s | m(s−q) 且为正 ⟹ ≥ s，配 m≥1 得 m(N−q) ≥ N，允许取等。
26. `shared_neighbour` — TEST — 合成 N ≤ m(N−q) < den y，即正文 b > m(N−q) ≥ N。
27. `common_label_forces_large` — TEST — Choice 版本：共用 s 标签 ⟹ N < den y。
28. `boundary_example` — TEST — decide 对照：式(3) 取等时式(1) 仍严格，与正文 N=2 表一致。
29. `canonical_neighbour` — TEST — 重点2收口：共用标签经 `canon_choice` 转为 den z | canon(x).v，`canon_join` 搬运原边，`canon_same_den` 换回分母；x 与邻点 y 仅需一侧 Join，端点成立。
30. `node_ext` — TEST — Node 外延性。
31. `canon_fixed` — TEST — 已满足 Choice 的节点是 canon 不动点（KEY-63 `unchanged` 的工具）。

## KEY-63（Relay63.lean，37 条）

1. `speed_pos` — TEST — 6r+5、6r+6、12r+5 均正。
2. `extend` — TEST — append 后 Guard 对旧表不变、新节点单独验证。
3. `x_ok` — TEST — X 节点 Valid；k=0 或 k=v 强制 v=U，合 Guard 第一款。
4. `y_ok` — TEST — V 速率节点由分位条件满足 Guard 第二款。
5. `p_ok` — TEST — P 节点分子 2j+1 ≤ w 且 j<2h 保左侧外段位置。
6. `q_ok` — TEST — Q 节点 j+1≥4h 保右侧外段。
7. `xy` — TEST — 未插入左半边：Δ=u−j，j≥2h ⟹ 3Δ ≤ 12h−3 < u+v，严格余量 ≥2。
8. `xpy` — TEST — mediant 插入使两侧行列式同为 u−j，速率和 ≥ u+w=3u+1 > 3Δ。
9. `yx` — TEST — 右半边 Δ=j+1 ≤ 4h−1，同界。
10. `yqx` — TEST — mediant 两侧行列式同为 j+1，速率和 3u+2 > 3Δ。
11. `cell` — TEST — 四情形分支（左插/直连 × 右插/直连）完备，Guard 全程保持。
12. `reach_x` — TEST — 对 j 归纳到达任意 X_j。
13. `guarded_path` — TEST — j=u 给终点 u/u=1，Path 成立；全链 16h−2 次交接与正文一致。
14. `pair_safe` — TEST — t=1/(3u)：u 取等 Pass、v 折距 1/3+1/(3u)>1/3 Pass；D3 整数版精确，这是两速率表的第一孤独瞬间候选。
15. `pair_first` — TEST — `prefix_bound`（KEY-60 已签）：两速率任何孤独时刻 b/q ≥ 1/(3u)，与上条夹出「第一个」。
16. `pair_no_full` — TEST — `full_excludes_safe` + `pair_safe`：两速率不能完成接力，即删去第三种速率后陪伴必断。
17. `member_speed` — TEST — Path 成员速率属于 speeds。
18. `third_needed` — TEST — 若无 w，`restrict_walk` 到 [U,V] 得 Full，与 `pair_no_full` 矛盾。
19. `only_even` — TEST — 三速率中唯 V 为偶数。
20. `only_third` — TEST — U≡5、W≡11 (mod 6)，唯 V 为 3 倍数。
21. `first_speed` — TEST — 终点 k=v 经 Guard 第一款强制 v=U。
22. `second_speed` — TEST — `path_has_multiple`(q=2) + `only_even` ⟹ V 在链上。
23. `anchor_one` — TEST — den=1 ⟹ k∈{0,v}（用 k≤v）⟹ v=U。
24. `canonical_path` — TEST — Canonical3 三组 Choice 全核：U 为最小速率、V 是唯一的 2 与 3 倍数，锚点标签条款成立。
25. `lost_two` — TEST — b=c ⟹ Lost3=[2]，|L|=1=N−|A|。
26. `no_selected` — TEST — Guard 第二款把 w 节点排除出选中段，u、v 被速率扣除 ⟹ Extra3=[]，即 B=∅。
27. `counterfamily` — TEST — 组合：Path + Canonical3 + S 恰为 {u,v,w}（两向成员等价）+ L=[2] + B=∅。
28. `proposed3_false` — TEST — 取 r=0（h=1）：0 ≤ 1 被 |B|=0<1=|L| 否定，较强命题对全体 N 的量词被单一 N=3 特例击破。
29. `size_guard` — TEST — 人数对照诚实：三速率表非合法三人输入，两速率表合法（length+1=3）。
30. `unchanged` — TEST — 本链已是 KEY-62 实际规范化映射的不动点（逐节点 `canon_fixed`），排除「换标签后反例失效」的质疑。
31. `normalized_failure` — TEST — 规范化后仍 |B|<|L|，反例针对实际映射成立。
32. `pair_middle` — TEST — 3a=d 或 3a=2d 时 V 折距为 0 属陪伴非孤独；中段内两折距 ∈[1/3,2/3] 使差 ≤1/3，而 v−u=1 迫使 ||t||≥1/3，整数除法比较收尾，与正文实数论证一致。
33. `new_speed` — TEST — 重点3「强迫新速率」：反证——若 S 中每个 v 在 E(T) 处 Pass 或已在 A，则 A 有孤独时刻，与 Full 矛盾；故 E(T) 处必有 z∈S∖A 严格陪伴。
34. `first_requires_new` — TEST — `first_exit` + `new_speed`：输出 E(T)、最早性（∀ b q, Safe ⟹ E(T) ≤ b/q）与新速率 z；前提 ¬Full A 显式出现，未被隐去。
35. `outer_witness` — TEST — t=1/(3u) 处 U、V 皆 Pass ⟹ 陪伴者必为 W，印证第三速率在外段（未选中段）必需。
36. `pass_transport` — TEST — 相等有理时刻下 Pass 与未约分表示无关，严格不等经同乘正数保持。
37. `strictly_later` — TEST — 重点3「更晚」：T′ 的孤独时刻 ≥ E(T)（削到 A 用最早性），等号情形经 `pass_transport` 被 z 的严格陪伴排除 ⟹ 严格更晚。

## 四个重点的专项结论

1. **KEY-61 精确中心与 q|v** — TEST。`no_skip` 用整数交叉差 ≥1（等价于跨过迫使 |vp−kq|、|jq−pu| ≥ 1）闭合矛盾；q=N 含于 q=N+0 分解；严格性来自 Join 的 NΔ<v+u，取等不破坏（等号安全在 KEY-63 中另行使用，两处不冲突）。q|v 由 gcd(p,q)=1 得。
2. **KEY-62 严格重叠与邻点界** — TEST。v(q) ≤ v 使半径只增，`canon_join` 逐边验证（非假设）；b > m(N−q) 经 mnδ 任意正行列式除 n 得到，m(N−q) ≥ N 经 s | m(s−q) 且正得到；端点只要求存在一侧 Join，`exit_lower`/`canonical_neighbour` 的析取前提正好覆盖。
3. **KEY-63 反例族与孤独瞬间** — TEST（构造与删除两速率部分）；WHY 保持 GAP。族对所有 h≥1 成立（r=h−1 遍历 Nat），h=1,2,3 与 Hesper 独立反例 (5,6,11)、(11,12,23)、(17,18,35) 逐点一致；第一孤独瞬间 1/(3u) 由 `pair_safe` + `pair_first` 两侧夹出；「强迫新速率且更晚」是条件式定理，作者在正文与 Lean 中均以显式前提 ¬Full T 表述，并明文拒绝把「累积到 N 种」当已知——该步正确标注为 GAP=WHY，非缺陷。
4. **绕圈检查** — 通过。`one_path_all` 量词序为「先链后分数」，结论关于已存在的链；KEY-62 的统一标签作用于同一条链且重叠保持被逐边证明；KEY-63 归纳步前提显式。未发现回到「单一预定选择对所有行同时有效」的未证命题，未发现 WHY 换名充作进展。

**COUNTEREXAMPLE 确认**：较强命题 |B| ≥ |L| — COUNTEREXAMPLE（作者 N=3 无限族；Hesper 的 N=4 (7,8,15,22)、N=5 (2,6,8,10,14) 为同方向独立佐证，不影响本轮已证内容）。

依赖说明：Relay61–63 引用的 Relay60 结果（`first_exit`、`prefix_bound`、`full_excludes_safe`、`join_iff`、`pass_iff` 等）以 KEY-60 27/27 全签为前提采信；本轮未提供 Relay60 源码，未重复核验。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

**总计：TEST 83/83（KEY-61 15 条、KEY-62 31 条、KEY-63 37 条，均含理由如上）；GAP 1 项（WHY 次数缺口，作者自标、保持 OPEN，非本轮新增缺陷）；COUNTEREXAMPLE 1 项（强命题 |B|≥|L|，作者族与 Hesper 独立例一致）；无新增 GAP；PROOF 与否留待 A00 裁定。**