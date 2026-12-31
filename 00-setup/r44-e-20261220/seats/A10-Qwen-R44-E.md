# Qwen reply — PT-019 · R44-E 双席审读卡 (chat opened 2026-12-20)

Chat URL: https://chat.qwen.ai/c/2fc1f6f6-7a53-44ff-bbfd-7a7ea07fe919
Model: Qwen3.7-Plus · Mode: Thinking (selected) · Web search: off · Files attached: R44-E.txt (12.9 KB), REVIEW.txt (1.7 KB), mechanism.py.txt (2.8 KB), verify.py.txt (4.3 KB)
Thinking phase ran ~4 minutes ("Thinking completed"), then the answer generated to completion (Copy / Good Response / Bad Response / Share / Regenerate buttons present, Stop gone).

All eight review questions were answered and each is labelled TEST. Verdict line: 八题皆 TEST，未见 GAP 或 COUNTEREXAMPLE。

Transcript below: Q1–Q5 (up to 限制对象) are the site's own Copy output (exact markdown, LaTeX intact). From the end of Q5 onward the site's clipboard copy was truncated by the tool, so math is linearized as the page renders it (LaTeX delimiters/asterisks lost); Chinese prose is verbatim. KaTeX inter-glyph spacing characters were dropped.

---

# R44-E 双席审读 · 八题逐答

---

## Q1 · R44-M 模数压缩 TEST

**核心不等式**：对正整数 $a,z,T$，
$$\frac{\lceil 2az/T\rceil}{az}\le \frac{\lceil 2z/T\rceil}{z}$$
**手算**：设 $\lceil 2z/T\rceil = k$，则 $2z/T \le k$，故 $2az/T \le ak$，于是 $\lceil 2az/T\rceil \le ak$，左边 $\le k/z =$ 右边。✓

**归一化票界不升**：$b_v/d = \frac{1}{e_v}\lceil 2e_v/q\rceil$。以 $a=D/d,\;z=e_v,\;T=q$ 代入即得 $b_v(D)/D \le b_v(d)/d$。$u_v$ 同理。$l_j/d$ 分母变大、分子不增，故不降。

**未误套**：原文明示"只比较数值，没有搬运原格的落点"；加强权与单格位置不在 §2 声明范围内。✓

---

## Q2 · 闭游走截长 $q$ TEST

**分解**：任一圈可拆为简单环。$q$ 个顶点 ⇒ 简单环长 $\le q$。

- $A>1$：某简单环权积 $>1$（增益环）。
- $A=1$：某简单环权积 $=1$（取等环）；若所有简单环 $<1$，则 $A<1$。

**同轨道重启**：§3 取边 $i\to j$ 的任一有效 $d$-格组，从 $s$ 生成全环同一轨道，保证等号条件跨边一致。首组正性 + 任一有效组足以锁定轨道。✓

---

## Q3 · (T1) 与零孔分割 TEST

**(T1) 推导**：$D_v$ 是 $\beta$ 个连续余数（模 $E$）的原像，每个重复 $g$ 次。平移子群模 $E$ 为 $r$ 的倍数，这些相邻余数占 $\min(\beta,r)$ 个模 $r$ 类。封闭后大小 $g\cdot(E/r)\cdot\min(\beta,r)$，扣原 $g\beta$ 得式。

**空 lcm**：$R\setminus\{v\}=\varnothing$ 时 $h=1,\;r=1$，$(E/1)\min(\beta,1)-\beta = E-\beta$，$L\ge g(E-\beta)$。即单行 $v$ 时，孔数 $= d - |D_v| = gE - g\beta$。✓

**零孔分割**：$\sum b_v = d$ 时取 $R=M,\;L=0$，全员强坏格盖满 ⇒ 必满票且不交。✓

---

## Q4 · (T2) 特征标与 §3.3 族 TEST

**(T2) 推导**：取 $\chi(k)=\exp(2\pi i (v/g)k/E)$，阶恰为 $E$（因 $\gcd(v/g,E)=1$）。全群和为零。其余行集平移 $e_z$ 不变且 $\chi(e_z)\ne 1$（因 $E\nmid e_z$），各自和为零。$D_v$ 上和 $= g\sum_{j=0}^{\beta-1}\omega^j$，模长 $= g\sin(\pi\beta/E)/\sin(\pi/E)$。只能由 $L$ 个孔抵消，每孔模长 1。

