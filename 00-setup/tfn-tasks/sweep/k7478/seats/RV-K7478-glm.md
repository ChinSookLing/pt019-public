GLM · 靛藍

**KEY-74**
- `ordered_realized`：TEST — 取 q=2·sum+1 时 v+u<q，由 `Ordered` 的 K_v·u+1≤(K_u+1)v 两边乘 q 即得 `Sep 1 q`；`to_level` 后由 `Far` 排除余数为 0，严格不等式成立。
- `closed_cut_safe`：TEST — `Sep` 用 ≤（非 <），A=B 的闭切点仍进 `to_level`，输出单一有理安全时刻；与 D3 取等合法一致。
- `full_iff_every_cut`：TEST — 正向：¬Across→`Sep`→安全证书，与 `Full`（KEY-60 无安全等价）矛盾；反向：Safe→`of_level`/`ordered_of_sep`/`boxed`→`every` 给出 Across，与 `Sep` 矛盾。两个方向闭合，未把各分界局部见证串接（用的是 KEY-60 全链等价），绕圈检查通过。

**KEY-75**
- `minimax`：TEST — 正向：Level→Sep，`exact_cut` 得 pC≤q·(该 K 的 bottom)，再由 `Top` 抬到 b；反向：取 `Top` 达成之 K，`exact_cut`+`to_level` 还原 Level。等价完整。
- `full_critical`：TEST — 代入 p=1,q=N：∃Safe ⇔ C≤Nb，故 Full ⇔ Nb<C；Nb=C 时恰有取等安全时刻，边界处理正确。
- `at_peak`：TEST — `sharp_pair` 由两端 Row 夹出 a(v+u)=(K_v+K_u+1)d，即 t*=(K_v+K_u+1)/(v+u)；手核 (1,2,3) N=4：t*=3/4 折距 1/4 ✓。
- （附）minimax 精确值：TEST — 对角项 Δ(v,v)=v 给 2b≤C，峰值有理、可多处分界并列，作者未过度宣称唯一峰值点。

**KEY-76**
- `same_lap`：TEST — `no_change` 两个方向：若右端圈号>左端，`between` 造出段内 S 安全时刻，`touch` 显示 v 在 t=(Nk+1)/(Nv) 恰好 Pass（折距恰 1/N），与 `Masks` 矛盾；开/闭区间未偷换。
- `all_ends`：TEST — 正向 `ends_necessary`+`same_lap`；反向由 Atlas 覆盖、`link_inside` 把同圈号延到段内任意时刻，`impossible_near` 收尾。充要成立。
- `smallest_common`：TEST — v∈交集由 `all_ends` 正向；更小 w 由反向重建 Full 后用速率总和最小性排除。
- `atlas_exists`：TEST — `make_piece` 给覆盖段，过滤条件 2a≤d 由 Inside+half 推出（2e.a·d≤2a·e.d≤d·e.d，d>0），清单位置正确。

**KEY-77**
- `necessary_size`：TEST — 鸽笼的 同一对 (i,j) 是证明出来的存在（`repeat_code`+`same_digit`），不是预设；w=min(j−i, v−(j−i))≤v/2 与 `rigid` 矛盾收尾。此步不触犯「预先固定选择」铁律，因为同一 w 只作用于单一删项 v 的代表集 P。
- `first_everywhere`：TEST — 直接由 `smallest_common` 两半拆出，w<v 有界量化，最小性化成有限叙述。
- `global_reduction`：TEST — 正向 Joint→`bad_of_joint`→Bad 与 Why 矛盾；反向用 `minimal_of_not_why`+`joint_of_minimal`。反向只需一项通过全部端点，作者已正确标注逻辑界线。
- `pairwise_only`：TEST — 手核 (1,11,12) 删 12：A=[1/3,1/3] 迫使 w≡0 mod 3；w=3 在 C 段失手（折距 5/11>1/3），w=6 在 B 段失手（4/11>1/3）；而 (A,B)=3、(A,C)=6、(B,C)=2 各自成立。两两非空、总交集空，孤立点段 A 不可省略 ✓。

**KEY-78**
- `combine`：TEST — 我逐步重算恒等式：y·r_L+x·r_R = −NvΔ+v(x+y)+2xy，代入 r_L≥s(x)、r_R≥s(y)（r_L≡v+x、r_R≡v+y mod N·gcd，严格余量来自 Near 严格不等式）得式 (1)；圈号 k 消去合法，因两端由 `ends_necessary` 强制同一 k。
- `direct_stop`：TEST — 有小表 1/(N−1) 证书+¬Possible ⇒ ¬Full，无需最小性，方向正确。
- `forced_pair`：TEST — 依赖 Relay64 `smaller_safe`（前批已签）取得 Safe (N−1) S；S 恰 N−2 项是此处唯一用到的长度前提，标注属实。
- `tightened_reduction`：TEST — 正向平凡减弱；反向 minimal→Joint+`simultaneous`。AllPairs 各次删项允许不同配对见证，未把配对拼成同一场接力。
- `eight_stop`：TEST — 手核：删 8 后 3/4 各行折距 min=1/4≥1/7 ✓；8·3/4=6 折距 0，`touch` 型失败 ✓；21 组配对全败（Lean decide），如 (1,5)：8(8−6)+5+5=26>10 ✓；41/56 处 v=7 折距恰 7/56=1/8，其余行均 ≥7/56，全表取等安全 ✓。
- `six_survives`：TEST — 五次删项的配对均属各自剩余表（删 25 用 (23,30)、删 30 用 (23,25)），且 1/7 处最小折距 2/7 ✓；正确展示 AllPairs 必要不充分。

**绕圈检查（问题 5）**
- Why ⇔ ¬∃(Joint∧AllPairs)：TEST（附注）— 非单纯 WHY 换名：右端已是纯整数/有限量化叙述（AllPairs 逐三元可判定、First 化为 w<v 有界检查），且 AllPairs 是 KEY-78 新增的实质约束；但右端无解性未证，作者已如实标注 OPEN，未宣称进展为完成百分比。
- 单一固定选择检查：TEST — KEY-77 的共同 (i,j) 是鸽笼产出且限于单一删项；KEY-78 明示各删项可用不同配对、未合成整场接力；摘要「逻辑停止点」已把「配对须在同一原表真实端点共存」列为待办。未发现预设「一择通行所有行」的步骤。

**总计：20 条入口 TEST，0 GAP，0 COUNTEREXAMPLE；另绕圈检查 2 项通过（附 1 注记：Lean↔连续时间桥接与式 (1)/整除式等价仍是纸面+Python 互核，作者已声明）。**

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账