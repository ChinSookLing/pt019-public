GLM · 靛藍

**逐條補審（10 條，均按原型別、不額外假定 N 下界或非空）：**

1. **Relay79.short_of_link — TEST**：由 i.2（N·k·d < N·M·a + d）兩邊乘 q>0、j.1（N·M·b < N·k·q + d）兩邊乘 d>0，q·N·k·d = d·N·k·q 得 N·M·b·d < N·k·d·q + d·q < N·M·a·q + 2·d·q，即 Thin；正性僅用 0<a<d 與 0<b<q，全步對任意 N、M（含 0）成立，N≥4 只出現在 segment_iff，不在本條。

2. **Relay79.per_point — TEST**：正向對 Point 的兩個析取支分別套用 Ends 的 .1/.2；反向對每個 e∈E 用 ⟨e,he,.inl/.inr ⟨rfl,rfl⟩⟩ 兩次調用 h，E 為空時兩側皆空真，逐點等價無算術、無 N 假定。

3. **Relay79.point_safe — TEST**：rfl 把 換成 或，Certified 的第一分量與 .2.1 分量的形狀 ⟨0<x, x<分母, ∀v∈S, 分母 ≤ N·min(v·x%分母, 分母−v·x%分母)⟩ 恰為 Safe N S 於該端點，兩支核對無誤，任意 N 成立。

4. **Relay80.double — TEST**：取 k=j−i；j≥i 時 N·w·(e−a) = N·w·e − N·w·a < (N·j·d + d) − (N·i·d − d) = N·(j−i)·d + 2d，另一側由 jc.2 與 ib.1 同法得 N·(j−i)·d < N·w·(c−b) + 2d；j<i 截斷為 k=0 時，由 N·i·d ≥ N·j·d + d（N≥1）得 N·w·(e−a) ≤ d−2 < 2d、右式 0 < ·+2d 成立，N=0 時兩側化為 0 < 2d，d>0 由 ia.1 強制。特別核讀卡例 N=1,w=1,d=5,(a,b,c,e)=(1,2,3,4),i=1,j=0：LinkBoth 成立（Near 檢查 1<10,5<6,2<10,5<7,3<5,0<8,4<5,0<9 全真），Band 1 1 5 2 1 3 取 k=0 得 3<10 與 0<11 皆真，截斷情形不推翻引理，omega 覆蓋完整。

5. **Relay80.ordered — TEST**：由 a<d 得 0<d（無須 N≥2），Certified 第四分量 a·q ≤ b·d 在 q=d 處為 d·a ≤ d·b，乘法消去（交換後 le_of_mul_le_mul_left）得 a≤b。

6. **Relay81.cut — TEST**：checks 的三元合取逐項對應——0<a、a<d 由前提 omega 得，safe_a 取 .1，0<b 由 0<a≤b、b<d 取 p.2.2，safe_b 取 .2.1，每行商相同取 .2.2（v·a/d = v·b/d 正是 q=d 的第三分量），第四分量 a·d ≤ b·d 由 a≤b 得；S 為空時兩側空真，D3 比較為 d ≤ N·min(...)（非嚴格、取等合法）與 Certified 一致。

7. **Relay81.list_pos — TEST**：List.all_eq_true 給 ∀v∈S, decide(0<v)=true，of_decide_eq_true 逐項轉出；空列 all=true 且 Positive 空真，無算術。

8. **Relay80.single — TEST**：同圈號 k 的 Near 分量直接給 N·(w·b) < N·(k·d) + d 與 N·(k·d) < N·(w·a) + d，r=1 時 r·d = 1·d，rw one_mul 後逐字符合 Band 定義，兩式皆嚴格，無 Certified、無 N 下界。

9. **Relay80.band_of_full — TEST**：masks_iff（已簽前件）把 Full 轉成每個認證段的 LinkBoth；Frame.two 的 a≤e 由 a≤b（ordered g）、b≤c（bc）、c≤e（ordered h）三段鏈接，double 再給 r=2 Band，僅用所取段的認證，不需 Atlas，N≥2 只在 masks_iff 處使用，與聲明一致。

10. **Relay80.start_bound — TEST**：若 w=U+1+x（x≥0），鏈 N·(U+1)·hi + N·x·hi ≤ N·w·hi < N·k·d + rd < N·(U+1)·lo + N·x·lo + 2rd ≤ N·(U+1)·hi + N·x·lo，與 N·x·lo ≤ N·x·hi 矛盾；x=0 時中段直接得 N·(U+1)·hi < N·(U+1)·hi；lo<hi 由反設 hi≤lo 推出 2rd ≤ 0 違反 rd>0；N=0 時 size 即 2rd ≤ 0 自相矛盾故不可達，omega 以原子處理非線性項無缺口。

**總計：TEST 10 / GAP 0 / COUNTEREXAMPLE 0。**

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账