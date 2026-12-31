GLM · 靛藍

1. **Lean 34 条：TEST。** 两遍重放 rc=0、逐字相同；我方纸面抽查 `fold_of_add_mod`（含 q=0 边界）、`fold_shift`、`top_shift_dup`、`consec_pass`/`consec_big` 的 omega 条件链，无洞；`#print axioms` 无 `sorry`/`native_decide`/自定义 `axiom`，decide 证书零公理依赖。两张取等表的 allFail 9 / allFail 15 直接 Lean 证明「+N 不能减为 +(N−1)」。

2. **加法型 K−ν 反例族：TEST（族的一般证明为纸面，三实例有 Lean 证书）。** 逐步核对：q<p0 的素因子幂指数 ≤ u 中指数（由「最大幂 <3p0」定义保证 p^{f}≥p^{e+1}≥3p0 矛盾）✓；q<3p0 且含素因子 p≥p0 时只能是 p 或 2p（p²≥p0²>3p0，p0≥5）✓；q=p 情形 v 通过 ⇒ x∈[p/3,2p/3] ⇒ ‖2x‖_p≤p/3、取等需 3|p ✓；q=2p 情形需 x=p/3 或 2p/3 非整数 ✓。ν=p0 与 p0∤uv 成立。「不存在 K(N) 使 q*≤ν+K」成立。

3. **q*≤Nν 在 N=4 的反例：TEST。** (11,72,83)：手核 ν=5（2,3,4|72；5∤任一行）；a=11 对 23 余数 6,10,16（fold 6,10,7），4·fold≥23 全过 ✓；allFail 23 为 decide 证书。q*=23>20 推翻 q*≤Nν ✓。

4. **N=3 上界一 q*≤3ν：TEST（纸面）。** 关键步核对：gcd(u/g, 3ν/g)=1 由 g 在每素数处取最小指数自动成立（若 exp_u>exp_g 则 exp_g=exp_{3ν}）✓；gcd(vQ,3ν)=Q·gcd(v,g)=Q 因 g|u、gcd(u,v)=1 ✓；[ν,2ν] 含 ν+1≥Q 个相邻整数 ✓；等号经 D3 取等合法 ✓。Q=2 情形 [2/3,4/3]∋1 ✓。

5. **N=3 上界二 q*≤v+3：TEST。** d≥2：差碰撞在 Lean（`fold_collide_diff`），gcd(u,v−u)=1 保证模逆存在、⌈d/3⌉ 折距 ≥d/3（d≥2）✓；d=1、u≥9：`consec_pass`/`consec_big` Lean 覆盖 ✓；u≤8 八张 decide ✓；等号仅 (5,6)（9=6+3），其余七张及 d≥2 情形均严格小于 v+3 ✓。

6. **定理 TS / TS2：TEST。** 归纳语境干净：前提只是子表 V⁻∪{j} 在门槛 1/N 下有长 ≥1/(M+j) 的安全闭区间，来源是 V⁻ 在 1/(N−1) 可解 + 半径转换（手核 M₂δ ≤ 1/(N−1)−1/N = 1/(N(N−1)) ✓，2δ ≥ 1/(M+j₀) ⇔ M+j₀ ≥ N(N−1)M₂/2 ✓）；未把「V 自身可解」放入前提。小 GAP：TS1 的断口长度公式 (NΔ−(u+v))/(Nuv) 未给推导（不进入主链）。

7. **定理 ONE / ONE-a：TEST（条件式）+ 1 GAP。** 常数链自洽：λ=2/(N(N−1)M₂ ⇒ 4/λ=2N(N−1)M₂、ρ=2(N−1)M₂、f 计数 4(N−1)M₂−1 ✓；失败素数必整除某 M−f（‖M‖_q<ρ≤q/2 由 q≥4/λ、N≥2 保证）✓；每 M−f 至多 ⌊(ℓ+1)/5⌋ 个 ≥32 素因子 ✓。条件：第 1 条依赖 FB-9 引理 A1 第 2 条（待签，按 TEST 引用）。**GAP：p_m ≤ 2m log₂ m + 3 未给证明**——仅用 Bertrand 只得 p_m < 2^m，而 ONE-a 的「M ≥ 2m log₂ m+3 ⇒ q*≤M」正是靠这条界，需补 Chebyshev 型论证或改述条件。

8. **MAX+N ⇒ WHY 推导链：TEST。** 去重取 N‘=k+1≤N、除公因子 g（`FB7.primitive_lift`，TEST）、门槛 1/N’≥1/N 方向正确 ✓；反向 WHY ⇒ q*≤2max 引 FB-8 B、C（TEST）✓；故 MAX+N ⇔「WHY 且 q*∉(max+N, 2max]」✓。伪多项式论证成立：q*≤max+N=2^ℓ+N 对位长 ℓ 指数级，与 D12a 的 poly(ℓ) 无关，MAX+N 给不了 D12a ✓。

9. **绕圈检查：TEST。** TS 的 j、ONE 的 q、N3 的 a₀ 均由输入决定；N3 中两行同时满足是先固定行 u 的同余类、再在类内变动 a 取行 v——不构成「一个预先固定的选择对所有行同时成立」；TS2/ONE-a 只用「行数更少的子表可解」，无隐藏前提；未把 WHY 换名（MAX+N 严格强于 WHY，卡自认核心低表零进展，与证据一致）✓。

10. **(R) 证据与状态标注：TEST（计算证据）。** replay.sh 重放一致；MAX+N、NU4、S4 均标 IDEA，无越权状态词；「取等仅两张、差 1 名单」与穷举输出一致（未独立复算，按重放采信）。

总计：TEST 9 组、GAP 2（①p_m ≤ 2m log₂ m + 3 无证明，ONE-a 的定量条件依赖它；②TS1 断口长度公式缺推导，不影响主链）、COUNTEREXAMPLE 0；Fable 提出的两族反例（K−ν、q*≤Nν）经核对成立。MAX+N 维持 IDEA，WHY / D12a / TF-N 维持 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账