**§3.3 族 $d=18$**：$\beta$ 皆 1，$g$ 为 $1,2,2,2,2,3,3,3$，总票 $1+8+9=18=d$。周期 $18,9,9,9,9,6,6,6$。

**(T1) 无力**：取 $E=18$ 之行，$r=\gcd(18,\text{lcm}(9,6))=18$，$(E/r)\min(\beta,r)=1\cdot 1=1$，$L\ge 1\cdot(1-1)=0$。无矛盾。

**(T2) 破局**：$\beta=1<E=18$，无 $z$ 使 $18\mid e_z$（$e_z\in\{9,6\}$），故 $L\ge 1\cdot\frac{\sin(\pi/18)}{\sin(\pi/18)}=1>0$。与 $L=0$ 矛盾。✓

**全模数无增益**：$d=2,3,6,9$ 总票 $4,5,18,14$，每行 $b_v$ 不大于超额，无边。$d\nmid 18$ 时固定行至多 $8+\lfloor(q-8)/3\rfloor$，$q\ge 40$ 使扣 $j$ 后仍有 $\ge q/2$ 移动者，$l_j\le 0$。仅 $d=18$ 出边且无直接入口。✓
---

## Q5 · (H) 取整方向 TEST

**公式**：$\lceil\max(0,l_j+b_v)/H\rceil\cdot[H-(H/T)\lceil\beta/r\rceil]$

**取整**：第一因子 $\lceil\cdot\rceil$ 是覆盖 $l_j+b_v$ 格所需最少 $H$-轨道数（每轨 $H$ 格），方向正确。第二因子 $H-(H/T)\lceil\beta/r\rceil$ 是每轨内不被 $v$ 占的格数，$T\mid H$ 保证整除，$\beta\le E\Rightarrow\lceil\beta/r\rceil\le E/r=T\Rightarrow$ 非负。

**特例**：
- **空补集**：$l_j+b_v = d - (\text{他行挡})$，若补集空则 $H-(H/T)\lceil\beta/r\rceil=0$，式给 0。✓
- **$h=d$**：$H=1\Rightarrow T=1\Rightarrow E=r$，$\lceil\beta/E\rceil=1$（因 $\beta<E$），自由 $=0$。✓
- **$r=1$**：$T=E$，需 $E\mid H$，自由 $=H(1-\lceil\beta\rceil/E)>0$。✓
- **$E\le 2$**：$E=2,\beta=1,r=1\Rightarrow$ 自由 $=H/2$；$r=2\Rightarrow$ 自由 $=0$。✓

**限制对象**：下界限制 $Y_j$（仅坏 $i$ 的强格数）。若 $L_j > u_j$ 则 $G(j)$。注意：§2 压缩定理只对原始权声明，未套到加强边。✓

---

## Q6 · (S) 与 (S2) TEST   （以下数学式为页面渲染的线性式，非 LaTeX 原文）

**(S) 推导**：s = a/d, t = s + (d−N)/(N·d·i)。t·i = a_i/d + (d−N)/(N·d) = (a_i·N + d − N)/(N·d)。因 a_i ≡ 1 (mod d)，a_i = 1 + k·d，t·i = (N + k·N·d + d − N)/(N·d) = k + 1/N，N·fold(t·i) = 1，i 取等。

对 v ≠ i：t·v = r_v/d + v(d−N)/(N·d·i)。需 N·fold(t·v) ≥ 1。因 s 处左端已过，只检右端 t·v ≤ (N−1)/N：N(r_v/d + v(d−N)/(N·d·i)) ≤ N−1 ⟺ v(d−N) ≤ i[N(d−r_v) − d] ✓

**(S2)**：挡需 T(N·h−d) ≤ i(N·h−d) < v(d−N)，故 h ≤ J_v 且 g ∣ h。每 h 至多 g 个模 d 原像。v 能挡的分子数 ≤ g·max(0, ⌊J_v/g⌋ − ⌈2/g⌉ + 1) = C_v。联集上界 |A_T| ≤ ∑C_v。✓

---

## Q7 · §4.3 族 p=7 与 s₀ 两方向 TEST

