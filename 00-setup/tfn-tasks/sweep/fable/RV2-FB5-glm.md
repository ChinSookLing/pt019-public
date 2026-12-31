GLM · 靛藍

逐條核讀結論如下（依 A00-R 清單邊界逐一驗算）：

**1. `add_mod_addm` — TEST**
$d>0$，記 $y=Y\bmod d<d$、$z=Z\bmod d<d$。`Nat.add_mod` 後得 $(y+z)\bmod d$。因 $y+z<2d$，至多減一次 $d$ 即落入 $[0,d)$，`addm` 恰只做一次減法，符合。邊界核對：
- $y+z=d$：走 `if_neg` 支，`mod_eq_sub_mod`（$d\le y+z$ 成立）得 $(y+z-d)\bmod d=0$，與真模一致。
- $d=1$：強制 $y=z=0$，走 `if_pos` 支，$0\bmod 1=0$，成立。
無缺口。

**2. `neg_mod` — TEST**
前提 $(Z+Z')\bmod d=0$，經第 1 條改寫為 `addm d z z' = 0`。兩餘數均 $<d$，故只有兩種可能：
- $z+z'<d$：`addm` 返回 $z+z'=0$，得 $z=z'=0$；右側 `subm d 0 0` 走 $z\le 0$ 支返回 $0$，兩邊相等。
- $z+z'\ge d$：`addm` 返回 $z+z'-d=0$，即 $z+z'=d$。若 $z=0$ 則 $z'=d$ 與 $z'<d$ 矛盾（此情形實際不可達，omega 由矛盾閉合）；若 $z>0$ 則 $z'=d-z$，右側 `subm d 0 z` 走 else 支返回 $0+d-z=d-z$，相等。
清單所列邊界「$Z\bmod d=0$ 則另一餘數也為 0」正確：$z=0$ 時 $z+z'<d$ 支強制 $z'=0$，另一支不可達。無缺口。

**3. `addm_neg` — TEST**
$y,z<d$。`subm d 0 z` 在 $z=0$ 時返回 $0$，此時左側 `addm d y 0`：$y+0=y<d$ 返回 $y$；右側 `subm d y 0` 走 $0\le y$ 支返回 $y$。$z>0$ 時 `subm d 0 z` $=d-z$，於是左側為 `addm d y (d-z)`，即判斷 $y+(d-z)<d$，等價於 $y<z$：
- $z=y>0$：$y+(d-y)=d\not<d$，恰好進位，返回 $y+(d-y)-d=0$；右側走 $z\le y$ 支返回 $y-z=0$，相等。清單邊界正確。
- $z<y$：$y+(d-z)\ge d$，返回 $y-z$；右側同為 $y-z$。
- $z>y$：$y+(d-z)<d$，返回 $y+d-z$；右側走 else 支返回 $y+d-z$。
三分支與清單描述完全一致，無缺口。

**4. `sub_mod_subm` — TEST**
純組合：$(Y+Z')\bmod d$ 經第 1 條化為 `addm d (Y%d) (Z'%d)`，經第 2 條改寫 $Z'\bmod d=$ `subm d 0 (Z%d)`，再由第 3 條（前提 `Nat.mod_lt` 提供 $Y\bmod d<d$、$Z\bmod d<d$）直接閉合。確如清單所言：$Y,Z,Z'$ 皆任意自然數，不需要 $Z\le Y$，也沒有先做自然數截斷減法——減法全部在餘數層（$y,z<d$）由 `subm` 處理。無缺口。

**5. `foldr_step` — TEST**
$y<d$（隱含 $d>0$），$k$ 任意。關鍵點是 `addm` 只減一次，$k\ge d$ 時 `addm d y k` 不是真模和（清單例 $d=5,y=3,k=12$ 得 $10$ 而非 $0$，屬實），但需證的是不等式而非同餘，逐一驗證：
- $y+k<d$ 支：需 $\min(y,d-y)\le\min(y+k,d-y-k)+k$。因 $y\le y+k$ 且 $d-y-k=(d-y)-k$，兩個候選項分別不小於 $\min(y,d-y)-k$，成立。
- $y+k\ge d$ 支：`addm` 返回 $y+k-d$，右側 $\min(y+k-d,\ d-(y+k-d))+k\ge k$（Nat 截斷保證 $\min\ge 0$）；左側 $\min(y,d-y)\le d-y\le k$（由 $y+k\ge d$），故成立。注意此支涵蓋 $d\le y+k$ 的全部情形，包括 $y+k$ 介於 $d$ 與 $2d$ 之間時 $\min$ 取到的非零值，omega 的截斷語義處理無誤。
上層 `fold_step` 僅以 $k=h\bmod d<d$ 調用，$k\ge d$ 的寬鬆情形不會傳播。無缺口。

**總結**：五條均 TEST。清單所列全部邊界（$y+z=d$、$d=1$、$Z\bmod d=0$、$z=y>0$ 進位、$z<y$ / $z>y$、無 $Z\le Y$ 前提、$k\ge d$ 截斷）經紙面核對與證明文本逐支比對，均與陳述一致，未發現反例或缺口。第 1 項「非作者 Lean 重建」不計分，本次僅為數學核讀。

終端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账