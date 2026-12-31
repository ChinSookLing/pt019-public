# PT-019 · R51-E 甲席审读卡 — Qwen seat dispatch

- Chat URL: https://chat.qwen.ai/c/a030e621-36a1-4e23-a870-37ad30da74e6
- Site: chat.qwen.ai (signed in as Chin Sook Ling)
- New chat: yes (sidebar shows "New chat" created Today)
- Model: Qwen4-Max (selected from Select Model: Qwen3.7-Plus / Qwen4-Max / Qwen3.8-Max)
- Reasoning mode: Thinking (mode menu set to "Thinking", not Auto/Fast)
- Web search: OFF (Web search mode item not enabled)
- Attached files (5/5): R51-E.txt 27.6 KB, README.txt 4.2 KB, REF-ALL.txt 37.3 KB, verify51.py.txt 5.3 KB, verify51.out.txt 485.0 B
- Message sent verbatim (pasted, curly quotes preserved):

PT-019 · R51-E 甲席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA）
包 PT019-R51-A00-E sha256 c7c3785d…，SUMS 10/10，A03 重放两次一致。REF-ALL.txt 为 ref/ 全文合并。
请按 README.txt「Qwen · 第 1–4 题」逐题审：(1) R49 §1、v19a 签名与本稿 §1：逐行接回、U_i 分量含 S_i、R_i 与 β 的两种取等；(2) §2 倍时在 M_i=0、m=q 与质数分母相离时是否有效，搭档能否同时选出，“第三人独挡或至少两名第三人”有无漏项；(3) 独立重推 §3 符号环与 §5.6 配对图的 (F51)；(4) 挑战 §5.6 环平均：实代表、整数和、分母约分、(6)、反射固定情形、(7) 按对计数，哪些结论能用于长分量。
请分清全败、(D) 与特定加减点试验。逐题给成立范围、首个失效式（引原文说明错在哪）及缺少的前提。只凭“未证明”不算 GAP。判 GAP 或 COUNTEREXAMPLE 须给代数或精确数据。一般证明审读、有限核算、是否仍有 GAP 分栏。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

- Status: Qwen4-Max is in the long Thinking stream (thinking steps updating); answer text not yet streamed.

---

## Qwen4-Max reply (verbatim, received 2026-12-20 ~19:45 +08)

Page state: "Thinking completed"; answer fully streamed; model Qwen4-Max; Thinking ON; WEB OFF.

PT-019 · R51-E 甲席（Qwen）第 1–4 題審讀回卡

包 PT019-R51-A00-E sha256 c7c3785d…，SUMS 10/10；A03 重放兩次一致。本席另以 verify51.out 的純代數輸出逐項對照（不掃速度、時間格、固定人數）。席位結論最高 TEST，不代 A00 裁 PROOF。一般 hS、TF-N 仍 OPEN。WEB OFF。

分欄約定：【一般證明審讀】獨立重推量詞；【有限核算】與 verify51 代數檢查對照；【GAP】僅在給出代數／精確數據時標記，「未證明」本身不記 GAP。

### 第 1 題 §1 入口、R49 接回、v19a 簽名
成立範圍：hS 前提（本原、相異、正整數、各 S_i≠∅）＋ AllFail，且 q≥4（N≥5）。N=4 由舊基底承接；q≥4 為 §2.1 所需 a+b<1/2 的必要限制（q=3 時 1/4+1/3=7/12>1/2）。

重推：
- 接回只用必要方向 ¬G(i)⇒(D_i)（R49 §1 已簽）。逆向：給 u 使保留行嚴格 >β、y_i(u)≥R_i，取 n_l=⌊v_l u⌋。對保留 j,k，M=v_k(n_j+1)−v_j n_k=v_k(1−f_j)+v_j f_k>(v_j+v_k)β。若 M<(v_j+v_k)b，因 v_j+v_k−qM 為正整數，差 ≥1/q；但 (v_j+v_k)ε≤2wε≤1/N<1/q，矛盾。故 b-窗兩兩相交，s=max(n_l+b)/v_l 落在同一 γ-窗交內，y_l(s)≥b。y_i(u)≥a 取 t=u；否則反射後 t=(m+a)/v_i，由 g_ij 整倍數夾逼得 t∈J。未以 (D) 推回 AllFail ✓。
- 兩種取等：保留行 y_l=β 不觸發 (D)（須嚴格 >β）；被刪行 y_i=R_i 已違反 (D_i)（結論為嚴格 <R_i）⟹G(i)。出口 y_i=a、強點 y_l=b 取等合法（D3）。R_i≤0、e=0 由 R49 §4 (1,2,12) 例覆蓋；AllFail 下 0<R_i<a<β<b≤1/4 ✓。
- U_i(γ) 分量含 S_i：分量 I=(max L_l^γ, min R_l^γ)；n_l 在 I 上常數（v_l t 避整數），上述 s 與 u 同屬 I，故每分量含正則強點。兩兩不交（否則全行 >β，與「無全 >β 時刻」矛盾）；每分量 ⊂{y_i<R_i} 之一段，長 ≤2R_i/v_i（R_i<a<1/2）；γ>β 時閉包 ⊂U_i(β) ✓。
- v19a 簽名：FirstRing/hS 的 N≥4、長 N−1、Nodup、正、本原、各刪法有強點 ⇒¬AllFail 與本稿一致；本稿 N≥5 為子情形，並正確聲明 hS 結論不限定成功行為單例。G(i) 對齊 GAt（s 達 b=1/(N−1)、t 達 a=1/N、沿途保留行 ≥a）；同圈見證是 GAt 的合法特例，量詞方向無誤。