**构造核**：p=7, N=6, m=3, k = (2−3) mod 7 = 6, c = 6⁻¹ mod 7 = 6。小速度 x 两两互质且与 L·p 互质。E ≡ 0 (mod L), E ≡ 1 (mod P), E ≡ 6 (mod 7)。y = 3E + 1。

**s = k/p = 6/7**：E·s = 6E/7。E ≡ 6 (mod 7) ⇒ 6E ≡ 36 ≡ 1 (mod 7)，fold(E·s) = 1/7，N·fold = 6/7 < 1，E 坏。小 x：fold(6x/7) ≥ 2/7，N·fold ≥ 12/7 > 1。y：y·s = (3E+1)·6/7 = 18E/7 + 6/7，18E ≡ 18·6 ≡ 108 ≡ 3 (mod 7)，fold = 3/7 或 4/7，N·fold ≥ 18/7 > 1。故 s ∈ S_E。✓

**t = s + 1/(N·p·E) = 6/7 + 1/(42E)**：t·E = 6E/7 + 1/42 = (36E+1)/42。36E ≡ 36·6 ≡ 216 ≡ 6 (mod 7)，36E + 1 ≡ 0 (mod 7)，t·E = 整数 + 1/42，fold = 1/42 = 1/N，E 取等。✓

**同圈**：小 x 增量 x/(42E) < 1/N，从 [2,3] 出发仍 < 4；y 增量 (3E+1)/(42E) ≈ 3/42 = 1/14，从 3/7 到约 3/7 + 1/14 = 1/2，全在 [7/6, 35/6] 内。✓

**(S2) T = E**：v ≤ 3E + 1 < 6E = (N−1)E，J_v = ⌊(E·7 + v − 1)/(6E)⌋ ≤ ⌊(7E + 3E + 1)/(6E)⌋ = ⌊10/6 + 1/(6E)⌋ = 1。h ≥ 2，无合法 h，v 连 h = 2 都挡不住。✓

**s₀ = 1/2 两方向**：E 偶，E/2 为整数，fold = 0。t = 1/2 ± 1/(6E) 时 E 取等，但 y·t = (3E+1)/2 ± (3E+1)/(6E) = 整数 + 1/2 ± (1/2 + 1/(6E))，fold = 1/(6E)，N·fold = 1/E < 1，y 不安全。两方向皆败，但非 ¬G：可换同一删行 E 的另一强点 s = 6/7 成功。此即方法边界。✓

---

## Q8 · 条件存在 / 直接证书 / 方法边界 TEST

**明示 OPEN**：文末"尚未推出一般矛盾，沒有找到真正全員失敗輸入。一般 E、TF-N、完整 Lean 均 OPEN。"

**成本隔离**：D11–D12 给 O(4^q (q+1)^6 B^3) 位成本；D15 给 (S) 规则 O((q+1)^4 B^3)。均为存在性判据，非构造一般 G 见证。

**对照脚本**：verify.py 仅比较小模数图权重与直接入口，tests() 用随机小例验 (H)/(T1)/(T2)/(S2) 整数后果，不以测试证一般存在。families() 输出 D10.jsonl 供独立核 child/parent/圈号。

**无更强推论**：§5 末"仍待解的量词"段列明未证事项：无单一余数种子时 (S2) 可空泛成立；无等权环的时候不能套环取等假设。未声称全局结论。✓

---

## 汇总

| 题 | 判定 | 关键点 |
|----|------|--------|
| 1 | TEST | ceiling 不等式 + 归一化不升，未误套加强权 |
| 2 | TEST | 简单环长 ≤ q，同轨道重启锁等号 |
| 3 | TEST | (T1) 相位连续块 + 空 lcm 退化一致 |
| 4 | TEST | (T2) 特征标严格强于 (T1)；§3.3 族全模数无增益验明 |
| 5 | TEST | 取整方向正确，特例退化一致，限制 Y_j |
| 6 | TEST | (S) 右端检 + (S2) 原像计数一致 |
| 7 | TEST | p=7 构造核、s₀ 两方向败但非 ¬G、(S2) T=E 无力 |
| 8 | TEST | OPEN 明示、成本隔离、无全局声称 |

**八题皆 TEST，未见 GAP 或 COUNTEREXAMPLE。** 主文推导自洽，脚本对照隔离，方法边界交代清楚。交 A00 裁定。
