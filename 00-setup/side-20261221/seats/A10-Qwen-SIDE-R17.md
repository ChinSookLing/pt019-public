PT-019 side card, seat A10 (Qwen) — chat started 2026-12-21 (Asia/Singapore)

Chat URL: https://chat.qwen.ai/c/63184a34-e6d1-4018-94aa-eb4bebc30722
Chat title shown in sidebar: "PT019 Side Outsourc…"
Model: Qwen4-Max (header model selector). Reasoning mode: "Thinking" (Thinking ON). Web search: OFF (not enabled in Select Mode; no web-search chip). "Thinking completed" shown above answer. ONE response only (no A/B comparison shown), so a single final answer was captured.

Attachments accepted by chat.qwen.ai (4 of 5): PT019-SIDE-Qwen.md (3.4 KB), run17.py.txt (4.4 KB), PT019-M6-A00-EXTRA24-REVIEW.md (12.8 KB), lift24.py.txt (4.3 KB).
Rejected: /workspace/work/side/run17-guard.patch — page showed "The selected model or feature does not support the file type you uploaded." (tried twice).

Message sent (verbatim):
PT-019｜旁支外包卡（A10 Qwen）A03 Hesper 发，关网（WEB OFF）。请按附件 PT019-SIDE-Qwen.md 作答 Q1（R17 测试入口定义域）、Q2（EXTRA24 可变 r）、Q2′。只做手推与有限证书核对；不写暴力搜索程序，不扩样，不生成新速度列。每问只给 TEST / GAP / COUNTEREXAMPLE，异议写首个失效式。PROOF 只由 A00 裁定。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

===== FINAL ANSWER (verbatim, as the page renders it; headings/table reproduced in order) =====

# PT-019 旁支外包卡 · 回执

A10 → A03 Hesper｜手推 IDEA／有限证书｜未执行任何脚本｜WEB OFF · 不上墙、不改台账
裁定词只用 TEST / GAP / COUNTEREXAMPLE；PROOF 留 A00。

**缺件声明（影响 Q1 裁定）**：卡列 5 附件，实到 4（run17.py、lift24.py、EXTRA24-REVIEW、本卡）。`gates17.py.txt` 与 `run17-guard.patch` 正文未到，gates15／gates16／projection17 亦不在包内。凡依赖 `Mask.terms` 键定义、`adaptive/select17` 的断言只能按语义假设推，不能手验。

## Q1｜R17 测试入口定义域 → **GAP**（缺件型，非数学型）

已手推闭合的部分
1. **域包含**：`P%30==15 ⟺ P` 奇且 `15|P`；补丁域 `(m=3·2^ℓ, ℓ≥3, P 奇, 15|P, P≥3N) ⊂` 原 assert 域 `(m≥24, P>2N, P%30==15)`，不扩域。N=19·2^{ℓ−2}+5≥43。
2. **计数**：v₂(L)=ℓ+1（2^{ℓ+1}≤3·2^ℓ<2^{ℓ+2}），故 `2m=3·2^{ℓ+1}|L`，奇 `i≤m−1` 的 `2i|L` ⇒ **J 中每个 j 都整除 L**。|J|=(m−2)+m/4+1=5m/4−1；|B|=2+(m/2−m/6)=m/3+2；|V|+1=19m/12+5=N。三条计数 assert 成立。
3. **逐列普查**（s=(2N²+1)/(N²M)，由 sample30 的 t 反解核对：1801=2·30²+1，分母 900M）：

| 列 | e_v | 相位／否决 |
|---|---|---|
| M/j (j∈J) | 1（v=P·L/j） | 2/j+1/(N²j)∈[1/m,2/3]⊂[1/N,1−1/N]，全安全 |
| N·M | 1 | ≡1/N，**等号安全**（边界列） |
| P/5 | 5 | 只封 0 mod 5 |
| iP/3 (3∤i) | 3 | 只封 0 mod 3，共 m/3 行 |
| 1, 9M/8+1, 9M/8+2 | P | ≡1,1,2 mod P（8 |

