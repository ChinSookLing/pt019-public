Kimi · 梅玫色

# RV2-FB5 · 五條自然數引理補審（Kimi 席）

**1. `add_mod_addm` — TEST（數學成立；按 A00-R 註記「非作者重建，不計分」）**
y,z < d ⇒ y+z < 2d，故一次減法足夠。邊界 y+z=d：走 else 支得 0，與 (y+z) mod d = 0 相符 ✓。d=1：y=z=0，走 if 支得 0 = (Y+Z) mod 1 ✓。證明結構（`Nat.add_mod` + generalize + by_cases + omega）與手核一致。

**2. `neg_mod` — TEST**
z+z' < 2d 且 ≡ 0 (mod d)，故 z+z' ∈ {0, d}。z=0：若 z+z'=d 則 z'=d 與 `hz' : z'<d` 矛盾，omega 以 hz' 關閉此支，只能 z'=0，`subm d 0 0 = 0−0 = 0` ✓。z>0：z+z'=d，z'=d−z，`subm d 0 z` 走 else 支得 0+d−z = d−z ✓。兩支相符，無遺漏。

**3. `addm_neg` — TEST**
z=0：`subm d 0 0 = 0`，`addm d y 0 = y`（y<d 保證 if 支），RHS `subm d y 0 = y` ✓。z>0：`subm d 0 z = d−z`；z≤y 時 y+(d−z) ≥ d 走 else 得 y−z ✓；z>y 時走 if 得 y+d−z ✓。邊界 z=y>0：和恰為 d，不滿足 <d，else 支得 d−d = 0 = y−y，「恰好進位」正確 ✓。

**4. `sub_mod_subm` — TEST**
前三條直接鏈式：`add_mod_addm` → `neg_mod` → `addm_neg`，無額外前提。確認無 Z≤Y 假設；`subm` 內部的 y+d−z 因 z<d 不發生截斷，語義完整 ✓。

**5. `foldr_step` — TEST**
k<d 時 y+k<2d，`addm` 行為即真模加，兩支（y+k<d / ≥d）由 omega 覆蓋，逐項驗算 min 的四種取值均成立 ✓。k≥d 時 LHS = foldr d y ≤ y < d ≤ k ≤ RHS，A00-R 所舉 d=5, y=3, k=12：addm=10、foldr=0，2 ≤ 0+12 仍成立——`addm` 只減一次的截斷使右側偏離真模值，但該方向只會讓不等式更寬 ✓。d=1 時 y=0、LHS=0 平凡成立 ✓。下游 `fold_step` 以 k = h%d 調用，k≥d 支在主定理中不觸發，無污染 ✓。

**結論：** 五條全部 TEST，未發現反例；邊界（d=1、y+z=d、z=y>0、k≥d 截斷）逐項核畢。第 1 條依註記不計分。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账