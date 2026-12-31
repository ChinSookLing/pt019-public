Kimi · 梅玫色

PT-019 · RV2-K5658 · Kimi 補審回件（odd_det 一席＋後 17 條一席；gcd_example、v8_index、v8_edge、v8_rescue 四條按分工歸 GLM，此處不重複佔席）

**Handoff57.odd_det** — TEST：u≡v≡1 使 Det≡l−k (mod 2)，異奇偶給出奇數；Lean Int emod 對負奇數同取 1。對應 forced_triple 中 C=Det(v,w,l,j) 的 l,j 一致。

**Peak56.cross** — TEST：a·f·d ≤ c·b·f ≤ e·b·d 兩步代入後以 d>0 消去，b、f 無需正性（b=0 時 ab 迫使 a=0，結論仍真）。

**Peak56.highest** — TEST：lo a·r.speed ≤ lo r·a.speed 是有限非空表上的全預序（交乘傳遞），最大元存在且含並列；只給最大下界行，不妄稱最高門檻 P 存在。

**Peak56.fits_iff** — TEST：正向交乘後消 y>0；反向取 highest 之行 r，令 x=lo r、y=r.speed>0，Pair r a 恰補上界半邊；空表兩側同真，同一行 Pair a a 即 lo≤hi（h≥2），與 Fits 一致。

**Peak56.pair_iff** — TEST：h>0 保證 h·(i+1)≥1，截斷減法可按 (m−1)·n=m·n−n 展開，整理即得；h=0 時 a.speed=1、b.speed=0 確為反例，正 h 前提不可省。

**Peak56.last_band** — TEST：hq<D≤2h 迫使 q<2，q=0 與 D≤(h+1)q 矛盾，故 q=1、D=h+1；h=1,q=2,D=3 顯示 D≤2h 不可漏，與原審提示相符。

**Peak56.pinned** — TEST：兩側乘 b.speed 後以 eq 夾出等式，消去依賴 Row 內建正速（若容許 b.speed=0，hi=0、y=0、x=1 即成反例，故該結構前提不可剝離）；y>0 僅在有理點解讀時另給，本條等式無需。

**Handoff57.width** — TEST：L≥left+1、R≤right−1 給 R−L≤right−left−2<right−left，是全段寬度界而非同速間距。

**Handoff57.edge_iff** — TEST：v(nk+d)−l·n·u = −(n·Det−d·v)，窗界 ±2u 對稱，任意整數 d（含 0）雙向成立；實際端點另取 d=±2 不影響本條。

**Handoff57.coupling** — TEST：展開 v(uj−wk)−w(ul−vk)=u(vj−wl)，Plücker 型恆等式，符號與變數順序核對無誤。

**Handoff57.even_det** — TEST：同奇偶給 Det≡l−k≡0 (mod 2)；不排除零正確，Det=0 與負值皆滿足 %2=0。

**Handoff57.short_same** — TEST：A 非零偶給 |nA|≥2n，窗給 |nA−dv|<2u，加 |dv|=2v 三角不等式得 2n<2u+2v；u≤0 時窗為空、前提自相矛盾，無反例。

**Handoff57.forced_triple** — TEST：取 A=Det(u,v,k,l)、B=Det(u,w,k,j)、C=Det(v,w,l,j)：兩窗由 edge_iff，A 偶由 even_det，B、C 奇由 odd_det（l,j 異奇偶由 same+opp 傳遞），vB−wA=uC 由 coupling；合取封閉，且誠實不推出最寬或 CRT 逆向。

**Handoff57.factor** — TEST：x=g·t ⇒ x·y=g·(t·y)，整數含零與負數成立，無正性需求。

**Handoff57.same_center** — TEST：Det=0 即 ul=vk，代入 u·v·x−u·l·T = u·v·x−v·k·T 即等，無需除法或正分母。

**Join58.least** — TEST：滿足 P 的成員速度構成 Nat 有限非空子集，最小元存在；同速任取其一、P 任意皆成立。

**Join58.skip_levels** — TEST：由 mono hj 得 x≤y，j<m+x≤m+y；僅做不等式傳遞、不形式化 X 單調性，與題述範圍一致。

**Join58.lower_iteration** — TEST：m+x≤m+y≤p，純上界傳遞，無迭代程序聲稱。

小結：18 條全 TEST，無 GAP、無 COUNTEREXAMPLE。唯一需記錄的依賴是 pinned 與 fits_iff 隱含 Row 正速前提，屬結構內建，非漏洞。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账