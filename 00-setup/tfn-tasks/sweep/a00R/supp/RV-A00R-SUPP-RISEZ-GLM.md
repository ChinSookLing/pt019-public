GLM · 靛藍

**回件名：RV-A00R-SUPP-RISEZ-GLM.md**

---

**1.** 重编与重放由非作者席（A03）负责，本项不评。

**2. §5 种子（scale, seed, pos_pow, region）— TEST**

- `scale`：对 `j = N−30u` 强归纳。若 `N<90u` 收工；否则 `90u≤N`，则 `30·(3u)=90u≤N`，且 `N−90u < N−30u`（因 `u>0`），度量严格下降，`Pow3 (3u)` 由 `.step` 给出。归纳良基、三条件齐全。✓
- `seed`：`y = ⌊2N/(5u)⌋`。下界 `5u·y≤2N` 为 `Nat.mul_div_le`；上界 `2N<5u(y+1)` 由 `div_lt_iff_lt_mul`（`0<5u`）。**手核 y<36**：若 `36≤y`，则 `5u·36=180u ≤ 5u·y ≤ 2N`，而 `N<90u` 给 `2N<180u`，矛盾；Lean 侧 omega 以 `u*y` 为原子链接两式，线性可行。✓ **手核 v**：`y+1, y+2` 中恰一个与 `N+1` 同奇偶，`sides` 三条成立；下界 `2N≤5uv` 由 `2N<5u(y+1)≤5uv`；上界需 `2uv≤N`：由 `5uv≤5u(y+2)=5uy+10u≤2N+10u` 与 `30u≤N`（即 `20u≤N`）得 `10uv≤4N+20u≤5N`。✓ 且 `v≤y+2<38`，与正文 `z₀≤38` 一致（实际 ≤37）。✓
- `pos_pow`：两 case 皆 omega。✓
- `region`：`t=1` 时由 `a` 直接得 `2N≤15z`（右支）；`t≥3` 时由 `b: 6tz≤N` 与 `9z≤3tz` 得 `18z≤N`（左支），`6z≤N` 两支皆有。结论恰为 `¬(N/18<z<2N/15)`，正好覆盖禁入带。✓

**3. plus_four, triple — TEST**

- `plus_four`：Arc 展开后两侧乘 N 的改写（`a,b,c` 三等式）纯交换/结合，`f,g` 消去 N 无需正性（Nat 上 `lt_of_mul_lt_mul_left` 无条件）。`eq : w=dl`：若 `w<dl` 则 `4Nw+4N≤4Ndl`，与 `f` 得 `4N<w+4d`，但 `small` 与 `dn` 给 `4w+16d≤17N`，即 `w+4d≤17N/4<4N`，矛盾。`low : dl<5d`：若 `w+2≤dl` 则 `4Nw+8N≤4Ndl`，与 `f` 得 `8N<w+4d≤17N/4`，矛盾；否则由 `lim` 直接得。于是 `l<4`、`l∈{0,1,2,3}`，`pw` 排除 `l=0`，得 `w∈{d,2d,3d}`。与正文「只剩 3d」一致。✓
- `triple`：hi 支（`18(N+1−2d)≤N`）：`lim : V i+1<5d` 手核——由 hi 得 `36d≥17N+18`，由 cap 得 `4V i≤9N−120`，`4(V i+1)≤9N−116<20d`（`81N−1044<85N+90` 恒真）✓；`ad : 4N+1<4Nd` 由 `d≥2` ✓。lo 支（`2N≤15(N+1−2d)`）：**size 前提手核**——`V i≤(9N−120)/4`，`30d≤13N+15`，`V i+4d≤(239N−1680)/60≤4N` 恒真 ✓，故 `small_mult(K=4)` 适用，`b∈{1,2,3}` 排除后只剩 `Has V (3d)`。band 的书写与两支对应关系正确（小 z 走正移、大 z 走负移）。✓

**4. grow — TEST**

