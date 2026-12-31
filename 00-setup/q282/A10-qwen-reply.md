# Qwen reply — PT019-Q282 非作者审读 R15 §2、§3

Chat URL: https://chat.qwen.ai/c/47d34d52-6eb6-45fb-a76f-edfa6d012ed0
Model: Qwen3.7-Plus · Mode: Thinking (selected) · Web search: not enabled (not toggled on)
Message sent once; single reply generated (no looping). Reply captured after generation completed.

Verbatim reply text (KaTeX display math for 项3 appears in the page text twice — rendered and as source — shown once below):

Thinking completed

PT019-Q282 非作者审读 R15 §2、§3 逐项判定

§2 前提复核
前提条件：N≥15，三锚点 x<y<W，p=W/y，q=W/x，q−p≤1，(3N−2)/2<p+q<2(N−1)，W/N、W/(2N)∉V。

项1：OK ✓
理由：u∈X 非锚点 ⇒ Nu 整除某 v'∈V。若 v' 仍非锚点，则 Nv' 整除某 v''∈V。由 N≥2 且速度为正整数，v''≥Nv'>v'，链严格递增。V 有限，链必终止于某锚点 w，且 Nu∣v'∣…︋∣w，故 Nu∣w。推理无漏洞。

项2：OK ✓
理由：
- p>3 ⇒ y=W/p<W/3 ✓
- q−p≤1 且 p+q<2(N−1) ⇒ 2q≤p+q+1<2N−1 ⇒ q<N−1/2 ⇒ x=W/q>W/(N−1/2)>W/N ✓
- 对 u∈X，Nu 整除某锚点。︅若 Nu∣W，因 W/N∉V 且 W/(2N)∉V，故 Nu∉{W, W/2}，作为 W 的真因子且非半，︂必 Nu≤W/3。若 Nu∣x 或 Nu∣y，⁤则 Nu≤x<y<W/3。故 ∀u∈X, Nu≤W/3。
- u≥1 ⇒ N≤Nu≤W/3 ⇒ W≥3N ✓

项3：OK ✓
理由：s₀=A/(NW)=(2N²+1)/(NW)。对 u∈X，u≤W/(3N)，故
u⋅s₀ ≤ (W/3N)·(2N²+1)/(NW) = (2N²+1)/(3N²) = (2+1/N²)/3
验证 (2+1/N²)/3 ≤ 1−1/N ⟺ N²−3N−1≥0，⁯N≥15 时成立（225−45−1=179>0）。‬ 故 Au<NW，即 Au mod NW = Au。合格条件 N·min(Au, NW−Au)≥NW 中，NW−Au≥W 自动满足（因 Au<NW/N·N 量级），唯一失手条件为 Au<W（下侧失手）。失手集 B={u∈X: Au<W} 正确。

项4：OK ✓
理由：
- x·s₀=(2N²+1)/(Nq)，由 q<N−1/2 得 x·s₀ > 2(2N²+1)/(2N²−N) > 2+1/N（化简得 3N>0）✓
- y·s₀=(2N²+1)/(Np)，由 p>(3N−4)/4 得 y·s₀ < 4(2N²+1)/(N(3N−4)) = 4(2N+1/N)/(3N−4) ✓
- 末不等式 4(2N+1/N)/(3N−4) ≤ 3−1/N ⟺ N²−15N≥0，⁯恰需 N≥15（N=15 取等）✓
- W·s₀=A/N=2N+1/N，W·s₀ mod 1 = 1/N，N·min(1/N, 1−1/N)=1≥1，等号合格 ✓
- x,y 的相位落在 (2+1/N, 3−1/N) 内，距两端均 >1/N，合格 ✓

项5：OK ✓
理由：P∤v 时，k·v/P mod 1 取 e=P/gcd(P,v) 个等距值，间距 1/e。安全域为 [1/N, 1−1/N]（单段闭弧，长 1−2/N），其补（失手域）为两段开弧总长 2/N。e 个等距点在任一长 L 区间内至多 ⌈Le⌉ 个；等价地，安全域（单段长 1−2/N）至少含 ⌊(1−2/N)e⌋ 个点，故失手点至多 e−⌊e−2e/N⌋=⌈2e/N⌉ 个。联合界 Σ⌈2eᵥ/N⌉/eᵥ<1 时，由 union bound 存在一格对所有非不动速度安全；⁡若不动速度亦安全，︃则该格全员安全。︆推理严密。

项6：OK ✓
理由：m=dP，h=⌊(m−1)/N⌋=⌈m/N⌉−1。yⱼ=v(aP+jd)，相位 r=yⱼ mod m。 合格条件 min(r,m−r)≥m/N ⟺ min(r,m−r)>h ⟺ h<r<m−h。 验证指示函数 ⌊(yⱼ+h)/m⌋−⌊(yⱼ−h−1)/m⌋：
- r≤h：差=0−(−1)=1（否决）✓
- h<r<m−h：差=0−0=0（通过）✓
- r≥m−h：差=1−0=1（否决）✓ 等号 r=h+1 或 r=m−h−1 时通过，与"等号合法"一致。公式精确刻画严格失败。

项7：OK ✓
理由：C(P)<P ⇒ 平均票<1 ⇒ 存在零票格（鸽巢）。对半切：两半格数之和=P，若两半均"票数≥格数"则总票≥P，矛盾，故至少一半保持"票数<格数"。每次格数减半，至多 ⌈log₂P⌉ 次得单格零票。二分法正确。

项8：OK ✓
理由：S(k,m,a,b)=Σ⌊(aj+b)/m⌋ 为经典 floor-sum。约化到 0≤a,b<m 后，Y=⌊(ak+b)/m⌋，r=(ak+b) mod m，递推 S(k,m,a,b)=S(Y,a,m,r)。新模数为 a<m，严格下降，故终止。小例验证（如 k=3,m=5,a=2,b=1：S=1，Y=1,r=2，S(1,2,5,2)=1 ✓）吻合。

项9：OK ✓
理由：N=4，V={1,2,3}，s=0，P=4。tₖ=k/4，合格域 vt mod 1 ∈ [1/4, 3/4]。
- k=0：全0，3票否决
- k=1：1/4, 1/2, 3/4 均 ∈ [1/4,3/4]，0票
- k=2：1/2 过，1 否，1/2 过，1票
- k=3：3/4, 1/2, 1/4 均 ∈ [1/4,3/4]，0票
票数 3,0,1,0，C(4)=4=P，但 k=1,3 零票安全。"票数≥格数⇒全否决"不成立，反例有效。此条为项7充分性之注脚，不矛盾。

总判
项 | 判定
1 | OK
2 | OK
3 | OK
4 | OK
5 | OK
6 | OK
7 | OK
8 | OK
9 | OK

TEST
九项全部通过，︎推导链自洽，‬无 GAP、无错。R15 §2、§3 可放行，等 R16 放开规则。‎
TF OPEN · WEB OFF · 不上墙、不改台账
