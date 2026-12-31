Kimi · 梅玫色

RV-K7478 回件（非作者审读 · KEY-74～78 · 97 条）

**KEY-74（13 条）**
- `ordered_realized`：TEST。严格 Ordered 取 q=2·sum+1 放大成 Sep 1 q，q>sum≥v+u 保证 slack，`to_level` 还原 a/d，推导闭合。
- `closed_cut_safe`：TEST。¬Across ⇒ Sep 1 N ⇒ Level；取等保留（A=B 单点安全符合 D3）。
- `full_iff_every_cut`：TEST。正向 full_excludes_safe、反向 profile/of_level/no_across_iff 闭合；前提是对全部有效 K 量化，未把选择性时刻倒用，与卡面警示一致。
- 焦点1：闭切点相接由 `to_level` 的 ≤ 链直接产出安全时刻，`unit_touch` 给 [1,2]@1/3 取等实例。TEST。

**KEY-75（13 条）**
- `minimax`：TEST。Clock C 消分母，H=Δ·C/(v+u)，Bottom/Top 两层极值存在，pC≤qb ⟺ Level。
- `full_critical`：TEST。Full ⟺ N·b<C，与纸面 R(V)<1/N 一致；`bound` 2b≤C 来自对角 Δ(v,v)=v。
- `at_peak`：TEST。手核五例全对：(1,2,3)@3/4 R=1/4（取等）；(5,9,14)@14/19 Δ=6/19；(1,11,12)@9/13 Δ=4/13；九人旧表@40/47，对 (19,28) Δ=24·19−16·28=8；(6,24,36,53,60)@16/21，对 (24,60) Δ=46·24−18·60=24，24/84=2/7。

**KEY-76（21 条）**
- `same_lap`：TEST。跨圈号必过 (Nk+1)/(Nv)，该点折距恰 1/N 与 Masks 矛盾；开区间未偷换（`touch` 正是取等才 Pass）。
- `all_ends`：TEST。双向成立；前半周期覆盖经 safe_half 反射足够；LinkBoth 的"同段两端共用一圈号"正是定义本身，非额外假设（焦点3）。
- `smallest_common`：TEST。v=min∩F_N(e) 由 Minimal 直接迫出。
- `atlas_exists`：TEST。make_piece 取真正最大左端/最小右端；filter 条件 2a≤d 由 Inside+half 推出。

**KEY-77（30 条）**
- `necessary_size`：TEST。鸽笼给出同一对 (i,j) 对所有 digit 同时成立——这是构造单一 w，不是预设固定选择；rigid 接回 Minimal。
- `first_everywhere`：TEST。First 内容 atlas 无关（all_ends 对任一 atlas 充要）。
- `global_reduction`：TEST。反向 bad_of_joint 只需一行通全部端点，此不对称卡面已如实标注。
- `pairwise_only`：TEST。手核 (1,11,12) 删 12：A={3,6,9}、B={2,3,5,7,10}、C={2,4,6,8,10}，两两交非空、三交为空，12 以圈号 (4,5,6) 全过——pairwise 不足以代全交，判定成立（焦点3）。

**KEY-78（20 条）**
- `combine`：TEST。least_det_bound（g|Δ ∧ (N−1)Δ≥x+y ⇒ Δ≥C）＋margins（r_L≥s(x)、r_R≥s(y)，同余类最小正剩余）；消去共用 k 的恒等式 y·r_L+x·r_R=2xy+v(x+y)−NvΔ 手核成立，推出 vC≤yL(x)+xL(y)（焦点4）。
- `direct_stop`：TEST。有 1/(N−1) 证书＋全配对失败 ⇒ ¬Full，无需最小性。
- `forced_pair`：TEST。Minimal ⇒ smaller_safe(N−1) ⇒ required，确用 N−1 项长度。
- `tightened_reduction`：TEST（逻辑成立），评价见绕圈检查。
- `eight_stop`：TEST。删 8 后 Safe 7 @3/4（min fold 1/4≥1/7），段 [41/56,31/40]（x=7,i=5；y=5,j=3；Δ=3≥C=2）；21 对全败，最优 (1,5) 为 26≰10 差 16；`eight_equal` 41/56 全表取等（v=7 折距 7/56=1/8），与 Hesper 手核一致。
- `six_survives`：TEST。五次删项各有合格对而 `six_safe` @1/7 min fold 2/7≥1/6——AllPairs 必要不充分，单靠配对判准无法完成 WHY。

**绕圈检查（焦点5）：** Why ⟺ ¬∃(Joint∧AllPairs) 不是单纯换名——正向由 minimal_of_not_why＋forced_pair 证出，AllPairs 具独立内容；但右侧无解性与 WHY 等难，six_survives 已封死"否定 AllPairs"路线，卡面如实标明，不构成绕圈。逐步核查未发现预设单一固定选择对所有行同时有效的步骤：common_move 的 w 是构造；共圈号由 same_lap 证得；`simultaneous` 只要求 ∀v, Possible，各次删项可用不同配对，Lean 未把各段配对当成同一场接力。真正缺口仍是已声明的 OPEN：合法长度下 Joint∧AllPairs 的无解性。

总计：20/20 优先入口 TEST，GAP 0，COUNTEREXAMPLE 0；97 条维持作者验证 TEST、未计入签核 · 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账