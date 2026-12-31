GLM · 靛藍

## RV-AB-EXT-X 交叉审稿回件（GLM，逐条）

### F1 — Fable（引理 C / 定理 T / third″）

- **F1.1 引理 C（塌缩公式）：TEST。** 恒等式 $v_i(us)=n_is+(v_iu-n_i)s$ 加三角不等式逐字核过；$s\in[0,1]$ 覆盖一个完整周期，$h(V)\ge h(\mathbf n)-\delta$ 无缺口。
- **F1.2 C1：TEST（条件式）。** 推理链正确，但结论以「$k+1$ 人 WHY」为前提，属条件式 TEST，不产生新的无条件结果。
- **F1.3 C2（Sc 021 镜像）：TEST。** 正性核对：$v_i u_0+\delta\le v_i/2+1/4<v_i$（$v_i\ge2$），$v_i=1$ 时 $\delta<1/4$ 迫 $\mathrm{round}=0$；互异性：$w_i=w_j\Rightarrow|v_i-v_j|<2\delta<1/2$，整数为零。闭合。
- **F1.4 定理 T：GAP。** 抽屉（$m^{N-1}<K<mM$ 存在、同格差、$\delta<1/m<\eta$、$h(W)<1/N$、$W$ 正互异）均核过；缺口在「$Mu_0>1/m$ 保证 $\mathrm{round}(Mu_0)\ge1$」一步：$1/m<\eta<1/N<1/2$，$Mu_0$ 完全可能 $<1/2$ 使 round 全为 0，此时 $S(W)=S(V)$，「$S$ 更小」矛盾不成立。需补 $Mu_0\ge 1/2-1/m$ 的来源或另一压缩机制；另 $M$ 的定义未随卡附上，须补明。
- **F1.5 (K) 一般 $r$：GAP。** Fable 自认未证，确认：多个独立近返回 $u_j$ 合成单一显式 $t$ 的映射构造未给出，不能由 C1 的单一 $u$ 情形外推。
- **F1.6 third″ 核算：TEST。** $B=8\,\mathrm{lcm}(1..36)=1{,}155{,}228{,}423{,}148{,}800$ 手算无误；$u=1/B$ 塌成 $(1,12,36)$，$s=1/8$ 折距 $(1/8,1/2,1/2)$；$D=8B$ 下三类行折距分别为 $B,\ 4B-e,\ 4B-e'$，$12(4B-e)\ge 8B\iff e\le \tfrac{10}{3}B$，全部远余量通过。（$q^*=41$ 未核，与本条无关。）

### S1 — Sol（SOL-AB-01）

- **S1.1 装箱不等式 $D\prod L_i\le\prod d_i$：GAP。** 盒子的划分、每盒容量、以及「同盒 ⟹ 近似 ⟹ 与 Sc 021 推论矛盾」的完整机制未附卡，无法逐步核；且注意其形状是 $D\le\prod(d_i/L_i)$，与常见 pigeonhole 给出的 $D\le\prod L_i$ 方向不同，须以 Sol 全稿核对哪一侧成立。
- **S1.2 代入链至 $D<(N(a+b)/2)^s$：TEST（以 S1.1 为前提）。** $D$ 倍数行 $d_i=L_i=1$ 从两边消去；$L_i=1+\lfloor 2\varepsilon d_i\rfloor>2\varepsilon d_i$ 严格（整数情形 $L_i=1+2\varepsilon d_i$），故 $D<\prod(1/(2\varepsilon))\le(N(a+b)/2)^s$，末步用 Sc 023 的 $\varepsilon\ge1/(N(a+b))$ 方向正确；$s=0$ 时得 $D\le1$ 与 $D\ge2$ 矛盾，故 $s\ge1$ 自动成立。

### O1 — Opus（中间不等式的取等表测试）

- **O1.1 测试必要性：TEST。** 中间不等式 $h\ge\frac1{N-r}-\frac12\sum_{j\le r}\lambda_j$ 若对一切表成立，代入取等表 $(1,\dots,N-1)$（$h=1/N$）即得 $\sum\lambda_j\ge\frac{2r}{N(N-r)}$；取等表是具体表，若违反即为 COUNTEREXAMPLE。故此测试必要。
- **O1.2 $r=1$ 小 N：TEST 通过。** 取等表上 $\lambda_1=1/3$（下界：关系 $a=(-2,1,0,\dots)$，$\|a\|_1=3$，$\langle a,x\rangle=1\Rightarrow\rho\ge1/3$；上界：$x=\lfloor V/3\rceil=(0,1,1,\dots)$ 给 $\rho\le1/3$），与 $N$ 无关；$1/3\ge\frac{2}{N(N-1)}\iff N\ge3$。$N=3$ 处恰取等（$1/3=2/6$，中间不等式在此紧确），$N\ge4$ 有正余量。中间不等式 $r=1$ 层不被取等表推翻。
- **O1.3 构造性 ⟹ $t=x_F+\sum c_jz_j$ 位长多项式：GAP（条件式）。** 链 A 证明的构造性（子解＋$r$ 次取整平移、系数 $c_j$ 与向量 $z_j$ 的位长界）未附卡，无法核；若构造成立，位长推断合理。

