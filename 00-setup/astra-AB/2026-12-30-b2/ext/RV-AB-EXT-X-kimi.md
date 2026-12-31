Kimi · 梅玫色

**F1（Fable）**
- 引理 C：TEST。恒等式 $v_it=n_is+(v_iu-n_i)s$ 加三角不等式，逐步核对无误；整数表的 $\sup_{s\in[0,1]}$ 即全局 $\sup$，$h(V)\ge h(\mathbf n)-\delta$ 成立。
- C1／C2：TEST（条件式）。C1 把 $k+1$ 人 WHY 明写进前提；C2 取 $u=1-u_0$、$w_i=v_i-\operatorname{round}(v_iu_0)$，正性与互异（$\delta<1/4$）论证成立。
- 定理 T：TEST。抽屉（$K=m^{N-1}+1<mM$）、$Mu_0>1/m$ 且 $\lVert Mu_0\rVert<1/m\Rightarrow\operatorname{round}(Mu_0)\ge1$ ⇒ max 行严格降、其余行不降 ⇒ $S(W)<S(V)$，及 $h(W)\le h(V)+\delta<1/N$，逐步核对成立。唯一隐含步：$N\ge3$ 时 $\eta\le1/N\Rightarrow m\ge4\Rightarrow\delta<1/4$（C2 互异性阈值），建议存档补一句；$N=2$ 无反例，定理空虚成立。
- third″ 核算：TEST。手算复核：$B=8\operatorname{lcm}(1..36)$ 数值吻合；$\mathbf n=(1,12,36)$ 在 $s=1/8$ 折距 $(1/8,1/2,1/2)$；$D=8B$ 下三行余量 $12B$、$48B-12e$、$48B-12e'$ 全过，间隙 $1/8>1/12$。证书 $t=1/(8B)$ 有效；分母 $8B$ 对 $q^*=41$ 无贡献（作者已自注，不碍 TF 存在性）。
- (K) 一般 $r$：GAP。多个独立短向量各有 $u_j$ 的投影构造未证，作者已自标，维持 OPEN。
- V8／取等表压测：TEST。$v_{\min}=1$（或 2）迫使 $u$ 退化，恰说明塌缩在极值表上必须失效，与 C1 不冲突。

**S1（Sol）**：TEST（条件式）。
- 链式推导核对：$\varepsilon\mapsto1/(N(a+b))$ 方向正确（$L_i$ 随 $\varepsilon$ 单调，用下界只削弱左端）；$1+\lfloor x\rfloor>x$ 逐项得 $d_i/L_i<N(a+b)/2$，故 $D<(N(a+b)/2)^s$ ✓。
- 关键依赖：装箱不交性由「最小反例满足 Sc021 推论」保证，卡上只点名未展开——该前件已签则全链成立，未签部分随前件挂起。
- 附注：$d_i=1$ 行因子为 1 需 $N(a+b)>2$；离开最小反例前提该不等式不成立（手算 $V=(1,2)$、$D=4$ 得 $24\le8$ 假），与「不交性来自前提」自洽，非反例。

**O1（Opus）**：
- 测试必要性：必要，但仅是否证性筛子。取等表 $h=1/N$ 是链 A 中间不等式的极值情形，$\sum_{j\le r}\lambda_j\ge 2r/(N(N-r))$ 是其直接推论：违反即推翻链 A，通过则不证明任何东西。值得作为廉价证书保留。
- $r=1$ 小 $N$：通过。手算取等表商格 $\lambda_1=1/3$（$c=(0,1,1,\dots)$ 配 $\tau=1/3$ 达到；下界 $\min_\tau\max(\tau,\operatorname{dist}(2\tau))=1/3$ 匹配）。阈值 $2/(N(N-1))$：$N=3$ 恰好取等（$1/3=1/3$，说明 $\alpha_1$ 形状不可再改进），$N=4$（$1/6$）、$N=5$（$1/10$）有富裕。
- 「构造性 ⇒ 显式 $t=x_F+\sum c_jz_j$、位长多项式」：IDEA（条件式）。蕴含方向合理，全部价值系于「链 A 中间不等式构造性」这一未证前件，与 D12a 绑定。

**N1（Neon 命题 1）**：TEST（前件依赖见下）。
- 逐步核对：Cauchy 投影公式 $\operatorname{Vol}(K_\rho)=2^{N-2}S/\lVert V\rVert_2$ ✓；$\det(\Lambda_V)=1/\lVert V\rVert_2$（本原 $V$）✓；指数 2 超格行列式减半（$2\cdot\pi(\tfrac12\mathbf 1)=\pi(\mathbf 1)\in\Lambda_V$，$h<1/2$ 保证陪集非平凡）✓；Minkowski 第二定理得 $\prod\tilde\lambda_j\le1/(2S)$（网页抓取的「$\frac12S$」按结论方向应读作 $1/(2S)$）✓；半整陪集范数 $\ge\frac12-h>\frac13\ge\alpha_j$（$N\ge6$ 且 $h<1/N$ 严格，含 $k=1$ 边角）✓；log 凹性加 Abel 分部求和得 $\prod\tilde\lambda>\prod\alpha=2^{N-1}/(N!(N-1)!)$ ✓；合流 $S<N!(N-1)!/2^N$ ✓。
- 前件：链 A 中间不等式需对 $1\le r\le N-2$ 全部成立（case 1 用到）；若链 A 只签到个别 $r$，超出部分转 GAP，请 A00／Hesper 核对签位。
- 附注：指数 2 超格只把链 A 常数再砍半，阶不变；小例 $N=4$（$3/40\le1/12$）、$N=5$（$3/100\le1/20$）相容。命题 2 方向维持 GAP（作者自标 GAP-1 未脱圈）。

**总计**：F1 引理 C／定理 T／third″ 均 TEST，(K) 留 GAP；S1 条件式 TEST，装箱不交性随 Sc021 推论签位；O1 测试判定为必要且 $r=1$ 通过（$N=3$ 取等），显式构造留 IDEA；N1 命题 1 TEST，挂链 A 全 $r$ 签位。四件均无 COUNTEREXAMPLE；一般存在性与 TFN_Final_named 维持 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账