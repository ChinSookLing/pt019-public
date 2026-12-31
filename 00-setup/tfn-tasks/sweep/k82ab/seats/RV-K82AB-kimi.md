Kimi · 梅玫色

**KEY-82A（10 条）**

- `pos_rest`：TEST —— 由 0<u≤v 逐行传递正性，纯引理，无新增假设。
- `first_row`：TEST —— First 两端直接给出 0 圈 Row，row_iff 得 profile 0 ∧ Pass；整数交叉相乘与 I 定义逐项对应。
- `first_safe`：TEST —— 0<a 由 d≤Nua 与 d>0 反推，a<d 由 Na≤NRa≤(N−1)d<Nd，链条完整。
- `left_first`：TEST —— (1, Nu) 的右端条件即 R≤(N−1)u，取等合法，与 (N−1)/N 边界一致。
- `must_exceed`：TEST —— 反设 M≤(N−1)u 则整表落入 Bounds u ((N−1)u)，t₀=1/(Nu) 全表安全与 Full 矛盾，得严格式 (1)。
- `slice_cert`：TEST —— J=[N−1, N+1]/D 的右端包含条件展开后恰为 (N+1)R≤(N−1)²u，即 Ratio 本身；两端 Safe + profile 0 满足 Certified。
- `must_fall_short`：TEST —— 同一圈号 k 严格接两端：NM(N+1)<NkD+D 且 NkD<NM(N−1)+D，消 k 得 M<(N−1)u；严格不可改 ≤（等号时 t₀ 已安全，矛盾提前发生于 (1)）。
- `ratio_stop`：TEST —— 先由 Ratio 推 R≤(N−1)u（经 (N+1) 消去），式 (1)(2) 严格相撞；J 两端分子差 2，2M/D<2/N 的算术与 Lean 重写一致。
- `ratio_safe`：TEST —— ¬Full 经 no_full_iff_safe 得 D3 有理见证，正性与非空前提齐备，未外推时间轴。
- `minimal_spread`：TEST —— 最小反例删 M 后若入框，restore 之 Full 与 ratio_stop 相抵，故必违反比例；仅输出必要不等式，未宣称入框删项存在。

**KEY-82B（17 条）**

- `extends_ratio`：TEST —— (N−1)²u ≤ (N−1)((N−1)u+1)，单向放宽，方向正确。
- `sharp_nonempty`：TEST —— Sharp ⇒ (N+1)R ≤ (N+1)(N−1)u（差为 (N−1)(2u−1)≥0），窗口非空的必要条件成立。
- `lap_bounds`：TEST —— 带余除法标准式；分子减一使 M+u=(k+1)Nu 取等时落入左支上界等号，距 k+1 恰 1/N，合法。
- `left_pass`：TEST —— (Nk+1)u≤M 且 M≤(N(k+1)−1)u 合成 Row k，t₀ 处 M 距两侧整数均 ≥1/N，等号由 ≤ 编码保留。
- `exit_bound`：TEST —— else 分支 k=0 时 (N·0+1)u=u≤M 矛盾，故 k≥1、z=Nk−N≥0；ml 由 Nku<M+u 整数化得 (N−1)u+1+zu≤M，再用 R≤(N−1)u 收口至 (Nk+1)R≤(N−1)M。
- `exit_first`：TEST —— (Nk+1, NM) 的 First：左端 M<(Nk+1)u 弱化为 ≤，右端即 exit_bound 结论。
- `picked`：TEST —— 两分支拼合：左支回到 left_first，右支 touch 给 1/N 取等见证；分支条件覆盖无遗漏。
- `pick_safe`：TEST —— M 行由 picked，S 行由 first_safe，逐行拼表无跳行。
- `denominator`：TEST —— d∈{Nu, NM}，Nu≤NM 由 u≤M；0<a<d 由 Safe 结构内含（经 pick_safe），本引理只述 d 侧，声明未越界。
- `sharp_stop`：TEST —— pick_safe 与 full_excludes_safe 直接相抵，无循环。
- `minimal_sharp`：TEST —— 与 minimal_spread 同构，输出反向严格不等式；必要条件定位明确。
- `first_feasible`：TEST —— 窗口非空 ⇒ R≤(N−1)u：d≤Nua 乘 R、NRa≤(N−1)d 乘 u，消公共因子即得。
- `trapped`：TEST —— 两严格式给 |NMa−Nkd|<d 在全窗口成立；只用 First 与两条假设，结论严格限于 I。
- `pick_complete`：TEST —— 窗口内完备性：反设 (N·lap+1)R>(N−1)M 则 trapped 与见证点的 Pass_M 矛盾；等价式只对 I 声明，无全域误用。
- `beyond_window`：TEST —— M₀=(N−1)u+1、k=1：Nu<M₀+u 且 (N−1)M₀<(N+1)R 即 ¬Sharp，全 I 严格陪伴；不依赖 S 的 Bounds，不越窗发言。
- `sharp_iff`：TEST —— 正向由 picked/pick_safe（实际只需 M≥u，量词写 M≥R 是为了反向干净）；反向先用 all R 得 First 进而 R≤(N−1)u，再以 M₀≥R 代入 beyond_window 收口；充要仅限 I 与 ∀M≥R。
- `pick_original`：TEST —— perm_cons_erase 还原任意原表位置，行覆盖不变。

**六项重点**

1. 82A 的 (1)(2) 双严格式：推导链完整，R≤(N−1)u 由 Ratio 先行导出，J⊆I 的右端包含恰为 Ratio 本身，无暗设。取等合法、严格不等式不可放宽的结论正确。
2. sharp 反向 M₀=(N−1)u+1：先由 all R 取得 R≤(N−1)u 保证 M₀≥R，再以 ¬Sharp 直接给出 trapped(k=1) 的两条严格式，构造闭合。
3. pick 的 k=⌊(M+u−1)/(Nu)⌋：减一正确保留 M+u 为 Nu 倍数时的左端取等（M=(N(k+1)−1)u 时距 k+1 恰 1/N），k=0 必走左支，无边界漏洞。
4. 范围：未发现任何"全时间轴充要"表述；sharp_iff、beyond_window、pick_complete 均显式限窗，(4,7,11,16,21) 标注"I 失手但 1/6 窗外通过"，方向诚实。
5. 压力表：仅 (7,8,15) 入框——验算 N=4：(N+1)R=40≤63（A）且 ≤66（B），回传 1/28=左端，一致；其余五张作者称 I 为空，其中 (11,72,83) 可验（R=72>33=(N−1)u），V8、third″、九人表、六人表参数在本包外，凭项目旧档与 Hesper 复核采信；此为收窄声明而非扩张声明，风险低。样本算术自洽：81,589−75,935=5,654，88,940+37,017=125,957，88,940−81,589=7,351。
6. 绕圈检查：全部结论以 Ratio/Sharp 为显式假设，未暗设"一般表满足比例条件"；minimal_* 两条只给最小反例的必要不等式，未宣称入框删项存在，故不构成归谬闭环，无绕圈。本轮版图：第一圈窗口 I 上的精确判据（Sharp ⟺ ∀M≥R 窗内有解）及 Sharp/A ⇒ ¬Full；漏版：框外表格的全局判定（含压力表之五与 37,017 张窗内无解样本）、I 外时间轴、以及 WHY 所需的"最小反例必有入框删项"——此口仍 OPEN，作者已自标。

总计：27/27 TEST（KEY-82A 10/10，KEY-82B 17/10+7=17/17），纸面逐条复核与 Hesper 两遍重放一致，不代替 DeepSeek 技术核验 ｜ 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账