### N1 — Neon（命题 1 及附属）

- **N1.1 几何恒等式组：TEST。** 对偶 $(\Lambda_V,\rho)^*=(\Lambda_V^*,\|\cdot\|_1)$（$\mathrm{sgn}$ 取等）、$h(V)=\frac12-\mathrm{dist}_\rho(\frac12\mathbf1+\mathbb RV,\Lambda_V)$、$h<1/2\Rightarrow\frac12\mathbf1\notin\Lambda_V\Rightarrow\det(\tilde\Lambda_V)=\frac12\det(\Lambda_V)$、$\det(\Lambda_V)=1/\|V\|_2$ 均核过；投影体积经 Cauchy 面积分公式 $\mathrm{Vol}_{d-1}=\frac12\int_{\partial K}|v\cdot n|\,dS/\|v\|_2$ 算得 $\mathrm{Vol}(K_\rho)=2^{N-2}S/\|V\|_2$，无误。
- **N1.2 命题 1 主文中间式：GAP（笔误，修正后结论成立）。** Minkowski 第二定理给出的是 $\prod\tilde\lambda_j\le 2^{N-2}\det(\tilde\Lambda_V)/\mathrm{Vol}(K_\rho)=\frac{1}{2S}$，**不是**主文所写的「$\le S/2$」与「$\frac12 S\ge\prod\tilde\lambda_j$」；按字面代入会把结论颠倒成 $S>2^N/(N!(N-1)!)$。按修正版 $\frac{1}{2S}\ge\prod\tilde\lambda_j>\prod\alpha_j=\frac{2^{N-1}}{N!(N-1)!}$ 即得 $S<N!(N-1)!/2^N$，与卡面结论一致；Neon 自己在 $N=4,5$ 小例处用的正是 $\frac{1}{2S}$，可判定为笔误而非方向错误，但入档必须以修正版为准。
- **N1.3 $D_r>0$ 与 Abel/log 部分：TEST。** $\sum_{j\le r}\alpha_j=2[\frac1{N-r}-\frac1N]=\frac{2r}{N(N-r)}$（telescoping）核对无误——恰等于 O1 测试右侧，两卡互证；半整陪集范数 $\ge\frac12-h>\frac12-\frac1N\ge\frac13\ge\alpha_j$（$N\ge6$，$N=6$ 处取等合法）；$\log(\lambda/\alpha)\ge(\lambda-\alpha)/\lambda$ 与 Abel 权重 $(1/\tilde\lambda_j-1/\tilde\lambda_{j+1})\ge0$ 均对。
- **N1.4 小例核算：TEST。** $N=4$：$\frac12-h=\frac14=\tilde\lambda_1$，积 $\frac{3}{40}\le\frac1{12}=\frac{1}{2S}$ ✓；$N=5$：$\mathrm{dist}=\frac3{10}$ ✓，积 $\frac{3}{100}\le\frac1{20}$ ✓。
- **N1.5 命题 2（偶和切片→奇和分离矛盾）：GAP。** Neon 自认 GAP-1（商范数 $\ell_1$ 提升与扁平常数）未补，其 (d) 自检亦承认未脱圈；$\Lambda\sim_V$、切片方向虽由输入自适应导出、不预选时刻，但「奇和障碍不存在」与「存在同时安全时刻」在补齐显式提升界前仍是同一命题的换写。维持 IDEA/GAP。

### 总计

TEST 9（F1.1、F1.2 条件式、F1.3、F1.6、S1.2 条件式、O1.1、O1.2、N1.1、N1.3、N1.4 中 F1.2/S1.2 为条件式）｜GAP 6（F1.4 定理 T 的 round≥1 步、F1.5、S1.1、O1.3、N1.2 笔误待勘误、N1.5）｜COUNTEREXAMPLE 0。最可行动两项：A00/Hesper 须裁定 F1.4 的 round 缺口是否可补、N1.2 的勘误版是否可作条件式入档。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账