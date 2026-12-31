GLM · 靛藍

## 0　不計分項與核查方式聲明

- **非作者 Lean 重建（不計分）**：A03 已完成 49S 23 條雙編 clean；本席未執行任何編譯、程式或重放，以下 Lean 條目均為**紙面逐行核對源碼文本**，不宣稱機器驗證。
- 本卡未附 `A00K49.lean`、`A00K50.lean`、`A00K51.lean` 源碼，原批 11+2+3 條的**源碼層**第二席無法完成，逐條標 GAP 並附紙面核查。

## 1　原批 KEY-49（11 條）

| 定理名 | 判定 | 核的步驟 |
|---|---|---|
| centre_all、reach_iff、one_window | 源碼 GAP／紙面 TEST | 源碼未附。紙面核 (49.2)：強段上 ρ(x)=min(x−l, r−x)；x−ρ(x)=max(l,2x−r)、x+ρ(x)=min(r,2x−l) 對 x 單調不減，故單點 x*=[L,R] 兩式的中點限制可達全段聯集。「L=l 或 R=r」：否則 2p>l+r>2q 得 p>q，與強段非空矛盾。單點分量（p=q）納入一致。 |
| no_two_cuts、trapped_iff、two_rows | 源碼 GAP／紙面 TEST | 紙面核 (49.3) 三情形：①α<l 且 r<β 取達 l,r 的兩行；②l≤α 時 L>α 強制 2p−r>α 故 L≠l，由前述二選一得 R=r<β，取達 p,r 的兩行；③對稱取 l,q。右推左由 L_vu≤L≤R≤R_vu。同一行可同時供兩端（v=u）被一般量詞覆蓋；兩嚴格不等號不得弱化，與「碰邊界即通過」一致。 |
| get_max、make_envelope、envelope_well、monotone | 源碼 GAP／紙面 TEST | 對應 §2 的 l,p,q,r 四極值達成與單調性，紙面推導無缺口；選行規則（先後兩次、總長最小、平手取早）在 KEY-51 §1 重列一致，無循環依賴。 |
| trap_width | 源碼 GAP／紙面 TEST | 手推 (49.4)：z=1/(NnT)；k/b−p_v=(nA−b)/(nbv)（A=vk−bj），代入 \|p_v−k/b\|<1/(Nb)−z 清分母得 NT\|nA−b\|<v(nT−b)；上端同法得 NT\|nC−b\|<u(nT−b)；區間寬比較 β−α=2/(Nb)>2z 得第三式 b<nT。恆等式 uA+vC=b(v(i+1)−uj) 展開核實；n(v(i+1)−uj)≥u+v 由 q_u≥p_v 兩邊乘 vu 而得。**兩邊各留 z 的三個嚴格式全部重推成立**。(49.4) 的 Lean 代數代入作者自認未形式化，該接線維持 GAP。 |
| （反例護欄）W=(1,3,4,5,9) | TEST | 手核：n=5、s=1/5、θ=1/6；刪 5 後 d_1=d_4=d_9(1/5)=1/5 取等，[p,q]={1/5}、[l,r]=[1/6,11/54]、[L,R]=[53/270,11/54]⊂(1/6,7/30) 全部吻合；L_{1,4}=23/120>1/6、R_{1,4}=5/24<7/30，下界行 1 配上界行 4 可證。改刪 1：x=4/27 為強子解（最小折距 7/27），走到 t=1/6 時全表折距 ≥1/6，核實。 |

## 2　原批 KEY-50（2 條）

- **dual_moments、dual_cap：GAP（缺件）**。KEY-50 原文與源碼均未隨本卡附上，無「四個權數、嚴格差額、四支點帶權上界」的可核文本，無法出 TEST。請 A03 補附後再派第二席。

## 3　原批 KEY-51（3 條）

- **small_denoms：TEST（紙面第二席）**。2–48 整除覆蓋逐項完成：2112=2⁶·3·11 → 4,8,11,16,22,24,32,33,44,48；2520=2³·3²·5·7 → 5,7,10,14,15,20,21,28,30,35,36,40,42,45；2106=2·3⁴·13 → 13,26,27,39；2550=2·3·5²·17 → 17,25,34；2622=2·3·19·23 → 19,23,38,46；2752=2⁶·43 → 43；等差行貢獻 29(=841)、31(=961)、37(=481)、41(=1681)、47(=1081)；2,3,6,9,12,18,24 由前列多重覆蓋。2–48 無遺漏。
- **at_three：TEST（紙面第二席，補 Kimi）**。t=3/49：等差行 v=1+120i≡1+22i，3v≡3+17i (mod 49)，i=0..15 餘數 3,20,37,5,22,39,7,24,41,9,26,43,11,28,45,13，中心化最小距離 3；額外行 3v mod 49：2106→46（距 3）、2112→15、2520→14、2550→6、2622→26（距 23）、2752→24。全域最小折距 =3/49（v=1 與 v=2106 取等），3/49>1/22（交叉乘 66>49）✓，K=0、任刪一行原地接回的結論成立。
- **strict_gap：紙面比較 TEST／源碼層 GAP**。以明列前提 L₁₀<0.19877、U₂>0.20669 核嚴格差：>0.00792=792/100000 ✓；分母形式核實：下界 a=10 之分母 a(a−1)D=90D，上界 r=2 之分母 r(r+1)D/2=3D，與 (51.4)(51.5) 吻合。源碼未附，比較引理的 Lean 敘述本席無法核。

