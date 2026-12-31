GLM · 靛藍

（回件：RV-A00R-SUPP-WFZB-GLM.md）

**1.** 依卡不评。

**2. TEST（第六支对原族失败）。**
理由：N≤4N 故 N∣H，于是 gcd(N,H)=gcd(N,2H)=N≠1，H、2H 不能进 W，只能走 N·U j（N∣H、N∣2H，可行）。行 1：N≥6 时 N·U j=1 不可能，必须进 W（gcd(N,1)=1 合规）。普通高行 ≡1 (mod N)：gcd(N,·)=1 且 N∤，必须进 W。末行 X≡r (mod N)；由 N∣H 与 gcd(r,H)=1 得 gcd(N,X)=gcd(N,r)=1，故 N∤X，不能走 N·U，必须进 W。以上值两两互异，r≥1+(N−5)+1=N−3。条件 2r<N 要 r≤(N−1)/2，但 N≥5 时 N−3≥(N−1)/2，即 2r≥2(N−3)≥N，违反。另核 r 构造：v₂(H)≥2，P 为奇部且 3∣P。P≡1(mod4)：r=2+P≡3(mod4)、≡2(mod3)；H 的奇素因子整除 r 则整除 2，故 gcd(r,H)=1；v₂(1+P)=1，故 gcd(r−1,H)=2。P≡3(mod4)：r=2+3P 同理（奇素因子整除 r 则整除 2，整除 r−1 则整除 1；1+3P≡2(mod4)）；0<r<H 由 H≥4P>3P+2。均成立。

**3. TEST。** (a) h_i∣g，除法精确；2(g/h_i)≤N·cap i 两边乘 h_i 得 2g≤N·h_i·cap_i。(b) g∣H：整除 H、2H；此时 NH≡0 (mod g)，高行≡1、X≡r (mod g)，g∣r 与 gcd(r,H)=1 矛盾（g≥2），恰两行。g∤H 但 g∣2H：g 必偶，高行与 X 皆奇，仅 2H 一行。g∤2H：两条普通高行共素因子 p ⇒ p∣(j−i)NH；若 p∣NH 则行≡1 (mod p) 矛盾，故 p∣(j−i)，而 1≤j−i≤N−5<4N ⇒ p∣lcm(1..4N)∣H ⇒ p∣NH，再矛盾；故高行两两互质，g 至多整除其中一条；末行与一条高行共因子即达两行上限，再共第二条违反互质；{H,2H,X} 组合被 gcd(r,H)=1 排除。漏网 g（同时整除 X 与一条高行）仍在“至多两行”内，不影响。(c) W j 为单值，互异速度不能共用同一 j，故 r≥N−3。(d) 每个散行贡献 h_j·cap_j≥2g/N，Σ≥(N−3)·2g/N；N≥6 时 ≥g，N=6 取等 g，仍违反严格 Σ<g。Step 对该族失败。

**4. TEST（grid_time 逐式）。** cell_ok：恒等式 (gq+e)%(Ng)=g(q%N)+e 成立（gN⌊q/N⌋≡0；g(q%N)+e≤g(N−2)+(g−1)<Ng，用 e<N≤g）。下界 g(q%N)+e≥g·1；上界 Ng−g(q%N)−e≥2g−e≥g+1。Lean 的 h、l 乘 hi、lo 后配 f、en、ng 由 omega 闭合，正确。near_one：A(gq+1)=gAq+gb+e=g(Aq+b)+e，纯分配律；e:=A−g·b 的 0≤e<N 来自 Grid 的 g·b≤A、A<g·b+N。cell_ok 以 q:=Aq+b 施用后 rw [r]，unfold ok 后 D=Ng=N·g≤N·min 成立。grid_time 第一支：A(gu)%(Ng)=g(Au%N)（同恒等式取 e=0），条件 ⇔ 1≤min(Au%N, N−(Au%N))，由 0<Au%N<N 两端均 ≥1，即 N·min≥N。此支调用了未照录的 WhyTwo.scale，核心等式纸面已核、重放无 sorry/自设公理，记 TEST。

**5. TEST（Grid 排除原族）。** 每行须 ≡0 或 1 (mod g)。若 H≡1 则 2H≡2，需 g∣2 或 g∣1，与 N≤g、N≥6 矛盾；其余组合皆推出 g∣H。末行 X≡r (mod g)（g∣H），需 g∣r 或 g∣(r−1)：前者配 gcd(r,H)=1 仅 g=1；后者配 gcd(r−1,H)=2 得 g≤2<N。矛盾，Grid 失败。r 构造已核于第 2 项。

