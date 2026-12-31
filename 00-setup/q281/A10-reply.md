# PT019-Q281 — Qwen reply (seat A10)

- Chat URL: https://chat.qwen.ai/c/fbbd9f8c-2d6f-47ba-a67d-358ab84295e1
- Site: chat.qwen.ai (signed in as [redacted] / Chin Sook Ling)
- Chat: NEW chat, title "New chat"
- Model selected: Qwen3.8-Max (Qwen4-Max NOT used)
- Mode: Thinking (ON); Web search: NOT enabled (OFF); no side-by-side/comparison card appeared (single response)
- Attachment: /workspace/work/q281.txt (q281.txt, 8.8 KB)
- Message sent (exactly once): 请按附件 PT019-Q281 复核卡作答（你是席位 A10 Qwen），完整读完附件，用你自己的推理，不联网。
- Reply: "Thinking completed" then full answer; Copy clicked once. The clipboard copy was truncated at 2375 characters (ended mid-sentence at "N≥9 成立"), so the remainder is transcribed verbatim from the rendered page below.

## Reply — markdown captured via Copy (up to clipboard truncation)

# PT019-Q281 非作者复核 · 席位 A10 Qwen

---

## §1 结论与量词

**子时间门槛 1/(N−3) 的来源：** §2 给出一般 k 锚点时子门槛为 1/(N−k)。三锚点时 k=3，︄得 1/(N−3)。X 加参考者人数 = (N−1−3)+1 = N−3，‭和门槛分母一致。‭ **OK**

**严格/非严格两版本的区别：** 非严格版（‖us‖≥1/(N−3)）配合 S≤(3N−2)/2，允许 D=3（K=3 圈）；严格版（‖us‖>1/(N−3)）使 (3) 中 D>3 即 D≥4，︎配合 S≤2(N−1) 用 K=4 圈。两版本的条件与 §4 的 K 值选取完全对应。⁫ **OK**

**最小反例两类：** 若 c≤a+b 且 S≤(3N−2)/2，定理直接给解，︇非反例。若 S≥2(N−1)，R12 §6.⁭4 出口处理。⁠故反例只可能落在 c>a+b 或 (3N−2)/2<S<2(N−1)。第二类中"X 每一个较严可行时间都要卡住等号"：若存在严格通过的子时间，K=4 版即给出解，与反例矛盾。 **OK**

**"X 加参考者只有 N−3 人"：** |X|=N−4，加参考者 = N−3，最小反例论证中此前提合法。 **OK**

---

## §2 端点整数限制（公式 (2)(3)）

**区间 I 的构造：** f_u=⌊us⌋，闭段 [(Nf_u+1)/(Nu), (N(f_u+1)−1)/(Nu)] 正是 ‖ut‖≥1/N 在 (f_u, f_u+1) 内的解集。交集 I 包含 s 于内部（因 1/(N−3)>1/N）。 **OK**

**端点同余式：** L=(Nf_u+1)/(Nu)，A=Nmu → AL=m(Nf_u+1)，故 AL≡m (mod Nm)。R=(N(f_v+1)−1)/(Nv)，B=Nnv → BR=n(N(f_v+1)−1)≡−n (mod Nn)。 **OK**

**A(s−L)≥km/(N−k) 的推导：** s>L 且子门槛 ‖us‖≥1/(N−k) 给出 us≥f_u+1/(N−k)，而 uL=f_u+1/N。故 s−L≥[1/(N−k)−1/N]/u=k/[(N−k)Nu]。乘 A=Nmu 得 A(s−L)≥km/(N−k)。对称得 B(R−s)≥kn/(N−k)。 **OK**

**公式 (2)：** ℓ=N(R−L)≥N·[k/((N−k)Nu)+k/((N−k)Nv)]=kN/(N−k)·(m/A+n/B)。 **OK**

**同一锚点 A=B 时 (3) 的推导：** D=A(R−L) 为正整数（AR、AL 均为整数）。︇D+m+n=N[n(f_v+1)−mf_u] 为 N 的正倍数，︈故 m+n≥N−D。‍由 (2)：D≥k(m+n)/(N−k)≥k(N−D)/(N−k)，化简得 D≥k。⁭ **OK**

**等号条件：** D=k 要求 m+n=N−k（即 q=1）且 s 恰在 u、v 上碰到较严下/上界。此时 n(f_v+1)−mf_u=1，由 Bézout 得 gcd(m,n)=1。不要求端点决定者唯一。︉ **OK**

---

## §3 不同锚点控制两端（长度估计与证明）

**B 与 C 的表达式：** 将 ℓ 写成 hNz+w。‭一般位置：每完整周期贡献 2z，⁠余段至多 min(w,2z) → B=2hz+min(w,2z)。中心端点：首半段仅一侧贡献 min(w,z)，若 w>(N−1)z 则进入下一禁区 → C=2hz+min(w,z)+max(0,w−(N−1)z)。 **OK**

**B≤max(2z, 4ℓ/(N+2))：** h=0 时 B≤2z；︂h≥1 时 B≤2(h+1)z，ℓ≥hNz，比值 2(h+1)/(hN+2)≤4/(N+2)（h=1 取等）。 **OK**

