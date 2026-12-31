# RV-OG-A05 — DeepSeek reply to PT019 RV-OG review card

- DeepSeek chat (signed in), NEW chat: https://chat.deepseek.com/a/chat/s/09f545cf-b301-4212-a0b8-63b426a282fd (auto-titled "PT019审读卡八条TEST")
- Settings at send: DeepThink ON, Search OFF. Attachment: PT019-DOUBLE-A00-OPUS-GLM.md (12.2 KB). Message = full text of PT019-RV-OG-card.txt.
- Reply completed ("Thought for 161 seconds"); no usage-limit or failure message.
- Capture note: DeepSeek's own Copy button gives the reply as markdown; this tool's clipboard read caps at 2,588 characters, so Part 1 below is the verbatim copied markdown and Part 2 continues from the rendered answer text (formulas shown as rendered, LaTeX delimiters not recoverable).

## Part 1 — verbatim copied markdown (rows 1–6 up to the copy-read cap)

# PT-019｜RV-OG 审读卡

**审读对象**：`PT019-DOUBLE-A00-OPUS-GLM.md`  
**席位**：A03 Hesper　｜　2026-12-25（+08）  
**范围**：只做纸面核对与手算；未写暴力搜索程序。  
**总体裁定**：条目 1–8 的纸面核对均可记 **TEST**；§5 明列的一般质数幂全封排除与 ABC 合接仍为 **GAP**，故终态仍为 **TF OPEN**。

