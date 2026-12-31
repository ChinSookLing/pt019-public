Kimi · 梅玫色

**A 組（補第二席）**

- **#12 `mediant_pass` · TEST**：由 `mediant_fold` 兩行折距皆化為 fold(u+v) D，`passes` 雙合取即坍縮為同一 decide，一般布林式成立。
- **#28 `nine_tenth` · TEST**：q=10, a=1 逐行核：2→2、12→2、15→5、16→4、17→3、18→2、28→2，9·fold 皆 ≥ 18 ≥ 10；行 19 fold=1 得 9 < 10 失手；NINE mod 10 = 2,2,5,6,7,8,9,8 無 0。三合取齊。
- **#30 `six_first` · TEST**：q=7 逐行 fold：2→2、4→3、23→2、25→3、30→2，6·fold 最小 12 ≥ 7。（與 Relay68.W_D3 同算例，只計一次。）
- **#33 `f510_first_lonely` · TEST**：fold 依次 2521、5042、5037、2520；行 2520 得 5·2520 = 12600 取等，端點 D3 成立；其餘 5·fold > 12600。

**B 組（補一席，連 GLM 計兩模型）**

- **#1 `fold_add_mul` · TEST**：`Nat.add_mul_mod_self_right` 直得 (x+m·q)%q = x%q；q=0 時 m·q=0 兩邊同形，全 Nat 成立。
- **#8 `mediant_left` · TEST**：RHS = (l·v−m·u)+m·u+m·v = v·(l+m)，截斷由 h: m·u≤l·v 保證精確。
- **#9 `mediant_right` · TEST**：LHS = u·l+u·m+l·v−m·u = l·(u+v)，u·m 與 m·u 對消，同前提護截斷。
- **#10 `fold_neg` · TEST**：q=0 時假設強迫 x=y=0，兩邊皆 0；q>0 時 y%q = (q−x%q)%q，min 對稱故折距相等。
- **#11 `mediant_fold` · TEST**：左式由 `mediant_left`+`fold_add_mul`、右式由 `fold_neg`（和為 l·(u+v)）；無半圈前提，Δ 超半週乃至超週仍成立，覆核通過。
- **#13 `mediant_break` · TEST**：2D ≤ u+v 且 u+v>0 時 D%（u+v)=D 且 D ≤ u+v−D，故 fold=D；D=0 時兩邊同假。相位條件與正文勘誤一致。
- **#14 `break_identity` · TEST**：展開後 u·a·v 與 v·a·u 互消、u·m·q 與 q·m·u 互消，餘 v·l·q = q·l·v；兩截斷前提齊備。
- **#15 `farey_between` · TEST**：q = b·(c·q−p·d) + d·(p·b−a·q)（行列式 1），兩括號各 ≥ 1，故 q ≥ b+d，無需互素前提。
- **#16 `endpoint_right` · TEST**：v·(N·m+1) = v + m·(N·v)，歸約至 fold(N·v) v = min(v, (N−1)v) = v（N≥2），對任意 m 成立。
- **#17 `endpoint_left` · TEST**：m>0 保證 N·m−1 不截斷失真；v·(N·m−1)+v = m·(N·v)，由 `fold_neg` 歸至 fold(N·v) v = v。
- **#18 `endpoint_pass` · TEST**：由 #16 fold = v，得 N·v ≤ N·v 取等通過，單行表成立。
- **#19 `sealing` · TEST**：表首 v 在自身右端點取等通過（decide = true），false 必出自表尾 W；範圍僅右端、首對尾，與卡述一致。
- **#26 `nine_first_break` · TEST**：5/54 各行 fold ≥ 6（行 12 取等 9·6=54）；17/171 各行 fold ≥ 19（行 19 取等 9·19=171）；2/21 各行 fold ≥ 3（行 12 fold=3, 27≥21）。三合取皆過，末項補足。
- **#29 `six_below` · TEST**：q=1 僅 a=0 fold=0 失手；q=2 由行 2、q=4 由行 4（a=2 由行 2）、q∈{3,5,6} 由行 30（分別 3|30、5|30、6|30）整除封殺全部 a，15 候選全失手。
- **#31 `six_first_break` · TEST**：13/138 fold ≥ 23（行 23 取等 6·23=138，行 30 fold=24）；5/53 fold ≥ 9（行 23、30 各得 fold=9, 54≥53）。兩見證皆過。
- **#32 `six_reduced_first` · TEST**：q=5, a=1：fold 依次 1、1、2、1、1，5 不整除任何行，6·fold ≥ 6 ≥ 5 全過。

總計：20 TEST · 0 GAP · 0 COUNTEREXAMPLE（A 組 4 條連 GLM 成雙席；B 組 16 條連 GLM 成雙席）

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账