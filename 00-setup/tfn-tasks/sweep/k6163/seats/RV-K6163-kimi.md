Kimi · 梅玫色

审稿卡 RV-K6163 回件（非作者审读）｜审读席 Kimi｜2026-12-28

**KEY-61（15 条）**
- `walk_reach` — TEST：Walk→Reach 归纳即得。
- `reach_walk` — TEST：Reach→Walk 归纳重建列表，步骤对应正确。
- `full_iff_path` — TEST：两向由前两条拼合，Full↔∃Path 成立。
- `last_mem` — TEST：cases 即得。
- `mem_valid` — TEST：append 成员分类无遗漏。
- `earlier_trans` — TEST：交叉相乘传递；x.v>0 由 hxy 反推，omega 收尾正确。
- `walk_order` — TEST：Pairwise 与末端最大同步归纳，link 步对。
- `no_skip` — TEST：核心跨步引理。跨 p/q 给 pv−kq≥1、jq−pu≥1，求和得 v+u≤qΔ≤NΔ<v+u 矛盾；Lean 写 N=q+r，q=N（r=0）覆盖，行列式任意。
- `hit_prefix` — TEST：首个不早于 p/q 的节点若严格晚即触发 no_skip，故取等。
- `forced` — TEST：终点 k=v 提供 ht，p≤q 用量正确。
- `reduced_divides` — TEST：gcd(p,q)=1 ⇒ q∣gcd(p·v,q·v)=v。
- `mandatory` — TEST：forced+reduced_divides 合成，得 q∣实际速率。
- `one_path_all` — TEST：同一 l 承载全部既约 q≤N 中心；量词顺序「先链后分数」正确。
- `path_has_multiple` — TEST：p=1 特例。
- `strict_control` — TEST：3·2<1+7 跨 1/4（q=N+1 可跨），同时 ¬Join(0/1→1/2)（3·1=3=1+2 取等不交接）；`decide` 非 native_decide，合规。

**KEY-62（31 条）**
- `choose_aux` — TEST：fold 取最小，四性质同步归纳；头部「不整除或不更小」分类完整。
- `pick_choice` — TEST：a∈S 且 q∣a ⇒ Choice 成立。
- `choice_unique` — TEST：双向 ≤ 得唯一。
- `den_dvd`/`den_pos` — TEST：gcd 整除性质直接。
- `reduced_eq`/`reduced_gcd` — TEST：约分恒等与既约性。
- `den_of_fraction` — TEST：既约中心之分母唯一确定为 q。
- `canon_choice`/`uniform_label` — TEST：替换标签为 S 中最小 q 倍数；同分母同标签。
- `canon_node` — TEST：中心不变且 v'≤v（Improves）；q>N 分支恒等。
- `clock_product`/`improve_clock` — TEST：时钟量沿「等中心、换标签」传递。
- `canon_join` — TEST：中心不动、半径不减保严格重叠；未犯「只换一端」错误（§2 方向检查自证 4·4=2+14 失效）。
- `canon_walk`/`canon_path` — TEST：全链映射保 Walk/Path，终点经 Improves 保持。
- `restrict_walk` — TEST：限制到实际使用速率集后合法性保持。
- `canonical_on_used` — TEST：S=used(l)，所有选择取自同一条链、无外来速率——反绕圈关键点。
- `canon_same_den` — TEST：规范化不改既约分母。
- `scale_v`/`scale_k` — TEST：定义展开。
- `edge_lower` — TEST：实际行列式=sx·sy·δ≥sx·sy，行列式不设为 1，重点 2 落实。
- `scale_bound` — TEST：N·sx·sy≤NΔ<vx+vy。
- `exit_lower` — TEST：严格 b>m(N−q) 的代数核心；Join∨反向 Join 两支覆盖，端点单侧邻点情形在内。
- `shared_cost` — TEST：s∣m(s−q)>0 ⇒ m(s−q)≥s，进而 m(N−q)≥N，允许取等。
- `shared_neighbour`/`common_label_forces_large` — TEST：两段合并、方向通用。
- `canonical_neighbour` — TEST：等标签 ⇒ den z∣(canon x).v，经 canon_same_den 重写回原分母，b>m(N−q)≥N 成立。
- `boundary_example` — TEST：N=2、q=1、m=2，b=4>2=2，式（3) 取等与 MD 一致。
- `node_ext`/`canon_fixed` — TEST：速度、k 相同则节点相同；已规范节点不动。

