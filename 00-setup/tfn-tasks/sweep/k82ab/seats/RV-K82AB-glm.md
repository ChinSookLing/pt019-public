GLM · 靛藍

**KEY-82A（10 条）**
- pos_rest — TEST：u>0 加 Bounds 逐行给出正性，无缺口。
- first_row — TEST：Row 1 N 0 (v·a) d 由 d≤N·v·a 与 N·v·a≤(N−1)d 两段传递拼成，v∈[u,R] 配 First 恰好覆盖，profile=0 与 Pass 同时取出。
- first_safe — TEST：0<a、a<d 由 0<d 与两条 First 不等式夹出（a=0 时左不等式强迫矛盾），余表各行走 first_row。
- left_first — TEST：R≤(N−1)u 时 (1,Nu) 满足 First，d≤N·u·1 取等，合法。
- must_exceed — TEST：若 M≤(N−1)u，则全表含 M 落在 [u,(N−1)u]，t₀=1/(Nu) 全表安全，与 Full 冲突，故 (N−1)u<M（式1），推导无误。
- slice_cert — TEST：D=N(N−1)u，J 右端 First 的右不等式 N·R·(N+1)≤(N−1)D 恰为 Ratio，左端 (N−1)/D=1/(Nu) 与 I 左端重合，J⊆I 成立。
- must_fall_short — TEST：同圈 k 严格覆盖两端：M(N−1)/D>k−1/N 与 M(N+1)/D<k+1/N，相减得 2M/D<2/N，即 M<(N−1)u（式2）；Lean 的 omega 路径与纸面一致。
- ratio_stop — TEST：先由 Ratio 推出 R≤(N−1)u（供 must_exceed），式1 与式2 严格矛盾排除 Full，无循环依赖。
- ratio_safe — TEST：经 KEY-60 的 no_full_iff_safe 把 ¬Full 转成显式有理安全见证，接口已签。
- minimal_spread — TEST：恢复被删成员后得 Full，若删项满足 Ratio 则 ratio_stop 矛盾，故最小反例必有 (N−1)²u<(N+1)R；这是对反例的必要约束，方向正确。

**KEY-82B（17 条）**
- extends_ratio — TEST：(N−1)u≤(N−1)u+1，A⟹B，一目了然。
- sharp_nonempty — TEST：若 R≥(N−1)u+1，则 (N+1)R≥(N−1)((N−1)u+1)+2((N−1)u+1)，超逾 Sharp 右侧，矛盾；R≤(N−1)u 成立。
- lap_bounds — TEST：div_add_mod 给 Nku≤M+u−1<M+u≤N(k+1)u；重点3已核：M+u=Nmu 时 ⌊(Nmu−1)/(Nu)⌋=m−1，左端 (Nk−1)u<M 仍严格、右端取等，减一使取等留在安全侧。
- left_pass — TEST：l 与 h 给出 M−Nku∈[u,(N−1)u]，于是 M mod Nu 与其补均 ≥u，N·min≥Nu=d，t₀ 处 M 可取等安全。
- exit_bound — TEST：z=Nk−N≥0，Nku< M+u 化为 pu+1+zu≤M；(Nk+1)R=(N+1)R+zR≤p(pu+1)+p·zu=p(pu+1+zu)≤pM，每步只用 Sharp 与 R≤pu，无误。
- exit_first — TEST：M<(Nk+1)u 给 d=NM≤Nu(Nk+1)，exit_bound 给右不等式，First 成立且允许右端取等。
- picked — TEST：分支一走 left_first/left_pass，分支二走 exit_first/touch；else 时若 k=0 则 (N·0+1)u=u≤M 使 ok 为真，矛盾，故 k>0 合法供 exit_bound 使用。
- pick_safe — TEST：余表整段安全（first_safe），M 由 Pass/touch，Safe 三元组完整。
- denominator — TEST：分支一 d=Nu≤NM（u≤M），分支二 d=NM>0 且取等上界；0<a、a<d 由 first_safe 内含，宣称 0<a<d≤NM 成立。
- sharp_stop — TEST：pick_safe 见证直接触发 full_excludes_safe，¬Full。
- minimal_sharp — TEST：与 minimal_spread 同构，(N−1)((N−1)u+1)<(N+1)R 是最小反例每个合法删项的必要条件，方向正确。
- first_feasible — TEST：d≤Nua 与 NRa≤(N−1)d 消去 a,d>0 得 R≤(N−1)u，窗口非空的必要条件无误。
- trapped — TEST：Nku<M+u 给全程下界 k−1/N<Mt（用窗口左端 t≥1/(Nu)），(N−1)M<(Nk+1)R 给全程上界 Mt<k+1/N（用右端），Near 成立且全程严格。
- pick_complete — TEST：正向 else 分支若 (Nk+1)R>(N−1)M，则 trapped 使 M 全段严格陪伴，与窗口内 Safe 冲突（impossible_near），故 exit 必达；完备性声明明确限于窗口内。
- beyond_window — TEST：M₀=(N−1)u+1 对应 k=1，l: Nu<M₀+u=Nu+1 成立，r 即 fail 原式；trapped 给 M₀ 全段严格陪伴，否定任何窗口内 Safe。
- sharp_iff — TEST：正向 picked+pick_safe（只需 M≥u）；反向在 M=R 取见证，first_feasible 得 R≤(N−1)u，再对 M₀=pu+1≥R 套用 beyond_window 矛盾；双向闭合，M 允许与 R 取等。
- pick_original — TEST：perm_cons_erase 把 erase 后成员关系搬回原表，Safe 对行序不敏感。

