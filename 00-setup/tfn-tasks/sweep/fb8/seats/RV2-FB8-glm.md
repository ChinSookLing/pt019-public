GLM · 靛藍

本卡分工：A 組 4 條已有 GLM 前輪覆蓋，歸非 GLM 席補審；以下逐條補 B 組 16 條。

**#1 `FB8.fold_add_mul` · TEST** — (x + m·q) % q = x % q（Nat.add_mul_mod_self_right），fold 兩分支逐項相同；q=0 時兩邊 % 0 = 0、fold 皆為 min 0 0 = 0。

**#8 `FB8.mediant_left` · TEST** — 右端 = l·v − m·u + m·u + m·v = l·v + m·v = v·(l+m)；截斷減法由前提 m·u ≤ l·v 保證非負。

**#9 `FB8.mediant_right` · TEST** — 左端 = u·l + m·u + l·v − m·u = l·u + l·v = l·(u+v)；m·u 項在截斷合法下恰消。

**#10 `FB8.fold_neg` · TEST** — q>0 時 x%q + y%q < 2q 且 ≡ 0 (mod q)，故或同為 0，或 x%q + y%q = q，此時 y%q = q − x%q，min(x%q, q−x%q) 與 min(q−x%q, x%q) 相同；q=0 兩邊皆 0。

**#11 `FB8.mediant_fold` · TEST** — 第一式由 #8 得 v·(l+m) = D + m·(u+v)，套 #1；第二式由 #9 得 u·(l+m) + D = l·(u+v) ≡ 0 (mod u+v)，套 #10。兩條引理對任意 Δ（含 Δ > u+v、上半週）無條件成立，中項折距等式不需半週限制。

**#13 `FB8.mediant_break` · TEST** — 2D ≤ u+v 且 0 < u+v 給 D < u+v，故 D % (u+v) = D 且 min(D, (u+v)−D) = D（D ≤ (u+v)−D），折距去 mod 後代入 #12；2Δ ≤ u+v 正是相位（半圈）條件，與兩中心時間距離條件 2Δ ≤ uv 未混淆。

**#14 `FB8.break_identity` · TEST** — 展開：u·a·v − u·m·q + v·l·q − v·a·u + q·m·u = v·l·q（u·a·v 與 v·a·u 消、−u·m·q 與 q·m·u 消）= q·(l·v)；兩個截斷前提 m·q ≤ a·v、a·u ≤ l·q 恰是減法合法所需，已逐項對齊。

**#15 `FB8.farey_between` · TEST** — 由 b·c·q = (a·d+1)·q = d·(a·q) + q 及 b·(p·d) = d·(p·b) 得 q = b·(c·q−p·d) + d·(p·b−a·q) ≥ b + d；不需互素或鄰項定義，b ≥ 1 由 b·c = a·d+1 ≥ 1 強制（d = 0 時蛻化為 b = c = 1、a = 0，結論 q ≥ 1 仍成立）。

**#16 `FB8.endpoint_right` · TEST** — v·(N·m+1) = v + m·(N·v)，折距化為 fold (N·v) v = min(v, N·v−v)，由 2v ≤ N·v 得 min = v；對任意 m 無限制，取等合法。

**#17 `FB8.endpoint_left` · TEST** — v·(N·m−1) + v = m·(N·v)，套 #10 化為 fold (N·v) v = v；m > 0 保證 N·m ≥ 2 使 N·m − 1 截斷合法，m ≤ v 非必需。

**#18 `FB8.endpoint_pass` · TEST** — 單行 v：由 #16 fold = v，判據 N·v ≤ N·v 以取等成立；此條只核指定端點，不含時間範圍宣稱。

**#19 `FB8.sealing` · TEST** — passes 對 v::W 是 (v 行判據) && passes W，v 行判據由 #16 為 true，故整表 false ⇒ passes W = false；僅右端、表首對表尾，未越權量化左端或全體小行。

**#26 `FB8.nine_first_break` · TEST** — 末項手核 passes 9 21 2：八行 x = 2v mod 21 之 fold 依序為 4, 3, 9, 10, 8, 6, 4, 7，9·fold 分別 36, 27, 81, 90, 72, 54, 36, 63 皆 ≥ 21；前兩項抽查 13/138 與 17/171 之 v=19 行（fold 13→117 ≥ 54；fold 19→171 = 171 取等）成立，合取整條保留。

**#29 `FB8.six_below` · TEST** — 按行整除即可覆蓋全部 15 個合法候選：q=1 由行 2、q=2 由行 2、q=3 由行 30、q=4 由行 4、q=5 由行 25（或 30）、q=6 由行 30，行被 q 整除 ⇒ x ≡ 0 (mod q) ⇒ fold = 0 ⇒ q ≤ 6·0 對 q>0 失敗；a=0 各 q 亦同。

**#31 `FB8.six_first_break` · TEST** — 13/138：各行 x = 13v mod 138 之 fold 為 26, 52, 23, 49, 24，6·fold = 156, 312, 138, 294, 144 皆 ≥ 138（v=23 行取等）；5/53：fold 為 10, 20, 9, 19, 9，6·fold = 60, 120, 54, 114, 54 皆 ≥ 53。

**#32 `FB8.six_reduced_first` · TEST** — 1/5：各行 x = v mod 5 為 1, 4, 2, 4, 4，fold 為 1, 1, 2, 1, 1，6·fold ≥ 6 ≥ 5 逐行成立；此為指定 1/5，與過往 2/5 核驗不重複。

A 組 #12、#28、#30、#33 依卡歸非 GLM 獨立席，本回件不重複計；#30 與 Relay68.W_D3 同算例，日後只計一次。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

总计：B 組 16 條 — TEST 16 · GAP 0 · COUNTEREXAMPLE 0。