- 归纳良基（Pow3 结构归纳，generalizing z d）。
- 基例 `t=1`：`z∈[2N/5, N/2]`。`clear(2d)`：`2d=N+1−z≤N`、`4d=2N+2−2z≥N+2` ✓；`clear(3d)`：`3d≤9N/10+1.5≤N`（N≥60）、`6d≥3N/2+3` ✓；triple 的 band 取 `Or.inr`（即 `2N≤15z`，由 lo）✓，`pd` 由 `z≤N/2 ⇒ d≥(N+1)/4` ✓。
- 步例：`region` 以 `u`（非 `3u`）作用，故**每个非终点**（含最后一步）的 z 都避开 `N/18<z<2N/15`，无跳带。`clear(2d)` 改用 `6z≤N`：`4d=2N+2−2z≥2N+2−N/3≥N` ✓。`y=3d−S`：`N+1≤3d`（z≤N/2）保证 Nat 减法不截断；`y=(N+1−3z)/2`，`6z≤N ⇒ y≥N/6`、`y<N` ✓，sep 适用；`2y+3z=N+1` ✓。`eq : u*(3z)=(3u)*z` 的改写使 ih 的 lo/hi 与当前 `(3u)z` 对齐 ✓。递归前提 `¬Has V y` 由 miss 提供。三倍步数 = Pow3 有限链，无未证区间被穿越。✓

**5. wide_win, gap_solution, prime_solution, D3 — TEST**

- `wide_win`：`sep→top_band 的 sep` 需 `N≤2b+40 ⇒ N/6≤b`，即 `(N−40)/2≥N/6 ⇔ N≥60` ✓；`d` 的整数性由 parity 保证，初始 `clear d` 用 `z≤N/2` ✓。
- `gap_solution`：回落支手核——`4V i+120≤9N ⇒ 28V i≤63N−840`，需 `≤60N ⇔ N≤280`，在 `44≤N<60` 内成立 ✓。
- `prime_solution`：`forced` 的 `V i+2≤3N`：7B 支 `15N/7+2≤3N ⇔ N≥7/3`；9N 支 `(9N−112)/4≤3N` 恒真 ✓。`sep` 直接由 `paired`（更强，无需 `N/6≤b`）✓。
- `D3`：两支分别归入 `prime_solution` / `gap_solution`，`den_bound` 给 `D≤4N²`，Sample 成员原样传递 ✓。作为较宽完整定理（两高度支合并）投第二票：**TEST**。

**6. transfer, lift — TEST（附一处标注）**

- `transfer`：`eq`（`Nat.mod_mul_mod` + 结合律）✓。同余支直接配 `byres a`；镜射支：`g : a(cw)+au≡0`、`z : (D−a)u+au≡0`，`mm` 两侧各用 `add_mod` 化为 `((D−a)u)%D = (a(cw))%D`，配 `mirror` ✓。
- `lift`：每分母共用 `c`、逐行配不同 `W j`，与正文一致；`nz`：若 `a*c%D=0`，则第 0 行 ok 展开为 `D≤N·min 0 D=0`，与 `a<D` 矛盾（需 `0<m` 取行）✓。
- **L 整除性手核**：四类分母为 `d≤N`、`Nk (k≤N)`、`rNd (r∈{2,3,4})`。`L=12N·lcm(1..N)`：`d∣lcm` ✓；`k∣lcm`、含 N ✓；`r∣12`、`d∣lcm`、含 N ✓。四类皆整除 ✓。
- **标注（防绕圈铁律）**：`matchD` 中「同一 `c_D` 对该分母下所有行同时成立」正是铁律点名的句式；此处它是**显式前提**而非暗用，且对固定输入是有限可判条件（`c` 只需枚举 `[0,D)`，Sample 对有限），故不构成 GAP；但一般的 `c_D` 构造仍 OPEN，正文已如实声明。

**7. signed — TEST**

`Fits` 前提与结论都写在 `natAbs` 表上，与正文「逐行取正、折距不变」一致：`ok` 对 `(a·|v|)%D` 取 min 本身对称，符号不进入。零速度行：`Fits` 含 `Pos (natAbs 表)`，零行被前提排除——这不是漏洞，因为含零行的表本来就不可能 Win（`(a·0)%D=0 ⇒ min=0 ⇒ D≤0`）。定理是条件式的，无遗漏声明。✓

**8. word_zero, prime_zero — TEST**

两证明的骨架均为三步：`assemble`（live 由反证 `no` 提供）→ `cut` 得 `Fits`（或 cap+none）→ `D3`/`prime_win`+`found_win` 得 Win → `sol_no_win` 矛盾。`cut` 的调用形参与 `assemble` 的输出（Sol + 可达行取最低高度）逐字对齐。全程未触及 `Z.lean` 中 `ok` 的内部结构，只经 `sol_no_win`/`found_win` 的接口。无暗用。✓

**9. mid_res, middle — TEST**