**C≤z+2ℓ/N：** 分 w≤z、z<w≤(N−1)z、w>(N−1)z 三段验证，⁢均成立（第三段用 w<Nz≤N(N−1)z/(N−2)）。 **OK**

**ℓ≤(N−1)z 时 C≤z；ℓ>(N−1)z 时 C≤min{ℓ−(N−2)z, 3ℓ/(N+1)}：** 前者直接由 C 表达式；︉后者第一项扣首段完整安全带，︇第二项为各周期比值峰顶 (2h+1)/(hN+1)≤3/(N+1)。 **OK**

**证明·情形一（至多一位端点 ℓ>(N−1)z）：** 两端合计≤d+2ℓ/N；第三人≤max(2d, 4ℓ/(N+2))。用 3d≤(1−3/N)ℓ 及 d/ℓ≤(N−3)/(3N)，N≥9 验证总和≤ℓ。⁬ **OK**

**证明·情形二（两位皆 ℓ>(N−1)z）：** 两端合计≤min(2ℓ−(N−2)d, 6ℓ/(N+1))。加 4ℓ/(N+2) 时用 6/(N+1)+4/(N+2)≤1（N≥9 验证：81−63−14=4>0）。‌加 2d 时：ℓ≤(N−4)d 用第一界；​ℓ>(N−4)d 用第二界，︅需 (N−4)(N−5)≥2(N+1)，即 (N−2)(N−9)≥0，N≥9 成立（N=9 取等）。 **OK**

---

## §4 同一锚点控制两端

**三角不等式 q≤p+1：** 三锚点半径 1,︇ p, q 满足三角不等式。︃ **OK**

**A 非最快（p≤1, q≤2）：** 另两人合计禁长≤2·4KN/(N+2)=8KN/(N+2)。需 8N/(N+2)≤N−2，即 8N≤N²−4，‬N≥9 成立

*(clipboard copy truncated here)*

## Reply — remainder, transcribed verbatim from the rendered page (from the truncation point)

**A 非最快（p≤1, q≤2）：** 另两人合计禁长≤2·4KN/(N+2)=8KN/(N+2)。需 8N/(N+2)≤N−2，即 8N≤N²−4，‬N≥9 成立（72≤77）。A 自身占 2K。⁯总计≤2K+K(N−2)=KN=段长。 **OK**

**A=W 最快·情形 1（两人中有人两禁区正交）：** 条件给 (N−2)p<KN。由 q≤p+1 得 2q≤2KN/(N−2)+2≤4KN/(N+2)（等价 KN(N−6)≥N²−4，N≥9, K≥3 验证：3·9·3=81≥77）。退回 §3 的 B 界。 **OK**

**A=W·情形 2（各至多一个开禁区）：**

- 连通时需 2S>KN−2。K=3, S≤(3N−2)/2 → 2S≤3N−2，︌不满足 2S>3N−2。⁠排除。 **OK**
- 分离时盖相邻两段需半径>N−1，‎盖三段需>(3N−2)/2。K=3 时分离需 q>N−1 → S≥2q−1>2N−3>(3N−2)/2，矛盾。 **OK**
- K=4, S≤2(N−1)：连通需 2S>4N−2，⁤但 2S≤4N−4<4N−2。‭排除。分离各盖两段需 S>2(N−1)，矛盾。一人盖≥三段需 2q>3N−2，⁢但 2q≤S+1≤2N−1<3N−2（N>1）。矛盾。 **OK**

**K 值选取逻辑：** 非严格版 D≥3 → K=3 配合 S≤(3N−2)/2；严格版 D≥4 → K=4 配合 S≤2(N−1)。 **OK**

**限制对象段：** 第二类最小反例中，︌每一个子时间区间两端只能由 W 控制，⁣W(R−L)=3，m+n=N−3，‭gcd(m,n)=1。等号的时候端点为有理数，⁬实数子解的严格余量附近有有理子解。⁯不漏实数子解。︆ **OK**

**R12 出口（S≥2(N−1)）：** 删 W 后 W 不合格需向两侧走，⁯双失败由 x, y 分别否决。︄各须严格超过 1/[N(N−1)x]、1/[N(N−1)y]，合计严格超过 S/[WN(N−1)]≥2/(NW)，而可用移动仅 2/(NW)。矛盾。 **OK**

---

## 总评

§1 量词与门槛对应正确，⁪严格/非严格两版本的区别及最小反例分类逻辑自洽。⁠§2 公式 (2)(3) 推导完整，等号条件（m+n=N−k、gcd(m,n)=1、Bézout）均成立。§3 长度估计 B、C 及两种情形的不等式在 N≥9 下验证通过（N=9 处 (N−4)(N−5)=2(N+1) 取等，为最紧情形）。⁤§4 两种情形（A 非最快 / A=W）的禁长计算与 K=3、K=4 的选取逻辑一致，︉分离/连通分析无遗漏。‬未发现推导缺口或错误。︅

TEST

*(end of reply; "TEST" is the final line the model emitted on the page)*