**KEY-63（37 条）**
- `speed_pos`/`extend` — TEST：速率正性、Guard 沿步进保持。
- `x_ok`/`y_ok`/`p_ok`/`q_ok` — TEST：四类节点合法且 Guard；P<1/3 由 3(2j+1)≤12h−3<w、Q>2/3 由 3(2j+2)≥24h>2w，边界与 MD 一致。
- `xy`/`yx` — TEST：未插入边 Δ=u−j 或 j+1≤4h−1 ⇒ 3Δ≤12h−3<12h−1=u+v。
- `xpy`/`yqx` — TEST：Mediant 插入后两新边行列式同原 Δ，3Δ≤3u<3u+1=u+w，余量为正。
- `cell`/`reach_x`/`guarded_path` — TEST：按 j 归纳铺满 0→1，Guard 全程；16h−2 次交接与 h=1 的 14 次及 slack 序列 1,2,8,4,5,5,2,2,5,5,4,8,2,1 复核全对。
- `pair_safe` — TEST：t*=1/(3u) 处 D3 验收：u 支 3u≥3u 取等、v 支 18h≥18h−3。
- `pair_first` — TEST：任何安全时刻 b/q≥1/(3u)（接 KEY-60 prefix_bound），t* 确为最早。
- `pair_no_full` — TEST：full_excludes_safe+pair_safe。
- `member_speed` — TEST：使用速率仅 {u,v,w}。
- `third_needed` — TEST：若全链不用 w，限制到 {u,v} 得 Full 矛盾——「第一孤独瞬间强迫新速率」在本族落实。
- `only_even`/`only_third` — TEST：u,w 奇且 ≢0 mod 3，唯 v=6h 可被 2、3 整除。
- `first_speed`/`second_speed`/`anchor_one` — TEST：端点 Guard 给 u∈used；v(2)=v 经 path_has_multiple(2)+only_even；den=1 ⇒ k∈{0,v} ⇒ 速率 u。
- `canonical_path` — TEST：A={u,v}、v(2)=v(3)=v，Canonical3 四条件齐备。
- `lost_two` — TEST：L={2}，|L|=1=N−|A|。
- `no_selected` — TEST：Guard 保证 w 节点全在闭中段之外，选中段内无 A 外速率，B=∅。
- `counterfamily` — TEST：五元组打包，三速率皆实际出现。
- `proposed3_false` — TEST（定理成立）；据此对强命题 |B|≥|L| 记 **COUNTEREXAMPLE**——h=1 一例已杀 ∀N 版本。
- `size_guard` — TEST：3+1≠3、2+1=3，守住「不推翻 |S|≥N」的边界，未过 Claims。
- `unchanged`/`normalized_failure` — TEST：反例链是 KEY-62 规范化不动点，规范化后仍失败。
- `pair_middle` — TEST：合法两速率表的安全时刻必在 [1/3,2/3] 之外；先排除 3a=d、3a=2d 两等号再按商分类，与正文 v−u=1 的实数论证一致。
- `new_speed` — TEST：S Full 而 A 有安全时刻 ⇒ ∃z∈S∖A 在该刻严格陪伴。
- `first_requires_new` — TEST：first_exit 给最早安全时刻 (Nk+1)/(Nv) 及新速率，四元组齐。
- `outer_witness` — TEST：t* 处新速率即 w（折距 1/3−1/(3u)<1/3）。
- `pass_transport` — TEST：等值有理时刻 Pass 迁移，不约分亦成立。
- `strictly_later` — TEST：补入后下一安全时刻严格更晚；取等被 pass_transport+hit 排除——「且更晚」成立。

**四点复核**
1. KEY-61：TEST。|vp−kq|≥1 型的整数估计求和得矛盾，q=N 与任意行列式覆盖，严格小于来自 Join 的 NΔ<v+u。
2. KEY-62：TEST。最小合适速率规范化保严格重叠；b>m(N−q)≥N 推导中严格步（exit_lower）与取等步（shared_cost）分离正确；端点单侧邻点由析取两支覆盖；行列式经 scale 因子保留。
3. KEY-63：反例族对所有 h≥1 成立（r=h−1 走遍 Nat）TEST；「第一孤独强迫新速率且更晚」TEST（first_requires_new+strictly_later）。「累积到 N 种」作者未当已知——维持 **GAP=WHY**：尚须证明迭代可执行 N−|A| 次，且不得预设所有 |T|<N 表非 Full，作者明示停在条件结论，核实无隐瞒。
4. 绕圈检查：TEST（通过）。canonical_on_used 限定同一链实际使用集，非「单一预定选择对所有行同时有效」；§5 未把 WHY 换名当进展；KEY-62 明示速率沿用另行核算；反例只否定指定段计数强命题。

另记：Hesper 21:58 独立反例 (5,6,11)、(11,12,23)、(17,18,35) 与本族 h=1,2,3 完全一致；N=4 (7,8,15,22)、N=5 (2,6,8,10,14) 与「强命题普遍失败」方向一致（形式化击杀仅需 N=3，已足）。两遍离线重放 PASS、SHA 全对，记录在案。

总计：TEST 83/83（KEY-61 十五、KEY-62 三十一、KEY-63 三十七）；强命题 |B|≥|L| 记 COUNTEREXAMPLE；GAP=WHY 一项（迭代次数）维持 OPEN；绕圈检查通过；建议 Astra-R 签核。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账