- `z : w%S = r·d%S`：`a·w·d = w·(ad) = w(Sb+1) ≡ w (mod S)` ✓。`low`：`min r (S−r) ≥ 2 ⇒ S ≤ 2N ≤ N·min`，与 `bad` 矛盾——**`S≤2N` 恰在此处使用** ✓。`cases`：由 `r<S` 与 `min<2` 得 `r∈{0,1,S−1}` ✓。`r=S−1` 支：`(S−1)d = (S−d)+S(d−1)`（需 `1≤d` 保 Nat 减法，证明已备 `S≤S·d`），模 S 后 `(S−d)%S = S−d`（`d>0`）✓。
- **5/48 手核**：`5·29=145=48·3+1` ✓；禁类 `{0, 29, 19}`（Lean `d=29`，`S−d=19`），与正文一致；ex46 模 48：66→18、79→31、83→35、86→38、87→39、88→40、89→41、90→42、91→43、94→46，小速度无 19/29/0，禁类全避 ✓；最小折回：`5·94=470≡46`，`min(46,2)=2`，余量 `46·2−48=44` ✓（各行 ok 需 `min≥⌈48/46⌉=2`，等价于避开 `{0,1,47}⇔w≢0,29,19`）。`forty_six` 由 `decide` 机器验证，纸面抽查一致。✓

**10. shift_blocked, table46, samples_miss — TEST**

- `shift_blocked` 代数：`(Nj+1)(N+1)=N((N+1)j+1)+1=N·k·r+1`，模 `Nk` 余 1，`min=1`，ok 要求 `Nk≤N` 与 `k≥2` 矛盾 ✓。此论证对**全部** shift 样本统一生效，不依赖计数。
- 计数：unit 45 + plus(r=2,4) 90 + minus(r=3,4) 90 = 225，加 shift 45 = 270 ✓。
- **抽查 5 例（否决行）**：`1/2`：行 2，`(1·2)%2=0`；`93/(92·3)`：行 3，`279 mod 276=3`，`276>46·3=138`；`137/(138·46)`：行 46，`137·46=6302`，`D−r=46`，`6348>46·46=2116`；`183/(184·10)`：行 10，`1830`，`D−r=10`，`1840>460`；`1/46`：行 46，余 0。五例皆否决 ✓。其余由 `table46` 的 `decide` 覆盖，A03 已双次重放核过。✓

**11. 三个前提的性质判定**

- **D3 的 `cases`**：对给定 `(N,V)` 是有限可检条件（`m<N`、`Prime (N+1)`、整除性、`Has V`、sep 皆有界可判）。✓ 非换名。
- **lift 的 `matchD`**：对固定输入有限可判（Sample 有限、`c mod D` 枚举 `[0,D)`），且不引用解的存在性，非换名；但注意它正是「一个固定 `c_D` 对所有行同时成立」的句式，作为显式前提合法，其一般可实现性 OPEN。可驳命题：*存在满足 Fits 的 W 与输入 V，使某候选分母 D 在 `[0,D)` 内无任何 c 完成逐行同余覆盖。*
- **word_zero / prime_zero 的 `cut`**：**这不是有限可检条件，而是把实质难点整体放入前提。** `cut` 说「assemble 产出的每张最低高度 Sol 表都满足 Fits」，而 Fits→Found→与 `sol_no_win` 矛盾，故 `cut` 实质等价于「每张这样的表都有解」的否定路径——归零的内容全部由 `cut` 承担，`assemble/sol_no_win` 只提供对偶管道。它没有把结论（Back 到零）换名，但把等价的重负换名入前提。可驳命题：*存在 `N≥44` 与 `Word N i k P G`，其 assemble 产物 v（可达行取最低高度）不满足 `Fits N v`*（例如某行 `7v>15N` 且 `4v+120>9N`，或违反 missing/sep/整除条件）。此 OPEN 与 Active Case 的「共同方向」核心 OPEN 同源，正文措辞（「有前提的归约」「不把 Fits 当必然性质」）如实，故记 TEST 而非 GAP，但须在台账层面明示：**word_zero/prime_zero 是条件式归约，不是 TF 的推进本身。**

**12. IDEA（不计分）**

- IDEA-1：`region` 的禁带规避只用了 `t∈{1}∪[3,∞)`；若把 3 换成 2（`Pow2`），步长更密、基例更早，但 `z` 每步只翻倍，需要重算 `seed` 的 `y<36` 与 `2uv≤N` 的常数窗口，未必可行。
- IDEA-2：`middle` 的中项判据可试推到非相邻 Farey 对的「隔项中项」（`ad≡±1 mod Q` 之外的 `ad≡±c`，禁类扩为 `±{0,d,Q−d}` 的平移），为 N=46 之外的失手表补候选。

---

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账