| 条目 | 状态 | 理由 |
|---|---|---|
| 1 | TEST | §1.1 的左端失守判据核对通过：在 \(j/m\) 处贴边余数为 \(1/m\)，左移到 \(j/m-1/(NB)\) 的位移量为 \(u/(Nmt)\)，严格失守当且仅当 \(u>t\)；\(uj\equiv1\pmod m\) 给出 \(u\equiv j^{-1}\)。单位 \(j\) 取遍单位类，故“所有单位格两端均失守”等价于每个单位类有 \(u>t\) 代表。C1 的 \(d\nmid C\) 情形在 \(1/d\) 处每行折距至少 \(1/d>1/m\)，与紧性矛盾。\(m=p^\alpha\) 时 \(Z=(m-1)-\#\{\text{高单位行}\}\le m-1-\varphi(m)=m/p-1\)，即 (C2)。计数与符号均对。 |
| 2 | TEST | (C3) 的区间来自 \(T=j/m+2/(mc)\) 处余数写成 \(-1\le 2w/c-k<1\)，故 \((k-1)c\le 2w<(k+1)c\)，同余由 \(cj\equiv-1\) 得 \(w\equiv kc\pmod m\)。右端开排除正侧贴边；\(k=0\) 给 \(m\mid w\)，违反 \(m\nmid C\)；\(k=1\) 给 \(w\equiv c\) 且 \(w<c\)，违反 \(c\) 为该类最小代表。无接手行时 \(T'=T+1/(2mcW)\)：严格安全行在 \(T\) 的余量至少 \(1/(mc)\)，位移至多 \(1/(2mc)\)；正侧贴边行向右离开禁弧且不越另一侧门槛，故全列严格通过。此显式见证核对通过。 |
| 3 | TEST | 取 \(c=W\) 且 \(W\) 为其单位类唯一代表时，\(w<W\) 使 (C3) 只容 \(k=2\)，得 \(w\equiv2W\pmod m\) 与 \(W/2<w<W\)。若 \(2w=W\)，由 \(w\equiv2W\) 乘 2 得 \(W\equiv4W\)，即 \(m\mid3W\)；与 \(m\ge4\)、\(\gcd(W,m)=1\) 矛盾。偶数 \(m\) 的改写也成立：若 \(W\) 未被选为单位类最小代表，则 \(W>W/2\) 直接余下；若 \(W\) 被选，则 (C4) 给出的 \(w\equiv2W\pmod m\) 为偶余类，故不是单位类代表，且在余下中。 |
| 4 | TEST | \(m=4\) 时三行中两单位类均由 \(>t\) 行占据，C1 迫使有偶行；\(B>4a_0\) 给 \(a_0<t\)，故唯一形状为 \(a_0\equiv2\pmod4\)、两条奇行 \(b<W\) 分居 \(1,3\bmod4\) 且 \(t<b<W\)。由 (C4) 唯一偶行满足 \(a_0>W/2\)。在 \(x=1/(a_0+W)\)，三行折距均至少 \(a_0/(a_0+W)\)，紧性要求该值 \(\le1/4\)，即 \(W\ge3a_0\)，与 \(W<2a_0\) 矛盾。独立检查：若 \(b+W\le4a_0\)，由 \(b>a_0\) 得 \(W<3a_0\)，单尺度已严格；若 \(b+W>4a_0\)，取 \(\sigma\) 使 \(b\equiv\sigma\pmod4\)，\(x=1/4+\sigma/(b+W)\)，偶行折距 \(1/2-a_0/(b+W)>1/4\)，两奇行相位相反且折距 \(1/4+b/(b+W)\in(1/4,3/4)\)，均严格通过。护栏例 \(C=(2,5,15)\)、\(B=16,t=4\) 手算：在 \(3/10\) 折距 \(2/5,1/2,1/2\)，外加行 \(1/5\)；W=15 所需 \(2\bmod4\) 且 \(>15/2\) 的接手行不存在。核对通过。 |
| 5 | TEST | \(J\) 中 \(c\ge2W/3\) 给 \(2w\le2W\le3c\)。于是 (C3) 中 \(k\ge5\) 不可能；\(k=4\) 迫使 \(2w=3c\)，奇偶矛盾；\(k=3\) 迫使 \(w\ge c\)，而 \(w\ne c\) 且条件已排除 \(w>c,\ w\equiv3c\)，故只余 \(k=2\)。于是每个 \(c\in J\) 需 \(w>c/2\ge W/3\)、\(w\equiv2c\pmod m\)。映射 \(c\mapsto2c\bmod m\) 在 \(2^\alpha\) 模下纤维至多 2，故不同余类数 \(F\ge\lceil|J|/2\rceil\)。这些余类全为 \(2\bmod4\)，与 \(4\mid u\) 及奇且 \(\le t\) 的行不重叠；由 C2 得 (C5)。第一项至少一由 C1 取 \(d=m/2\)（\(m\ge8\) 时 \(m/2\) 为 4 的倍数）。文档明确 (C5) 只是带位置必要条件、本身未排除一般全封，定位正确。 |
| 6 | TEST | A′ 的分离式与“同层用 \(W\ge q\)、跨层用差速度折距”框架纸面自洽。更正一：\(p=2,e=1\) 时 \(H=q+q/2=3q/2\)，仅 \(q=2\) 得 3。整族 \(C=\{q2^i:0\le i\le m-4\}\cup\{1,3\}\) 共 \(m-1\) 行；去重扩张表为二次幂，二次幂在 \(u=1/3\) 的折距均为 \(1/3\)，故分离条件满足；\(R=2\) 给下界 \(H-R=3q/2

## Part 2 — continuation from the rendered answer (row 6 onward)

（接上，条目 6 后半起，取自页面渲染文本）

…（\(R=2\) 给下界）H − R = 3 q / 2 − 2。q ≥ 8 时 3 q / 2 − 2 > q；q = 4, m = 12 与 Sol 例的两层 3, 2 个成功标签不矛盾（总 5 大于下界 4）。更正二两种补论均可：微动同一 u 是有限个严格开条件的交，合法；保留原 u 时按行收费、跨层弱失守只可能在首末层恰等、孤立闭安全点两侧各需一行取等，费用界 gcd(v, q) 与总费用 ≤ R 的框架自洽。

| 7 | TEST | (B1) 由 A ≥ d / m 与 A < (1 + 2 v / B) / N 得 B ( d N − m ) < 2 m v。若 B ≥ v 且 d ≥ 3，则 d N − m ≥ 3 ( m + 1 ) − m = 2 m + 3 > 2 m，矛盾；d = 2 给 v > B ( m + 2 ) / ( 2 m )。反例 N = 8, m = 7, v = 2, d = v = 2 的分式 2 m v / ( d N − m ) = 28 / 9 > 3，核对通过。整除排除：(a' ≥ l/m − η > l/m − 1/N)，故 m a ′ > l − m / N > l − 1，整数性给 m a ′ ≥ l；再由 a ′ ≥ 1 得 N a ′ − 1 ≥ l，两端折距至少 ( a ′ − 1 / N ) / l ≥ 1 / N。若 f = v / d ∣ B 则 f 两端安全，与同一端失守矛盾。精确剔除数：固定 z 后步长 g / h，同余 s 0 + ( g / h ) i ≡ s ∗ ( m o d d ′ ) 有解当且仅当 ρ = gcd( g / h , d ′ ) ∣ s ∗ − s 0；有解时解为模 d ′ / ρ 一类，且 d ′ / ρ ∣ h，解数 h ρ / d ′。多项取并集。Sol 例 d = 3 可剔一类，与 g = 21, h = 3 手算一致。 |
| 8 | TEST | GLM 八题校正手算通过：第 2 题 v ≡ 1 ( m o d 4 ) 时 13 ∥ 3 v / 4 ∥ = 13 / 4，39 / 4 确为漏折返；新末格 38 / 48 = 19 / 24 下 4, 20, 28 的折距均为 1 / 6。第 5 题 r, s ≤ m − 2 给 N c 0 − ( r + s ) L ≥ [ 2 ( m + 1 ) − 2 ( m − 2 ) ] L = 6 L；m = 7, r + s = 7 时 T = 2 r s L − 7，GLM 的 L ( 2 r s − 7 ) 确有括号误差。第 6 题 4 ( 1 / 9 − 9 / 25 ) = − 224 / 225 ≡ 1 / 225 ( m o d 1 )，折距 1 / 225。§5 的缺口定位准确：一般质数幂仍须排除“全部高单位类占满且 (C3) 对各类均有接手行”的全封情形，A、B 的严格大小关系也仍为 GAP。绕圈检查未发现暗设一个固定选择对所有行同时成立：微动 u 是取有限严格条件的开邻域交；精确剔除按固定 z 后对所有 i 取并集；C3/J 是逐类存在接手行，C5 已明确只是必要条件。 |

剩余缺口（GAP）：一般质数幂的 C 题全封排除；A 题正长分量数与 B 题删行阻挡上界在所有所需输入上的严格大小关系；三题合接的任意输入结论。以上均未被本卡纸面核对消去。

终端公式：TF OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
