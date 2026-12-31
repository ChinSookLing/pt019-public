GLM · 靛藍

**KEY-69（最早左端回退支配性）**
- TEST `back_mono`：兩情形（s ≤ F(t) 用传递；F(t) < s 时取得最早左端的班次也含 s）完整，无缺口。
- TEST `dominates` / `optimal` / `safe_optimal`：归纳中 back 的最小性与单调性接合正确；比较范围限同一起点、同一张表，与文稿声明一致。
- TEST `bridge`：固定点 ↔ D3 安全，`pass_iff` / `near_iff` 的整数换算核对无误。
- TEST `terminates` / `run_genuine` / `halt`：反证下 run i + i ≤ t 的归纳正确，得 i ≤ t；`route_covers` 对任意有理分母 a/d 成立，非仅格点。
- TEST `nine_short` / `nine_other` / `nine_result`：九人表两步路径与 19/171 折距核算一致（9·19=171 取等安全）。
- GAP（文稿已自认）：b=0 情形仅排除起点以前的正安全时间，不排除一路退到 0；孤立安全点由 `bridge` 固定点刻画覆盖，`single_point` 取等对照正确，此处无新缺口。

**KEY-70（共同倍数接满对齐半周期 ⇒ 排除最小性）**
- TEST `descend`：m+1<N 走人数最小性；m+1=N 时 `sum_scaled` 得 D·ΣW > ΣW（W 非空正速率），总和严格下降，两支完整。
- TEST `lift_pass`：反射 t↦(q−a)/q 与平移 kq 保持折距，交叉乘积逐步核对无误；`place_half` 奇偶分类正确。
- TEST `band_full` / `no_band`：`no_band` 中非空性推导正确（J_{D,j} 非空闭段在 q=2D 时强制 W 非空）；s=1/2 相邻两时刻重合仍足以否定两段严格覆盖，文稿处理正确。
- TEST `route_band` / `stop`：第一条不等式须严格（左端另验），`inside`（j+1≤2D）为必要限制，均已在定理中体现。
- TEST `extra_route` / `extra_band` / `extra_full`：(2,4,6) 对照确认人数不合法、不越权。
- GAP（文稿已自认）：未证任意假想接力必含此种连续对齐段；公因数已为 1 时本轮同人除速理由失效。

**KEY-71（人数引理）**
- TEST `unit_bound` / `replace_full` / `count`：|S| ≤ k−2 ⇒ M=m+2 ≤ k < N；速率 1 强制 s ≥ 1/M ≥ 1/k，与 [1/k,1/2] 被接满冲突，链完整。
- TEST `no_small_endpoint`：k(Nℓ−1)=pNv ⇒ N∣k 的整除论证（经 `weight_eq` 与乘法消去）核对无误，k<N 下排除正左端点落在 p/k。
- TEST `route_tail` / `route_count` / `short_stop`：端点取等经连续性折距 ≤ 1/N < 1/M 吸收，接回路线正确。
- TEST `equal_size`：k=N 时仅得 ΣV ≤ 1+ΣS；「漏掉的恰为 1 则未下降」是诚实限制，非 GAP。
- TEST `odd_pass` / `odd_needed`：J=[1/2−1/(2D),1/2] 上 ‖wt‖=1/2−wδ ≥ 1/2−w/(2D) ≥ 1/N 推导正确，反向用 KEY-70 得必有奇速 Nw>(N−2)D；「其余项均为奇数」前提在定理中明确。
- TEST `boundary_route` / `boundary_sharp`：四人表下界可达对照正确。

**KEY-72（hv=Du、Mh≤N 同步缩小）**
- TEST `pull`：Near 两侧不等式在 Mh≤N 下保持，`less` 的分情形（x<y 与 x≥y 用 cost）正确。
- TEST `project` / `gcd_rule` / `by_gcd`：h=D/g、u=v/g 的整除验证无误。
- TEST `same_time` / `synchronized` / `exclusion`：关键点——u、h 逐行可不同，共同的是小表时间 s 与显式构造的 t，不存在「单一固定选择对所有行同时有效」的未证预设，绕圈检查通过。
- TEST `fold_full` / `fold_stop` / `fold_count`：|W|<M 时改采 (m+1)h ≤ Mh ≤ N，矛盾完整。
- TEST `pair_fold` / `pair_quarter` / `mixed_quarter` / `child_safe` / `cost_edge`：D=2 配对折叠与十二人十项排除核对无误；`cost_edge` 诚实呈现 N=5 失手边界。
- GAP（文稿已自认）：未证任意表都能给出满足 `Fold` 且足够小的 W。

**KEY-73（成对速率加一奇数必降阶）**
- TEST `opposite` / `odd_sum`：dist(x)+dist(x+q)=q 分 y<q / y≥q 两情形核对正确，即「奇数折距和恰 1/2」的离散版；奇速条件用于模 2q 的半圈相位，无误。
- TEST `odd_either` / `child_lifts`：N·dist 两项和 = Nq ≥ 4q ⇒ 至少一刻 N·dist ≥ 2q，即该刻 Pass（取等合法）；配合 `same_time` 排除 Block，得两时刻至少一处全员安全，推导完整。
- TEST `family` / `descend_full` / `no_minimal`：Full_{2M}(V) ⇒ Full_M(W) 严格降阶接最小性矛盾正确；`exact_size` 同伴数 1+2(M−1)=N−1 无误。
- TEST `middle_safe` / `unlimited`：u∈[B,2B)、s=1/(3B) ⇒ ‖us‖≥1/3≥1/M，安全时刻 {1/(6B),(3B+1)/(6B)} 导出正确，不依赖未解的小人数结果。
- TEST `twelve_test` / `twelve_all_odd` / `twelve_no_full`：与 Hesper 手核一致（95/432 最小折距 29/432 失手；311/432 最小折距 36/432=1/12 恰取等安全）；偶数 w 反例（M=3, w=6）仅否定同一对时刻，不动摇定理。
- GAP（文稿已自认）：未证任意最小反例可化为 (w)⧺W⧺2W 结构，亦未证其他结构必触发 KEY-69～72 之一。

**绕圈检查（第 6 点）**
- 剩余缺口即 WHY：是。本系列判准均为「若假想接力呈现特定结构则排除最小性」，缺的正是迫使任意完整接力至少一处中断或严格降阶的一般命题，与文稿「还缺哪一步」表述一致。
- 单一固定选择预设：未发现。KEY-72 的 `Fold` 允许逐行各异的 (u,h)，KEY-73 的 s 来自小表存在性（由最小性保证），均非对所有行的未证同步预设。

总计：TEST 34 · GAP 0（新增，文稿自认的结构覆盖缺口维持 OPEN）· COUNTEREXAMPLE 0。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账