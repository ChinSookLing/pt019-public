GLM · 靛藍

以下逐條核對 13 條（正文 (k,v) 對應 Lean ⟨v,k⟩；`w = L/x.v`，`c = N·k·w`，`e = c+w`）。

**1. pass_iff — TEST**
令 z = qd + r，0 ≤ r < d。hz 給 q ≤ v；r = 0 時 k = q = v 合法且 Near 成立（0 < d 兩向皆真）；r > 0 時 qd < z ≤ vd 故 q+1 ≤ v。對 k ≤ v 逐一化簡：k = q 時 Near ⟺ N·r < d（第二不等式 0 < Nr + d 恆真）；k = q+1 時 ⟺ N(d−r) < d；k < q 或 k > q+1 時距離 ≥ d 使嚴格式失敗。故 ∃k≤v Near ⟺ N·min(r, d−r) < d（N=0 時兩側同假，亦成立），取否定即 Pass。

**2. clock_exists — TEST**
對 V 歸納：空表 period = 1 > 0，全稱量詞真空。cons 時 0 < v（Positive 給出）與 0 < period vs（IH）得乘積為正；頭行 v ∣ v·period vs，尾行由 IH 整除 period vs 從而整除乘積。重複行不影響此論證。

**3. weight_eq — TEST**
x.v ∈ V（Valid）與 Clock 得 x.v ∣ L。若 x.v = 0 則 0 ∣ L 蘊含 L = 0，與 0 < L 矛盾，故 x.v > 0；由 `Nat.div_mul_cancel`（即 x.v ∣ L → x.v·(L/x.v) = L）得等式。

**4. weight_pos — TEST**
由第 3 條 L = x.v·(L/x.v)。若 L/x.v = 0 則 L = 0，與 Clock 的 0 < L 矛盾，故 w > 0。

**5. reached_valid — TEST**
對 Reach 歸納：start 建構子直接攜帶 Valid V x；step 建構子的前提含 Valid V y，結論即所需。假設方向無誤。

**6. at_zero — TEST**
c = N·x.k·w L x，代入 k = 0 得 N·0·w = 0，純算術，不涉 Clock/Valid。

**7. at_one — TEST**
c = N·k·w，代入 k = v：N·(v·w) = N·L（第 3 條）。 associativity/commutativity 整理即得 N*L。

**8. near_iff — TEST**
設 w > 0（第 4 條）、L = v·w（第 3 條）、c = N·k·w、e = w·(N·k+1)。右側第一式：N·L·a = w·(N·v·a)，e·d = w·(N·k·d + d)，以 w > 0 消去 ⟺ N·v·a < N·k·d + d；右側第二式同法提出 w：w·(N·k·d) < w·(N·v·a + d) ⟺ N·k·d < N·v·a + d。兩式恰為 Near N d (v·a) x.k 的兩個合取項；全程只用 w 的正性，N、a、d 不需正性。兩個方向（消去與乘回）均成立。

**9. max_bounded — TEST**
對 b 強歸納：b = 0 時由 hex 取 n，hb 迫 n = 0，m = 0 即最大值。b+1 時分兩支：若 ∃n ≤ b 使 P n，對該子謂詞用 IH（hex′ 與 hb′：P n → n ≤ b 由原 hb 截出）得最大值 m，且 P n → n ≤ b+1，m 仍為最大；若無，則 hex 見證 P (b+1)，取 m = b+1，由 hb 全體 P n ≤ b+1。

**10. exit_clock — TEST**
e = N·k·w + w = w·(N·k+1)。右端 = w·(N·k+1)·N·v = N·(N·k+1)·(v·w) = N·(N·k+1)·L = 左端。只用 v·w = L，兩側對 N 為多項式等式，N = 0 時兩側皆 0，無需除 N。

**11. nonempty_of_size — TEST**
若 V = [] 則 length = 0，hs 給 N = 1，與 hn（2 ≤ N）矛盾，故 V 非空，取頭行即成員。全程未用速度正性。

**12. third_control — TEST**
逐項（N=4，注意第二合取項用嚴格 <）：
- ¬Join{1,0}{3,1}：0·3=0 < 1·1=1 真，但 4·(1·1)=4 < 4·0+4=4 為假。✓
- Join{1,0}{4,1}：0 < 1 真；4 < 0+5=5 真。✓
- Join{4,1}{3,1}：1·3=3 < 1·4=4 真；4·(1·4)=16 < 4·(1·3)+7=19 真。✓
- ¬Safe 4 [1,3,4] 1 4：v=4 時 z=4，z%4=0，min=0，4 ≤ 4·0 假。✓
- Reach{3,1}：start{1,0}（Valid）→ {4,1}（上第二式）→ {3,1}（上第三式），兩步 Valid 均成立。✓
- Safe 4 [1,3,4] 5 12：0<5<12；z=5→min(5,7)=5，20≥12；z=15→min(3,9)=3，12≥12（取等合法）；z=20→min(8,4)=4，16≥12。✓
- ¬Full：紙面枚舉可達集。start 僅 {1,0}；從 {1,0} 出發第二式 4·(k·v) < 1+v 迫僅 {4,1}（4·1<5）；從 {4,1} 出發僅 {3,1}；從 {3,1} 出發：v=1 需 12k < 8 不可能，v=4 需 k ≥ 2 且 12k < 19 即 k ≤ 1 矛盾，同 v=3 遞增 k 需 36·Δk < 6 不可能。可達集 = {{1,0},{4,1},{3,1}}，無一滿足 k = v。✓
七個合取項全部成立。

**13. extra_speed_control — TEST**
鏈：start{1,0}；Join 2 {1,0}{2,1}：0 < 1 真，2·(1·1)=2 < 0+3=3 真；Join 2 {2,1}{1,1}：1·1=1 < 1·2=2 真，2·(1·2)=4 < 2·(1·1)+3=5 真。{1,1} 有 k = v = 1，Full 成立。人數條件：length+1 = 3 ≠ 2 屬實，故此為固定對照，非合法輸入反例。

**總結**：13 條全數 TEST，無 GAP、無 COUNTEREXAMPLE。第 12 條的 ¬Full 屬有限鏈枚舉證書（手算三層），非暴力搜索；第 1 條的邊界（r=0、q+1=v、N=0）均已逐項核過。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