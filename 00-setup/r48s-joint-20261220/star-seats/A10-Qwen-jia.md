# Qwen chat answer — PT-019 · R48-S STAR 甲席审读卡

Chat URL: https://chat.qwen.ai/c/6c4bbf3b-6ca9-4abd-941d-b883d726b3b3
Chat title (sidebar): "PT-019 R48-S Star Review"
Model: Qwen3.7-Plus · Mode: Thinking · Web search: OFF
Attachments uploaded: STAR.txt (7.0 KB), RULING.txt (8.4 KB), REVIEW.txt (1.8 KB), peak.py.txt (1.7 KB), PEAK.txt (1.7 KB)

## Prompt sent (verbatim)

PT-019 · R48-S STAR 甲席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA+TEST）
包 PT019-R48S-A00-TWO-RULING sha256 dcef25e1…，SUMS 15/15，A03 重放两次一致；A03 独立精确核 t=3/5 四例：(1,2,3,10) 该点不在父安全集；(1,2,3,6) 该圈可删 2、3；(1,2,3,11) 只可删 2；(2,3,11,14) 该圈无人可删；四列整体都全员可删。
请按 REVIEW.txt「甲席」第 1–4 题（PEAK 反驳三层、STAR §2 边界族与 b、P、uc=b+kD、(R)、§3.1 上界与唯一性、§3.2 两个 s 与同一 t₀）逐题纸笔重推，给首个错式或精确反例。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。反例必须核对其规则前提确实成立，不能把前提失败当成反例。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Answer (verbatim, as shown on the page)

Thinking completed

PT-019 · R48-S STAR 甲席审读卡（A03 Hesper 发）

以下逐题纸笔重推，核前提、不等式方向、取整、量词。未发现错式或反例。

第 1 题：PEAK 反驳三层与边界族 — TEST

四例 t=3/5, q=4, a=3, D=5, m=l=1, 余数域 [1,4]。

V
r_z = 3z mod 5
入口
删 y=3 条件 l·z ≤ (q·d_z−l)·x
删 x=2 条件 l·z ≤ (q·(r_z−m)−l)·y
(1,2,3,10)
(3,1,4,0)
r₁₀=0∉[1,4]，入口不合格
—
—
(1,2,3,6)
(3,1,4,3)
合格，x=2,y=3
z=1: d₁=1, 1≤(4·1−1)·2=6 ✓
z=1: r₁−m=2, 1≤(4·2−1)·3=21 ✓
(1,2,3,11)
(3,1,4,3)
合格，x=2,y=3
z=1: 1≤6 ✓；z=11: d₁₁=1, 11≤6 ✗
z=1: 1≤21 ✓；z=11: r₁₁−m=2, 11≤21 ✓
(2,3,11,14)
(1,4,3,2)
合格，x=2,y=3
z=11: d₁₁=1, 11≤6 ✗
z=11: r₁₁−m=2, 11≤21 ✓；z=14: r₁₄=2, r₁₄−m=1, 14≤(4·1−1)·3=9 ✗

三层分类完全正确：入口失败 / 恰一人可删 / 无人可删。

边界族 q=4：

V₁ = {1,2,4,8}：r=(1,2,4,3)，x=1,y=4。删 y=4 时 z=8 阻挡（8≤3 不成立）；删 x=1 时 z=2,8 均过（2≤12, 8≤28）。✓ 与原文"V₁ 删 1 能过"一致。

V₂ = {1}∪{3,…,2}∪{4,8,17} = {1,4,8,17}（空整数区间略去）：r=(1,4,3,2)，x=1,y=4。删 y=4 时 z=8 阻挡；删 x=1 时 z=17 阻挡（17≤12 不成立）。✓ 与原文"两个方向都卡在边界"一致。

阻挡量：z=17 时 l·z = 17，右端 (q(r_z−m)−l)·y = (4·1−1)·4 = 12，差 17−12 = 5 = D = q²+1−q(q−1) = D+(q−l)·min(x,y) 的严格失败形式。✓

第 2 题：§2 的 b、P、uc=b+kD 及 (R) — TEST

P 为整数： b = [−mz]_D = −mz + kD（k≥0）。
qb − lz = q(−mz+kD) − lz = −z(qm+l) + qkD = −zD + qkD = D(qk−z)。
故 P = (qb−lz)/D = qk−z ∈ ℤ。✓

不等式方向： 强上端条件为 lz ≤ (qu−D)c，其中 u = D−r_z ≥ m+1，c = x。
由 uc = b+kD 得 u = (b+kD)/c，代入：
(qu−D)c = q(b+kD) − cD = qb + qkD − cD。
需 lz ≤ qb + qkD − cD。
因 qb − lz = PD，即 lz = qb − PD，代入得 −PD ≤ qkD − cD，即 P ≥ c − qk。✓

取整上界： 由 u ≥ m+1 得 (m+1)c ≤ uc = b+kD，故 c ≤ (b+kD)/(m+1)。
c − qk ≤ (b+kD)/(m+1) − qk = (b + kD − qk(m+1))/(m+1)。
因 D = qm+l ≤ qm+q−1 < q(m+1)（l<q），故 kD < kq(m+1)，从而
c − qk < (b + kq(m+1) − k − qk(m+1))/(m+1) = (b−k)/(m+1) ≤ b/(m+1)。
因 c−qk 为整数，故 c−qk ≤ ⌊b/(m+1)⌋。✓
从而 P ≥ ⌊b/(m+1)⌋ 是充分条件。

反射 t↦1−t： a↦D−a，r_z↦D−r_z，b = [−mz]_D 不变，P 不变。✓

