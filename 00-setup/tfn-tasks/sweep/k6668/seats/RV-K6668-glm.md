GLM · 靛藍

**KEY-66（20 条）**
- `full_iff_split`：TEST — 切开依赖 `wide`（a 为最小速率 ⟹ 半径 1/(Na) 最大）与严格重叠拆分 z−x<y−x<r_x+r_y≤r_x+r_z，两侧严格保持；拼接仅共用同标签同圈号 Node，`append` 不新增交接；全程不依赖两开区间恰相触作接班。
- `cut`/`parts`：TEST — 归纳结构核对：跨切点用半径单调插入，同中心用标签替换（`eq` 分支保严格）；`bound 2(i+r)<a` 在归约中保持，末切点严格在 1/2 之前。
- `begin_at_mark`/`end_at_mark`：TEST — a 奇时末段长 1/2−r/a=1/(2a) 无误；a 偶末点唯一为 (a/2)/a；a=1、a=2 无内部切点的边界与 `Last` 定义一致。
- `split_of_half`/`full_of_half`/`full_iff_split` 双向：TEST — 反向经 `split_trace`+`transfer` 取恒等映射，量词无越界。
- `six_first`/`six_safe`/`six_second`：TEST — 本席手核链上十条边重叠余量均为正（最紧 3/50→2/29：13/1450 < 79/8700）；`prefix_bound` 给出 78≤54 矛盾正确。
- `check66.py` 1,772 张对照：TEST（有限测试，主定理不依赖）。

**KEY-67（23 条）**
- `no_path_iff`（Wall）：TEST — 可达集前向封闭不含终点 ⟺ 无路，双向归纳完整。
- `common_iff`/`blocks_iff`/`anchored_half`：TEST — 固定同一 f 时段级可达与整链 `Fits` 的双向转写正确，f 按速率标签全局统一。
- `improvement_iff`：TEST — g 允许他项上升时取 f=min(v,g(v))，`cap_fits` 保全部转移式且保下降项，无缺口。
- `common_drop`/`minimal_obstruction`：TEST — 总和严格下降经 `sum_strict`，与 `rigidity` 矛盾方向正确。
- 三段对照 `first_two`/`last_only`/`local_changes`/`extra_full`：TEST — 各段可用改法 (1,2,3)/(1,2,3)/(1,2,4) 与原表完整接力均核对。
- `extra_rigid`（含 `at5`/`at4`/`at3`/`at2`）：TEST — 四个检查时刻不等式手核无误（2y<4x∨2z<7x；11x<4z；8z<13y；20y<13z）；(y,z) 整数解仅 (5,8)/(7,11)，分别逼出 x≥3 与 11x<32、x≥4 与 11x<44 的矛盾，进而 y≥9、z≥14、x≥5，逐项下界成立。
- 「局部全成功、全域联合失败」对照：TEST — 成立且强于所列路径枚举（对任意 Half 证明）；§4 限制声明（规范化接点的交集结论不外推到未规范化路径）正确，非 GAP。
- `check67.py` 630 套映射统计：TEST（有限测试）。

**KEY-68（36 条）**
- 一单位三分法：TEST — 展开后 s>A·d_u−B·d_v 的三种情形划分正确；两个取等边界 s=A 归 Link（降 u 须同降 v）、s+B=A 归 Hard（两项各降 1 仍败），归类无误。
- `fixed_necessary`/`lower_fits`/`fixed_iff`：TEST — 必要性沿 Fixed 树归纳（hard 用 f(u)+1≤u 的乘法下界），充分性 `lower` 构造逐边三情形验证，第三类终点未改动；正整数性由 1 恒在 Fixed 保证。
- `minimal_fixed`：TEST — 否则 `decrease` 给出同人数、总和更小的 Full 表，与最小性矛盾。
- `hard_descends`/`unavoidable_descent`：TEST — s>0 强制 B<A 即 j≤k，再由 ku<jv 得 v>u；同圈号时 s≤A−B=2 的余量界核对无误。
- `distinct`：TEST — 去重后 N−1 人表的安全时刻经门槛 1/(N−1) 传递到 1/N，与 `full_excludes_safe` 矛盾；`count_subset` 计数正确。
- `forced_count`/`spare_label`：TEST — `forced_target` 保证每个被迫项（除 1）为某紧边（s≤A）终点，Covers+Nodup 给出 |C|+𝟙_{1∈V}≥N−1；仅排除最小性时不断言安全时刻，量词克制正确。
- `family_gap`：TEST — (5,6,11) 中两处取等（s=1=A 的 Link、s+B=4=A 的 Hard）归类正确；一单位全强迫而任意幅度可降至 (3,4,7)，与 KEY-65 判准分层清楚。
- `short_contradiction`（`prefix_at`/`early_fits`）：TEST — `Early` 对全部终点 ≤p/q 的**可能边**量化，故改后中心次序改变不影响论证；`no_skip`（q≤N）保证必恰达 p/q，取等 x.k·q=p·x.v 被允许；末步 (Nk+1)q ≤ N·p·f(v) ≤ Nkq 矛盾成立。只保留必经时刻以前交接即得矛盾，未漏情形。
- W 系列（`W_early`/`W_control`/`W_no_relay`/`W_exit`/`W_all_rigid`/`W_D3`）：TEST — 手核 2/5 折距：原表 (1,2,1,0,0) 有 6·0<5 不安全，改表 (1,4,22,24,29) 为 (2,2,1,2,2) 全员 6·min≥5；1/7 折距 (2,3,2,3,2) 安全独立成立；`W_all_rigid` 五条强迫边不等式与 md 一致，b=1 分支（x≥12→z≥16 与 5z<79 矛盾）核对无误；强迫边 13/30→1/2 位于 2/5 之后，前段反证成功与全边刚性并存不矛盾。
- `required_entry`/`first_step`/`no_crossing`/`last_sample`：TEST — 首步取等（两开区间恰相触无严格重叠）正确排除；九人表 d=10 的 Barrier 抽查（v=2,u=28 得 30≤54 等）通过；Hesper 手核 3/20 折距全员 min≥3、9·3≥20 与本席独立复算一致。
- 旧样本 14,426 张三分类与 `prefix68.json`：TEST（有限 Python 整数测试，未逐张形式化，md 已如实标注）。

**绕圈检查（问题 4）**
- 最小反例必要条件清单（速率互异、每链共同强迫 S⊆F(E)、无速率 1 时必有高转低 Hard 交接、forced_count 行数界、所有前段反证失效）：各条均为已证必要条件，TEST；其联合无解的全称排除未证，md 如实保持 WHY OPEN，非 GAP。
- 绕圈：TEST（未发现）— `common_iff`/`split_unit_iff` 把「共享改法」作为正确刻画的交截存在性而非未证前提，`improvement_iff` 以 min 构造消解；`split_unit_iff` 明示不得混合不同链上的箭头；无任何一步回到「单一预定选择对所有行同时有效」。

**总计**：79 条（20+23+36）全部 TEST，0 GAP，0 COUNTEREXAMPLE；Python 批核与旧表回放统计记 TEST（有限测试）；WHY OPEN、TF-N OPEN、D12a OPEN，本席不裁定 PROOF。