首个失效式：未見。缺前提：無（q≥4 已明列）。 判定：TEST。

### 第 2 題 §2 倍時、質數相離、同時選表、(P)
成立範圍：同一張最大化表；AllFail+(D) 下 (P) 窮盡；倍時對 2≤m≤q、M_i=0、m=q、質數分母相離均有效。

重推：
- 緊性取得 M_i，(D_i) 給 M_i<R_i<a。(m+1)M_i≤(q+1)M_i<1，故 y_i(ms_i)=min(mM_i,1−mM_i)>M_i，ms_i∉S_i。m=q 仍嚴格 ✓。
- 見證 (1)：‖m v_j s_i‖<b ⟹ |v_j s_i−r/m|<b/m；m|r 則 y_j(s_i)<b 矛盾，故 m∤r；反三角 y_j(s_i)>min(r'',m−r'')/m−b/m≥(1−b)/m ✓。
- 質數 p≤(q−1)/2：(1−b)/p≥2(q−1)/(q(q−1))=2b，嚴格 >2b。p≠p' 共用 j 則 |r/p−r'/p'|≥1/(pp')，但 <b(p+p')/(pp')≤(q−1)/(q·pp')<1/(pp')（p+p'≤q−1），矛盾。故 ≥P_q 名不同搭檔。q=4 時 P_4=0 ✓。
- M_i=0：v_i s_i∈Z，y_i(s_i±s_j)=y_i(s_j)≥b 兩符號皆過 i；行 j 由 §2.1（d=M_j<R_j、z=y_j(s_i)≥b）有一好符號，故每個 j≠i 皆成對，q−1≥P_q ✓。
- 同時選取：搭檔條件 y_j(s_i)>2b 只依賴 s_i；對任意 s_j∈S_j 有 y_j(s_i±s_j)≥y_j(s_i)−M_j>2b−R_j>b。故先固定整表、逐對選符號即可，不改其他強點 ✓。
- (P) 窮盡：0 名第三人 ≤β ⟹ (D_i) 與 y_i(z)≥b 矛盾（AllFail 下不可能）；恰 1 名 l ⟹ (D_l) 給 y_l(z)<R_l（獨擋）；≥2 名 ⟹ 第二項。兩項可重疊，無漏項。允許一名第三人落 [R_l,β] 時经 (D_l) 接回 l 本人，較開題卡確為放寬 ✓。

有限核算：folds() 200 組／32 取等與 §3 表一致；polynomials() [2,5,1] 證 1/2>a+b（q≥4），[2] 證 1/(q−1)−b>b−a。 首个失效式：未見。缺前提：無。 判定：TEST。

### 第 3 題 §3 符號環 與 §5.6 (F51) 獨立重推
成立範圍：§3 限同一 l、同一表；(F51) 限 |K|≤Δ_0、同一張強點表、每無序對至多一符號。兩套符號不可混乘。

§3 重推：v_l s_i≡η_i d_i，d_i∈[b,1/2]。σ=−η_iη_j ⟹ y_l=|d_i−d_j|；σ=+η_iη_j ⟹ y_l=‖d_i+d_j‖，因 2b>β，擋 iff d_i+d_j≥1−β。獨擋改 <R_l／>1−R_l ✓。環上每頂點二度，∏(−σ)=∏η_iη_j=+1（全差型）；故 ∏=−1 必有和型邊，兩端和 ≥1−β。兩相反符號＝2-環，∏=−1，和 ≥1−β 且差 ≤β ⟹ 兩端 ≥1/2−β ✓。