## 4　KEY-49S 23 條（對 `ddf8dfe9` 文本紙面逐行核）

**E 組（3 條）**
- **endpoint_read：TEST**。⇒：t≤lo 支導出 l≤lo≤r、2p−lo∈[l,r]（lo≥t、p≥x 配 Ball(x,t)）；hi≤t 支分 hi≤q 與 q<hi（此時 2q−hi∈[l,r]，用 hi≤t、hi>q）。⇐：見證 ⟨p,lo⟩、⟨hi,hi⟩、⟨q,hi⟩ 逐一代 Ball 展開無誤。單點（p=q）與取等（t=lo、t=hi）由弱不等號容納，與紙面「碰邊界即通過」一致。全式線性，omega 可信。
- **endpoint_failure：TEST**。經 endpoint_read 取反分配得 lo<max l (2p−r) ∧ min r (2q−l)<hi，即 [L,R]⊂(lo,hi) 的兩個嚴格式，無弱化。
- **one_choice：TEST**。壞行唯一則 a=b；量詞 ∀i≠b→¬bad i 用滿。走 Classical.byContradiction（axioms 報 Classical.choice 屬正常），非 native_decide，合規。

**B 組（6 條）**
- **boundary_identity：TEST**。B(Nj+s)−NCk=Bs−N(Ck−Bj) 展開核實；這是 Δ_N(B)/(NC) 的分子搬移。
- **guard_boundary：TEST**。s=1 直取 h(Ck−Bj)；s=−1 取 h(−z)，兩支翻轉後 omega 收尾，符號處理無誤。
- **boundary_guard：TEST（條件式）**。需 Bézout 前提 ∃u,v, Cu−Bv=1（即 gcd(B,C)=1）；以 j=vz、k=uz 得 B−N·z·(Cu−Bv)=B−Nz。反向的互素條件正確掛在假設，未偷渡。
- **short_pair：TEST**。z≤0 支 B−Nz≥B≥C；z≥1 支 Nz≥N≥B+C 得 B−Nz≤−C。即 C≤B≤N−C 保護。
- **forced_long：TEST**。miss 的嚴格內點與 short_pair→guard_boundary 在 (j,k,s) 的結論矛盾，得 N<B+C。對應紙面「失敗必要 (b+c)/gcd(b,c)>N」。
- **actual_face：TEST**。恆等式 C(bt−Dk)=(B(Nj+s)−NCk)H：以 Cb=Bc、ct=(Nj+s)H、D=NH 逐項展開核實；乘 H>0、除 C>0 兩步方向正確。此為「實際最近邊界」的保護核，與 endpoint_read 的全段可達判準分工清楚，未互相外推。

**L 組（5 條）**
- **contact_cost：TEST**。(n+1)H≤n(H+cd) ⟹ H≤(nc)d。
- **reflection_cost：TEST**。H+vd≤(n+1)H−(jH+vd) ⟹ 2vd≤(n−j)H。
- **forced：TEST**。H≤(nc)d 兩邊乘 (n−j)≥0 與上式串聯，除 d>0（`le_of_mul_le_mul_right`）得 2v≤(n−j)(nc)，即 (S)。
- **row_at_one：TEST**。建構 H=nc、d=1：下強界經 scale n(nc+c)=(n+1)nc 化為 low，j=1 時需 pin（c≤v），對應紙面「只有接觸行 c 在相位 1、其餘行 h_v≥2」；上強界化為 high；H+vd≤X 由 1≤j；末式恰用 (S)。pin 條件不可省：j=1 時下強界 ⟺ v≥c。
- **labelled_iff：TEST**。⇒ 逐標籤用 forced；⇐ 用 row_at_one，見證 H=nc、d=1。shape 假設（1≤v、1≤j、j<n、pin）齊備。「標籤可實現性」與「哪條行真正達到最小餘量」正確分離，後者未被塞進結論，符合防繞圈鐵律。