**重点答复**
1. 已核：式1（左端全表安全）与式2（同圈切片两端夹逼）独立成立、均为严格不等式，Ratio 仅用于保证 R≤(N−1)u 与 J⊆I，消去 k 的算术 2M/D<2/N 无误。
2. 已核：exit_bound 的 z 分解与 sharp 反向的 M₀=pu+1 构造（R≤pu 时 M₀>R，1−1/N<M₀t<1+1/N 全段严格陪伴）正确，构成「∀M≥R 窗口内可解」的确切反例；sharp_iff 双向闭合。
3. 已核（见 lap_bounds）：整除边界走分支一，左端 min=u 取等安全，减一不可省。
4. 无越界：82B 明文否认全时间轴充要（§1、§3、§4），sharp_iff 与 pick_complete 均只对 ∃t∈I，且注明区间外不可宣告全表失败；82A 亦只以单点安全见证否定 Full。
5. 压力表：(7,8,15)（N=4，删 15 后 u=7,R=8）满足 A（40≤63）与 B（40≤66），t=1/28 手工核对全行通过、速率为 7 的行取等；(11,72,83) 删 83 后 R=72>3·11，I 为空，出界，与作者一致；V8、third″、九人表、旧六人表的数据不在本包内，无法独立核算，暂采信 KEY-81 记录。注意：§4 三张「六人表」是本轮新建对照表（(4,7,11,15,20) 与 (4,7,11,15,21) 满足 B 且取等），勿与旧六人压力表同名混称，建议下轮改名区分。
6. 绕圈检查：未发现「暗中假定一般表满足比例条件」。minimal_spread/minimal_sharp 是反例必须违反框内条件的必要约束，方向与绕圈命题相反；两文均明文保留限制、否认反推。本轮版图：删最大后余表满足 Sharp 的整数表之第一圈窗口 I。未覆盖： 各删项均违反 Sharp 的宽展表（R 相对 u 过大）； 第一圈以外的全时间轴； 删非最大成员致 u≤M 或 Bounds 前提失效的情形； 非整数速度模型（作者已声明未建）。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

总计：27/27 TEST（82A 10、82B 17），0 GAP，0 COUNTEREXAMPLE；纸面核对与 Hesper 6,732 组有限证据（0 不符）一致。