**6. TEST。** weak_table：(N(s+1)−1)q·v_i ≤(e 乘 v_i)…(fit 乘 Nk+1)… ≤(Nk+1)q·v_j，den 保证 q>0 可消，得 Weak。weak_contact：归纳命题 e：凡 Hit R i k 有 (Nk+1)d≤N·a·v_i。init：safe i 0 第二支 N·a·v_i+d≤0 不可能。step：safe j (l+1) 取第一支即成；否则 h′:N·a·v_j≤(N(l+1)−1)d，与 ih、weak 串成 N·a·v_j·v_i ≤(N(l+1)−1)d·v_i ≤(Nk+1)v_j·d ≤N·a·v_i·v_j，两端相同故全链取等，消正因子得两式取等，bad ⟨…⟩ 直接构造 Touch 见证。末端用 v_i≤2k 与 2a≤d 得 (Nk+1)d≤Nk(2a)≤Nk·d，与 +d 严格矛盾，omega 闭合。核“第一条右端>t 的弧”：Lean 版为“所有可达位置满足 ≤，交接处等号同时成立时输出 Touch”，与纸面一致；Touch 是存在可达接点，“固定路上首个接点”确属纸面，Lean 未证。

**7. TEST。** weak_no_smaller：第一支若 k·d≥a·v_i，则 (Mk+1)d≤M·a·v_i≤M·k·d ⇒ d≤0 矛盾，故 k·d<a·v_i，乘 N−M>0 并拆 N=M+(N−M) 得 (Nk+1)d<N·a·v_i；第二支对称得 N·a·v_i+d<N·k·d。于是严格安全点经 weak_contact 得等号 Touch，omega 排斥。no_compression：Lean 收的是“弱解+Finish+M<N+AllWin M r+覆盖短表 ⇒ False”，经 half 得 a,d 对 w 安全、经 covers 转到 v（rw [h]; exact s j）后套 weak_no_smaller。正文“去重后 r≤N−2、M=r+1<N”为纸面：Lean 未做去重计数、未证 r 的界、未证 AllWin M r 可由极小性导出。

**8. TEST。** keep_cut：w=v 取 stop.1；w≠v 时若 2c_i≥w_i，则 ⟨i,c_i,hits i,bad⟩ 为 w 的 Finish，配 legal 得 ¬Win N w，与 min.2 矛盾。lower_legal：(a,b) 项用被压等式的严格式 t 乘 v_i>0 得严格，再接 fit 乘 Nk+1 的 ≤，链保严格；其余项 e 乘 v_i 得 ≤、other 乘 (Nk+1)>0 得严格；末尾 mul_right_comm + lt_of_mul_lt_mul_right 消 q>0。乘法链正确。

**9. TEST。** critical_floor 即 keep_cut∘lower_legal，S:=Lower 与 e.stop/e.hits 型别吻合，结论即 (10)。critical_change：反设 q_ab·w_b<p_ab·w_a，则全对严格，table_legal 得 Legal N w (Table)；Finish v (Table) 经 le i 与 v_i≤2k 合成 Nat.le_trans (le i) u : w_i≤2k，finish_no_win 给 ¬Win N w，与 min.2 矛盾。界线：(10) 需 other（除 (a,b) 外全严格）；w⁰ 只满足全体弱式 (7)，other 不成立，Lean 以显式前提划界，与正文一致。

**10. 逐项判定。** (a) Cover N 是待证目标而非前提；§3 对 Branch、Step 的排除是对该定义的 COUNTEREXAMPLE 靶，合法。exists_of_cover 未照录，按名应为"Cover⇒∀m<N 有解"，方向合法。(b) reduced 的 ih 是按行数 m 的强归纳假设，合法；但外层须先对更小 m 证 Cover，Cover 目前 OPEN，故属条件式机件，非走私。(c) smaller : AllWin M r 在“N 为极小失败门槛”框架下合法：M<N 无失败，r≤M−1 行向量可 padding 至 M−1 行再限制 a,D——此组装是纸面，但可由极小性诚实导出。(d) Minimal 第二合取是“v 为分量序极小失败向量”，由 ℕ^m 良基性，任一失败向量可降至极小者，合法。四者均非原题换名，未证者仍是 Cover N 本身（§9 GAP）。可驳命题：若有人以“Cover N 普遍成立”为前提，则对 6∣N、N≥6 的 §3 族（Branch 各支与 Step 均失败、而该族仍有显式解 t=1/3+1/(NH)）该前提为假；完整 ¬Cover 的 PROOF 待 A00 裁定。

**11. IDEA。** Step 更细收费：利用 h_i∣g 与散行互异，h_i≥2 的行数受 g 的因子结构约束，或以 cap 整性 ⌈2g/(N·h_i)⌉ 在 N=6 处挤出严格性。§9 GAP：沿 §7 情形二“接点边不成有向环”构造势函数，逐边降级迭代（每轮用 critical_change 强制取等），把单边放宽推向 w⁰；或按 §3 修补对多个例外行试 D3 组合。记 IDEA，不计分。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账