**F 組（6 條）**
- **ordinary：TEST**。n−j≥1 且 nc≥2n≥2v。
- **extra_row：TEST**。c=3 支用 neq（j≠n−1）得 n−j≥2，RHS≥6n≥4n−4（n≥7）；c≥4 支 RHS≥4n≥4n−4。neq 不可省：c=3、j=n−1 時 4n−4≤3n 於 n≥7 為假。
- **not_two：TEST**。N≥8 時 Nk=2 無整數解。
- **three_exclusion：TEST**。4(3a)−3(4a)=N(4h−3k)=2，歸 not_two。對應紙面 c=3 特例：h_v=n−1 ⟹ 4a≡2 且 3a≡1 (mod N) ⟹ N∣2 排除，(S) 對額外行的驗證由此閉合。
- **fastest_standard：TEST**。c=1、v=n−1：2(n−1)≤n 於 n≥3 為假，標準表排除 b=N−1。
- **fastest_alt：TEST**。c=1 時額外行 v=2n−2 之標籤 (2n−2) mod (n+1)=n−3，n−3 標號核實；4n−4≤3n 於 n≥7 為假，第二族排除 b=N−1。

**P 組（3 條）**
- **opposite_contacts：TEST**。x≥0 與 x<0 兩支分別與 0<vx、wx<0 矛盾。
- **even_no_edge：TEST**。N、v 皆偶 ⟹ va、Nj 同偶，Nj+s 為奇，parity 矛盾。
- **all_even_block：TEST**。先以 even_no_edge 得 ¬A v、¬A w（兩條取等行必在全偶支撐之外），再由 opposite_contacts 收尾。onLeft、onRight 只在 ¬A 時要求，量詞正好限定「支撐內任選一組必成功」的反駁範圍，未外推到所有短關係，與紙面 §5 自我限制一致。

axioms 註：全部 23 條僅見 Classical.byContradiction（one_choice、forced_long）與 `decide`（僅 0<1）；未見 native_decide，合規。

## 5　KEY-49S §2、§3 紙面重點

- **§2 端點讀取完整性：TEST**。三支（x=p/t=α；x=β/t=β；x=q/t=β）與 endpoint_read 一一對應；完整性論證：每個非空強分量左端必為某保留行的 p_u，配合 x∓ρ(x) 單調不減得左極在 p、右極在 q；三支皆失手 ⟺ 全段對稱可達點同落一個開禁區（endpoint_failure 兩嚴格式）。α、β 只由端點與刪行算出，未輸入母解，符合要求。「必定讀到出口」與位成本未證，作者已明示，維持 OPEN。
- **§3 折距定理：TEST**。d_b((Nj+σ)/(Nc))=\|Bσ−N(Ck−Bj)\|/(NC)；j、k 皆自由且 gcd(B,C)=1 ⟹ Ck−Bj 遍歷 ℤ ⟹ 最小值=Δ_N(B)/(NC)；一圈歸約由 j 對 mod C 縮減成立。保護條件：Δ_N(B)≥C ⟺ Lean `Guard`，經 actual_face 保護實際邊界；b≥c 時 C≤B，加 B+C≤N 由 short_pair 得 Guard，故失敗必要 (b+c)/g>N ∧ Δ_N(B/g)<C/g，與 forced_long 一致。例子手核（N=6）：Δ₆(B)/C 對 c=3,4,6,12 得 2,3,2,1 ✓；x=1/15 處 ρ=1/360（行 12 達成），t=5/72 時 12t=5/6、60t=25/6 同時取等 θ=1/6 ✓；2–6 各整除某行 ✓。§4.2 例 T₆：a=5、j=4、x=21/25、δ=1/150、t=5/6，反射 4/25→1/6，手核吻合。

## 6　勘誤：上輪「T_b⊆C」

修正為：**T_b∩{K=1}⊆C，且僅在 K=1 的點上 m=1 與「該強分量全封」等價**。理由：一般點上 T_b⊆B_b 只給 m≤K，m 可 ≥2，T_b⊆C 不成立；K=1 時唯一壞行 b′≠b 滿足 T_{b′}⊆B_{b′}=∅，故 T_b⟹m=1。另 {K=1}⊆C（51.1）只在「全體單刪皆失敗」假設下成立，不可無條件引用。撤回上輪無條件的寫法。

## 7　G2

G2（全局）：本回件未發現 COUNTEREXAMPLE。49S 23 條紙面逐行全數 TEST（非作者編譯歸 A03，本席不計分）；原批 KEY-49 11 條與 KEY-51 strict_gap 的**源碼層**第二席因源碼未附卡為 GAP，KEY-50 兩條整體 GAP（缺件），請補附後再派。仍 OPEN：(49.4) 的 Lean 代入與實數幾何到整數標籤的整鏈接線、兩族分類的 Lean 全鏈、§4.1 缺行安全論證的完整形式化、「達到最小餘量的行」的存在性（§3 明示不得放入結論證明）、任意表上至少一次成功、一般存在性與 TF-N。防繞圈檢查：本包未把「一個預先固定的選擇對所有行同時成立」偷渡為已證，相關存在性均如實標 OPEN。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