(F51) 重推：
- 反射代表：z_e∈−K 時取 −z_e∈K，係數 (−α_i,−α_j)。K≠−K 時二者為 U_h 的相異分量（U_h 對稱），不重疊；每邊得固定實代表 z_e∈K 與 α∈{±1}。
- 共同端消元／度≤2：e={i,j}、f={i,k} 同 α_i ⟹ z_e−z_f≡α_j s_j−α_k s_k，y_j(z_e−z_f)≥y_j(s_k)−y_j(s_j)>b−R_j>b−a；v_j‖z_e−z_f‖≥y_j ⟹ ‖z_e−z_f‖>(b−a)/v_j≥Δ_0，但同開段 |z_e−z_f|<|K|≤Δ_0，矛盾。故同頂點係數相異，度≤2，度二係數相反（|K|=Δ_0 仍矛盾，嚴格 < 對 >）✓。
- 環平均：r-環每頂點係數相反 ⟹ Σz_e=Σn_e=k∈Z（實數精確消去），t_0=k/r∈K（同實區間算術平均）。
- 長度：保留行 y_l(t_0)≥1/r（非零 1/r 倍數），Lipschitz 給半徑 (1/r−β)/w 的開段 ⊂U_h 同分量，|K|≥2(1/r−β)/w>2(b−a)/w=2Δ_0，與短前提矛盾；1/(q−1)−β>1/(q(q−1))>b−a ✓。線性森林 ⟹ |E|≤q−2 ✓。
- 符號分離：§3 用 η,σ（原始符號、同一 l 的折距相位）；§5.6 用反射後 α（實代表係數）。機制不同，稿中未混用 ✓。
- 文字護欄（非 GAP）：§3 末句「若整個環都是 l 獨擋，至少一邊的兩端均嚴格大於 1/2−R_l」應承繼奇偶前提 ∏(−σ)=−1（或兩符號情形）。按字面全稱讀法有代數反例：偶環三頂點 d_i=d_j=d_k=b、全差型、獨擋（差=0<R_l），則 b<1/2−a<1/2−R_l，無邊兩端 >1/2−R_l。下游 §5.3 只 invoke 兩符號奇環（∏(−σ)=−1），結論 y_h(s_i),y_h(s_j)>1/2−R_h 正確，不受影響。建議末句補「奇環／兩符號」前提。

首个失效式：(F51) 未見；§3 末句僅表述缺項（數據如上）。 判定：TEST（附文字護欄）。

### 第 4 題 §5.6 環平均挑戰、(6)、反射固定、(7)
成立範圍：環平均各步、(6)、反射固定、(7) 按對計數均成立；長分量结论有限。

重推：
- 實代表／整數和：所有 z_e 取同一实区间 K 内代表，Σz_e=k∈Z 精确（非仅 mod 1）；t_0=k/r∈(u,v)=K，0<k<r。不可对分散分量平均 ✓（verify51 cancellation 的形式环 z 散布 [1/4,3/4]，仅测代数，与此一致）。
- 分母约分：t_0=k'/d，d|r，K 避零 ⟹ 2≤d≤r≤q−1。y_h(t_0)<R_h<a<1/d ⟹ d|v_h；保留行 y_l(t_0)>0 ⟹ d∤v_l ✓。
- (6)：y_l(t_0)≥1/d（l≠h），半径 (1/d−β)/w_h 开段 ⊂K ⟹ 2(1/d−β)/w_h≤|K|≤2R_h/v_h ✓。需配平前提（每顶点系数和零、r≤q−1）；长分量任意环未必配平，稿中已明列不可略 ✓。
- 反射固定：K=−K ⟹ 关于 1/2 对称、1/2∈K，保留行 v_l 奇、y_l(1/2)=1/2，|K|≥2(1/2−β)/w>2Δ_0 ⟹ 短分量必 K≠−K，反射组为两相异分量 ✓。
- (7) 按对计数：每对唯一归入 D^(2)／A_long／某短反射组；h 由 K 唯一决定（K 上唯一 ≤β 行）；端点 ≥b 故 h∉{i,j}；短组由 (F51) ≤q−2 边；两对同刻仍各计一边，与图论证相容（同刻共顶点须反系数）。故 D^(2)+A_long+(q−2)c≥M ✓。
- 长分量可用：(6)（配平批）、反射固定排除、§3 逐点符号／奇偶约束。不可用：度≤2、无环（F51 本体）、未配平环的平均论证。(7) 对长组不设上限（A_long uncapped）。

有限核算：cancellation() lifted mean 1/2、d=2|4；affine 13/72、packing 与 §4–5 代数一致（属乙席范围，仅对照）。 首个失效式：未见。缺前提：无。 判定：TEST。

### 三欄總結
| 欄 | 結論 |
| --- | --- |
| 一般證明審讀 | 第 1–4 題所涉推導在明列前提下成立，未見反例；席位最高 TEST。§3 末句一則文字護欄（補奇偶前提），不影響下游。 |
| 有限核算 | verify51 純代數 TEST 與稿一致（[2,5,1]、[2]、folds 200/32、affine 13/72、mean 1/2、packing）；無速度／時間格／固定人數枚舉，不承擔一般定理。 |
| GAP | 本席未新增 GAP。稿 §6 自 declare 的缺口——(P)/(T)/(L)/(F51)+(7) 尚未在同一批時間上配平；跨分量上界、長分量未配平環、多名第三人共同阻擋未排除——量詞準確，屬研究缺口而非推導錯誤。 |

狀態：第 1–4 題 TEST；一般 hS、FirstRing、一般 E、TF-N、完整 Lean 4 OPEN。未消去 v19a 的 hS，未將 hC 實例化。R52 未啟動。

WEB OFF · 不開 Q · 不上牆 · 不改台帳 · 由 Tuzi 轉交 A03。
