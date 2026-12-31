Kimi · 梅玫色

依 Tuzi 指示 10 条全覆盖（后 3 条为重申确认），逐条独立重算如下。

**1. Relay79.short_of_link** — TEST。同圈號 k 是關鍵：由 i.2 乘 q（q>0 由 Certified 給出）、j.1 乘 d（d>0）相加，得 N·M·(b·d) < N·M·(a·q) + 2·d·q；只用了乘法單調與正的分子分母，對任意 N（含 0、1、3）成立。N≥4 是反向 lap_agrees（段等價）的需求，本方向不經過它，型別不設 N≥4 正確。

**2. Relay79.per_point** — TEST。Point 即 (a,d) 是某 e∈E 的左端 (e.a,e.d) 或右端 (e.b,e.q)；正向按兩種端點分別取 Ends 的對應合取項，反向對每個 e 用 .inl/.inr 造見證。純邏輯改寫，空 E 兩側皆空真，無完整性假定，任意 N、w 成立。

**3. Relay79.point_safe** — TEST。Point 解出 e∈E 後：(a,d)=(e.a,e.d) 取 (atlas.1 e he).1，(a,d)=(e.b,e.q) 取 .2.1；兩種端點的分子分母整對一一對應，無遺漏，任意 N 成立。

**4. Relay80.double** — TEST（截斷分支已按卡內要求單獨重算）。Near 給四式 |N·w·x − N·k·d| < d，見證 k := j − i：
- j ≥ i：N·w·(e−a) = Nwe − Nwa < (Njd+d) − (Nid−d) = N(j−i)d + 2d ✓；N(j−i)d = Njd − Nid < (Nwc+d) − (Nwb−d) = N·w·(c−b) + 2d ✓（b≤c、a≤e 保證 nat 減精確分配）。
- j < i（卡內例 N=1,w=1,d=5、i=1,j=0）：k=0，第二式 0 < N·w·(c−b)+2d 平凡；第一式 N·w·(e−a) < 2d − N(i−j)d ≤ 2d − Nd < 2d（N≥1 且 d≥1；d=0 時 Near 前提矛盾、N=0 時 LHS=0<2d）✓。該例僅要求補此分支論證，引理本身成立。

**5. Relay80.ordered** — TEST。Certified.2.2.2 即同分母條件 a·d ≤ b·d，d>0 由 a<d 推出，Nat.le_of_mul_le_mul_left 消去 d 得 a≤b；重算 d=1 亦成立，無需 N≥2。

**6. Relay81.cut** — TEST。0<a≤b<d ⇒ 0<b 且 a<d；checks 逐行給出 d ≤ N·min(va%d, d−va%d) 與 d ≤ N·min(vb%d, d−vb%d)（兩端 D3 左側 ≥ d，取等合法）以及商相同 va/d = vb/d；末分量 d·a ≤ d·b 由 a≤b。四分量恰好填滿 Certified；邊界重算：N=0 時 d≤0 不可滿足，checks=true 迫使 S 為空、全稱空真，型別一致。

**7. Relay81.list_pos** — TEST。List.all_eq_true.mp 逐項 of_decide_eq_true 得 0<v；空列 all=true 且 Positive 空真，兩側對應。

**8. Relay80.single** — TEST（重申）。LinkBoth 拆 ⟨k,l,h⟩，Band r=1 的兩式即 h.1（N·w·b < N·k·d + d）與 l.2（N·k·d < N·w·a + d），1·d=d；無 Certified、無 N 下界，純定義展開。

**9. Relay80.band_of_full** — TEST（重申）。型別自帶 2≤N（ends_necessary 所需，無隱藏假定）；Frame.one 套 single，Frame.two 套 double，其中 a≤e 由 ordered（a≤b）∘ bc（b≤c）∘ ordered（c≤e）傳遞，lo=c−b、hi=e−a 與 double 的 nat 減見證相容；只需所取段 Certified，不需 Atlas ✓。

**10. Relay80.start_bound** — TEST（重申）。重算：Band 兩式相減得 N·w·(hi−lo) < 2rd；lo<hi 由 size 與 rd>0 反推（否則 2rd ≤ 0 矛盾）；若 w ≥ U+1，則 N(U+1)(hi−lo) ≤ N·w·(hi−lo) < 2rd，與 size（即 N(U+1)(hi−lo) ≥ 2rd）矛盾，故 w ≤ U。0<r·d 為必要前提，型別已含 ✓。

總計：10 條全 TEST，0 GAP，0 COUNTEREXAMPLE；Relay80.double 的 j<i 截斷分支經獨立重算成立，引理在任意 N（含卡內 N=1 例）下為真。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账