GLM · 靛藍

**再補一席（5 条）**

1. **Handoff57.odd_det** — TEST。u≡v≡1 (mod 2)，故 ul−vk ≡ l−k (mod 2)，由 k、l 异奇偶得 ≡1。
2. **Handoff57.gcd_example** — TEST。A=6、B=3 时 15B−3A=27，|27|<81 且非零；B=−3 时得 −63，同理不被 81 整除；两分支穷尽 hb。
3. **Join58.v8_index** — TEST。由 `three` 得 x/d∈[7/18,11/18]（3x/d 须避开 z=1,2 的 ±1/6 邻域）；Near 7 限 7x/d∈(49/18,77/18)，故 k∈{3,4}；Near 9 限 9x/d∈(7/2,11/2)，故 j∈{4,5}；奇偶条件排除 (3,5) 与 (4,4)，剩 (3,4)、(4,5)；逐一展开：k=3 上界给 28x<13d，j=4 下界给 12x>5d；k=4 下界给 28x>15d，j=5 上界给 12x<7d，与结论逐项吻合。
4. **Join58.v8_edge** — TEST。5/24 各行 v·5 mod 24 折距为 10,6,11,3,12,8,4，乘 8 得 80,48,88,24,96,64,32，均 ≥24（v=9 取等）；19=24−5 折距逐一相同，故 19/24 同过；0<a<d 两条均成立。
5. **Join58.v8_rescue** — TEST。指標部分即 v8_index，兩個 D3 合取即 v8_edge 已驗為真的兩個 decidable 事實，分支對應（(3,4)↔5/24、(4,5)↔19/24）與 v8_index 一致，無新數學內容。

**再補兩席（17 条）**

6. **Peak56.cross** — TEST。兩式相乘得 a·d·c·f ≤ c·b·e·d；c=0 時由 a·d≤0、d>0 得 a=0 故左邊為 0；c>0 時約去正數 c·d 即得。
7. **Peak56.highest** — TEST。Row 速度為正，非空有限表中 lo/speed 的最大值必被某行 r 實現，交乘形式與比值比較等價，並列任取其一皆滿足 ∀ 條件。
8. **Peak56.fits_iff** — TEST。正向：對每行取 lo(a)·y≤a.speed·x 與 b.speed·x≤hi(b)·y 串接並約去 y>0；反向：全部有序對相容即 max 下界 ≤ min 上界，取該有理點並通分為自然數 x/y；空表兩側平凡成立，h=0 時兩側同假（lo=1>hi=0），同一行對由 (a,a) 涵蓋。
9. **Peak56.pair_iff** — TEST。h>0 保證 hi 無截斷，展開 (h·a.lap+1)·b.speed ≤ (h·(b.lap+1)−1)·a.speed 移項即得 h·a.lap·b.speed + a.speed + b.speed ≤ h·(b.lap+1)·a.speed。
10. **Peak56.last_band** — TEST。q=0 與 D>0 矛盾；q≥2 時 D>h·q≥2h≥D 矛盾；故 q=1，再由 h<D≤h+1 得 D=h+1。上界 D≤2h 在 q≥2 分支必要。
11. **Peak56.pinned** — TEST。left 乘 b.speed 並用 eq 換成 hi(b)·a.speed·y ≤ a.speed·b.speed·x，約去 a.speed>0 得 hi(b)·y ≤ b.speed·x，與 right 夾出 b.speed·x = hi(b)·y；再乘 a.speed 用 eq 反向代回，約去 b.speed>0 得 lo(a)·y = a.speed·x。
12. **Handoff57.width** — TEST。Fixed 給 left<L 且 R<right，整數上 R−L < right−L 且 −L < −left，串接即 R−L < right−left。
13. **Handoff57.edge_iff** — TEST。v(nk+d)−l·nu = −(n·Det(u,v,k,l) − dv)，逐項展開核對；嚴格界 ±2u 對稱，取負後雙向等價。
14. **Handoff57.coupling** — TEST。左邊 = v(uj−wk) − w(ul−vk) = uvj − uwl（交叉項 −vwk+wvk 相消）；右邊 = u(wj−vl) = uwj − uvl = uvj − uwl，符號與順序無誤。
15. **Handoff57.even_det** — TEST。u≡v≡1 故 ul−vk ≡ l−k ≡ 0 (mod 2)，同奇偶即得；確未排除零，與描述相符。
16. **Handoff57.short_same** — TEST。A 非零偶數故 |A|≥2，|nA|≥2n；若 n≥u+v 則 |nA−dv| ≥ 2n−2v ≥ 2u，與嚴格窗 |nA−dv|<2u 矛盾（三角不等式於 Int 成立，d=±2 給 |dv|=2v）。
17. **Handoff57.forced_triple** — TEST。取 A=Det(u,v,k,l)：edge_iff 由第一 Block 得 Window，A≠0 為假設，even_det 給 A 偶；B=Det(u,w,k,j)：第二 Block 給 Window，odd_det（k≠j）給 B 奇；C=Det(v,w,l,j)：由 k≡l、k≠j 得 l≠j，odd_det 給 C 奇；末式即 coupling 恆等式 v·B−w·A=u·C，無越界結論。
18. **Handoff57.factor** — TEST。g∣x 即 x=g·t，則 x·y=g·(t·y)，Int 乘法結合律即可，零與負數無礙。
19. **Handoff57.same_center** — TEST。左 = uvx−ul·T，右 = uvx−vk·T，Det=0 即 ul=vk，兩側相等；確無除法或正性前提。
20. **Join58.least** — TEST。有限表上對滿足 P 的成員取速度最小者，對 List 歸納（或強歸納於速度）即得，任意 P 與同速並列皆可。
21. **Join58.skip_levels** — TEST。mono 在 hj 下給 x≤y，故 j < m+x ≤ m+y，即 j < m+y。
22. **Join58.lower_iteration** — TEST。m+x ≤ m+y ≤ p，Nat 加法單調與傳遞即可。

22 条全数 TEST，无 GAP、无 COUNTEREXAMPLE。建议按补审单分工：GLM 覆盖 gcd_example、v8_index、v8_edge、v8_rescue 及后 17 条，odd_det 交 Kimi 补第二席。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账