特例 D=N=q+1, m=l=1： z = pN−b，P = (qb−z)/N = (Nb−pN)/N = b−p。
(R) 为 b−p ≥ ⌊b/2⌋，即 p ≤ b−⌊b/2⌋ = ⌈b/2⌉。✓

第 3 题：§3.1 上界与唯一性 — TEST

设定： h=q−x, H=h+1, ν 为 [H,q] 中最小与 x 互质者，k 为 ν 模 x 最小正逆元。MH < ν。

y=0 不可能： 若 y=0 则 t=j/x，xt=j 为整数，‖xt‖=0。wt = wj/x = Mj 为整数，‖wt‖=0 < 1/N，不安全。✓

gcd(j,x)=g>1 不可能： 此时 x/g ∈ {1,…,q} 且 x/g ≠ x，故 x/g ∈ V。
‖(x/g)t‖ = ‖(j−y)/g‖ = y/g < y < 1/N，不安全。✓

上界推导： 设 t = (j−y)/x，0<y<1/N，gcd(j,x)=1。
v 为 [H,q] 中满足 vj≡1 mod x 的唯一整数（区间长 x，j 可逆，恰有一解）。
v ≠ x（因 xj≡0≢1 mod x）。v ≥ ν（ν 为最小互质者）。
vy < q·(1/N) = q/(q+1) < 1，故 vt 小数部分为 (1−vy)/x，‖vt‖ = (1−vy)/x。
‖wt‖ = M‖xt‖ = My。
min_z ‖zt‖ ≤ min(My, (1−vy)/x)。
等号在 My = (1−vy)/x 时取到，即 y = 1/(w+v)，最小值为 M/(w+v)。
因 v ≥ ν，故 M/(w+v) ≤ M/(w+ν)。✓

ν=MH 不可能： 若 ν=MH，则 gcd(MH,x)=1，故 gcd(H,x)=1。
H ∈ [H,q] 且与 x 互质，故 ν ≤ H。但 ν=MH ≥ 2H > H（M≥2），矛盾。✓

第 4 题：§3.2 两个 s 与同一 t₀ — TEST

设定： Mh < ν < MH，y₀=1/(w+ν), y₁=1/(Mq), t₀=(k−y₀)/x。
0 < y₀ < y₁ < 1/q（因 w+ν > Mq 且 ν < MH ≤ Mq）。

未删行全程不越圈： 对 u≠x，r=[uk]_x ∈ {1,…,x−1}。
ut₀ = (uk−uy₀)/x = A + (r−uy₀)/x，其中 A=(uk−r)/x ∈ ℤ。
us₁ = uk/x = A + r/x（删 w 时 s₁=k/x）。
us₂ = (uk−uy₁)/x = A + (r−uy₁)/x（删 ν 时 s₂=(k−y₁)/x）。
需证 (r−uy)/x ∈ (0,1) 对 y∈{y₀,y₁} 成立：
uy₁ ≤ q·y₁ = 1/M ≤ 1/2。
r ≥ 1，故 r−uy ≥ 1−1/2 = 1/2 > 0。
r ≤ x−1 < x，故 r−uy < x，即 (r−uy)/x < 1。
从而 ⌊ut₀⌋ = ⌊us₁⌋ = ⌊us₂⌋ = A，圈号不变。✓

删 w 时 s₁=k/x： 所有 u≠x 在 s₁ 的小数部分为 r/x ∈ [1/x, (x−1)/x] ⊂ [1/q, 1−1/q]，全强。✓

删 ν 时 s₂=(k−y₁)/x：
ws₂ = w(k−y₁)/x = M(k−y₁) = Mk − My₁ = Mk − 1/q。⌊ws₂⌋ = Mk−1。
wt₀ = M(k−y₀) = Mk − My₀。因 My₀ < My₁ = 1/q < 1，⌊wt₀⌋ = Mk−1。同圈。✓
νs₂ = ν(k−y₁)/x = (νk−νy₁)/x。νk ≡ 1 mod x，故 νk = mx+1。
νs₂ = m + (1−νy₁)/x。νy₁ = ν/(Mq) < MH/(Mq) = H/q ≤ 1，故 1−νy₁ > 0。
且 νy₁ > 0，故 (1−νy₁)/x < 1/x < 1。⌊νs₂⌋ = m = ⌊νt₀⌋。同圈。✓
其余 u≠x,ν：若 r≥2，(r−uy₁)/x ≥ (2−1/2)/x = 3/(2x) ≥ 1/q（x≤q）。
若 r=1（u=ν 或 u≤h），已单独处理或 uy₁ ≤ h/(Mq) < 1，故 (1−uy₁)/x > 0。✓

t₀ 取到上界： ν 在 t₀ 的小数部分 (1−νy₀)/x = (1−ν/(w+ν))/x = w/(x(w+ν)) = M/(w+ν)。
w 在 t₀ 的折距 My₀ = M/(w+ν)。两者相等，故 δ = M/(w+ν)。✓

反射给另一圈： t₀' = 1−t₀，s₁' = 1−s₁，s₂' = 1−s₂，对称性保证同圈性。✓

汇总

题号
状态
1. PEAK 三层 + 边界族
TEST
2. §2 b, P, (R)
TEST
3. §3.1 上界与唯一性
TEST
4. §3.2 两 s 同圈
TEST

四题均通过纸笔重推，未发现错式或精确反例。原文前提、不等式方向、取整、圈号守恒均自洽。

TF-OPEN · WEB OFF · 不上墙 · 不改台账