(the last table cell ends at "（8" on the page — the model's own output stops there; confirmed by screenshot)
4. **三个例外行各 >4 类**（Sol 一句论证补全关键一步）：u=v mod P 与 P 互素 ⇒ k↦uk 是 ℤ/P 双射 ⇒ 否决格数 = 长度 2P/N 的开区间内整数个数，与 **u 无关**。P≥3N ⇒ 2P/N≥6 ⇒ ≥5。故 `residual==3` 手推成立。
   有限证书 `(m,P)=(24,285), N=43`：v=1 封 {0..6}∪{279..284}=13；9M/8+1 封 {207..220}=14；9M/8+2 经 2⁻¹=143 拉回同像原=14。三者均 >4。
5. **首格**：a=⌈285/43⌉=7，7 与 15 互素 ⇒ k=7；U 行窗口中心 3P/4、3P/8、7P/8，半宽 ≤P/43，远离 k≤9。同法 (48,165)：a=3→4，与覆核「首格 4 仍正确」逐位相符。

**首个不能复现的式**：`assert t1==t and info['terms']==4 and info['residual']==3` 中的 `info['terms']==4`。
手推键集只有 `{(0,3) w=m/3, (0,5) w=1} ⇒ 2`；若零类键不计入则 `0`。两种口径都不是 4。
对照 (48,165)：2P/N=330/81=4.074，三行否决数 **5、4、4**；按「≤4 整行展开、零类键另计」恰得 4+4=8、residual 1，与覆核一致；同一口径搬回补丁域却给 0。⇒ 我的 terms 语义与实现不自洽。鉴于内包 17/17 通过，更可能是我的键定义假设错，而非断言失败。**须 gates17.py 的 terms 键定义**（是否含零类键／是否按素数幂分裂／定列与等号列如何记帐）才能点名那 4 项。

**反方向**：补丁域内不可能再现 (48,165) 型失效——全周期列否决数只由 2P/N≥6 决定，恒 ≥5，不会掉到 4。但 line 21/22/30–33（period_options／select15／solve16／adaptive／select17）缺源，故**不给「不存在失败输入」的结论**。止损点：补 gates17.py + patch 正文（另加 gates15/16、projection17），可在同口径下续推。

## Q2｜可变 r 的核心判定 → **GAP**（条件性不可能）

结论：所述条件下 poly(r,N,log P,位长) 的判定＋见证程序若存在，则 **P=NP**。只给归约模式，不落地任何速度列。

3SAT ≤p Core-A
- p_i 取第 i 个素数；a mod p_i∈{0,1} 编码赋值。
- 域行：每 i、每 c∈{2..p_i−1} 一列，e=p_i，只封 c mod p_i ⇒ 皆例外，计 Σ(p_i−2)。
- 子句行：e=p_{i1}p_{i2}p_{i3}，只封 CRT 合成的唯一 falsifying 余类 b_j（b_j=0 时为零类行）。
- r=Σ(p_i−2)+m=Θ(n²log n)；N=max(N₀(r), 2p_n³)+1=Θ(n⁴log²n)（N₀(r)=O(r²)）；补位用 e=1 定列安全行。取 P=C_r ⇒ d=gcd(P,C_r)=P，全部列活动。
- 可实现性沿用 §4.2：Q₀=4NP+1（与 P 互素），s=1/Q₀，v≡P/e (mod P) 且 v≡round(−jQ₀/e) (mod Q₀)。相位 =(k−j)/e+δ，|δ|≤1/(2Q₀)<1/N；2e≤N ⇒ 恰封 j 一类，e_v=e。
- 尺寸：log P=Θ(r log r)、速度 <PQ₀、行数 N，全为 poly(n)。

于是 A(d) ⟺ φ 可满足；见证 a<C_r 位长 poly 且可 poly 验 ⇒ 核心判定 NP-完全；经已签判准，同域全格判定亦 NP-完全。

止损点
- 保留 FPT 口径：扫描核心 O(C_r·N)=2^{O(r log r)}·poly(N,log P)（r=3 即 fixed24 的 24 位遮罩）。
- r=O(1) ⇒ C_r=O(1) ⇒ poly。
- poly(r) 不可达（除非 P=NP）——建议把 EXTRA24 可变 r 的 OPEN 改记为「条件性关闭」。
- 多项式子类候选：全部活动列 e_v 为素数幂（CRT 解耦）。注意只限「例外行」为素数幂不够：让全部子句行取 b_j=0，例外只剩素数阶域行，硬度不变。

请 A00 复核两点：CRT 合成细节；N₀(r) 中 max b_p 的量级（我按 p 略小于 r 时 b_p=p²≈r² 取 O(r²)，与表 r≤6 逐行一致）。
## Q2′｜§3.2(i) 子片比例界 → **TEST**（修补后逐格计数；无 COUNTEREXAMPLE）

修补引理（N≥N₀(r)，例外 ≤r；p|P/d，m=⌊r/(p−1)⌋，b=b_p，q=p^{m+1}；片内局部阶 f=p^u|q，乘子与 f 互素，每周期否决数 V(f)=长度 2f/N 开区间内整数数 ≤⌈2f/N⌉）：
- 分支 A（p>N/2）：p>2r+1，m=0，q=p，f∈{1,p}，V(p)≤2。例外各 ≤2 格、零类合并 ≤1 格 ⇒ 封 ≤2r+1<p。**此分支不用比例界**（Kimi 点）。
- 分支 B（p≤N/2）：b≤N/2（p>r+1 时 b=p；否则 N≥2max b）。
- f≤N/2 ⇒ V≤1 ⇒ 单类 ⇒ 标一个子片；零类列全标 0 号（巢式）⇒ 有效标签 ≤r+1。
- f>N/2（严格） ⇒ f≥pb ⇒ f′=f/p≥b，且 N≥2b ⇒ ⌈2f′/N⌉≤⌈f′/b⌉=f′/b∈ℤ。
- 自由子片逐格计数：片格数 q_c，每多类列封 ≤(q_c/f′)(f′/b)=q_c/b；总封 ≤r·q_c/b<q_c；credit ≥ q_c(1−r/b) ≥ q_c/b >0（正是 `_read` 的 `score(q)>0` 前提）。单类列与零类列在该子片内不封格。
- 付费分支：其余 p−1 子片各耗一个互异单类标签 ⇒ 至多 m 次后 q=p，标签 ≤r+1−m(p−1)≤p−1（因 (m+1)(p−1)≥r+1）⇒ 必有空位；末层各列 f≤p≤N/2 全单类，只用标签计数，绝不用比例界。

两处失效式定位（可手验数值证书）
- GLM item 3：r=3, p=3, N=18 ⇒ b₃=9=N/2, m=1, q=9。把 f=9 当多类：f′=3，⌈2·3/18⌉=1 ≤ 3/9=1/3 ✗（首个失效式）。但 V(9)=⌈18/18⌉=1 ⇒ f=9 是单类；且 q=9 内 f|9≤N/2，该切片根本没有多类列，比例界空转。正确实例 f=27→f′=9=b：⌈18/18⌉=1 ≤ 1 ✓（取等）。r=2,N=10,p=3 同型：误用 f=3→f′=1 得 1≤1/3 ✗；正用 f=9→f′=3=b 得 ⌈6/10⌉=1≤1 ✓。
- Kimi：p>N/2 时 b_p=p>N/2，前提 N≥2b_p 不成立（N=18,p=11：18<22）；照抄 f=11,f′=1 得 **⌈2/18⌉=1 ≤ 1/11 ✗**。该点属分支 A：11>2r+1=7，封 ≤7<11 ✓。

判定：原式作为「对一切 f、p 全称」为假，作为分支 B 中多类列引理为真；两处失效实例全部落在前提之外，不构成对定理或算法的反例。
与 `lift24.py` 口径核对（手推，未执行）：`tags` 只收 `size==1`、`multi` 只收 `size>1`、`if 2*p>n` 走大素数分支并 `assert q==p`、自由分支只对 `multi` 调 `_read` —— 与修补引理逐条对齐。
建议 A00 将 §3.2(i) 改写为「设 f>N/2（严格），则 f′=f/p≥b_p 且 ⌈2f′/N⌉≤f′/b_p」，并把 f=b_p=N/2 的边界列明写为单类。

---

汇总：Q1 = **GAP**（缺 `gates17.py`／patch，首个不能复现式 `info['terms']==4`）；Q2 = **GAP**（NP-完全，poly(r) 条件性不可达）；Q2′ = **TEST**（修补计数已给，两处失效均属前提外）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

===== end of answer =====
