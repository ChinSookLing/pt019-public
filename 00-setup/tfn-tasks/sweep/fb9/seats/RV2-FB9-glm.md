GLM · 靛藍

（依分工核 #3–6、#10、#7、#12，共 7 條）

**#3 `FB9.filter_false_length`** — **TEST**
恆假述語下每個表頭都不入 filter（`filter_cons_of_neg`），歸納步即 ih，空表 `rfl`；無缺口。

**#4 `FB9.filter_or_length_le`** — **TEST**
逐位置四種真假中，p、r 同真時左側計 1、右側計 2，其餘三種兩側各計 1 或 0，逐項不等後對錶長求和仍成立；cons 步的 `cases hp <;> cases hr <;> simp <;> omega` 正好覆蓋四分支。

**#5 `FB9.exists_of_filter_lt`** — **TEST**
嚴格 `<` 排除空表（`simp at h`），表頭 p 為 false 即取自身、為 true 時 filter 長度減一後套 ih；重複值不妨礙——只需存在某一位置失敗，不要求唯一。

**#6 `FB9.filter_any_length_le`** — **TEST**
對 T 歸納：nil 時 `any` 恆 false 歸結到 #3；cons 時位置聯集 `bad w a || T.any …` 套 #4 得「首行堵點數 + 其餘行的聯集界 ≤ 首行堵點數 + plugs T」，與 plugs 的逐行加總定義逐項對齊；G、T 有重複時左右同增，不等式方向不變。

**#7 `FB9.exists_unplugged`** — **TEST**
量詞完整：bad 為全稱任取，證明只用 #6（≤ plugs）與前提（plugs < |G|）合成嚴格 `< |G|`，再由 #5 得同一個 a 對所有 w 的 `any` 為 false，正是「一個 a 對所有行同時未堵」，不限於具體 D3 版；組合步驟 `by omega` 合法。

**#10 `FB9.passes_append`** — **TEST**
`List.all_append` 給出 `all (W ++ T) = all W && all T`，是 Bool 恆等式故雙向成立；a 在兩側為同一個固定參數，不存在各取不同 a 的問題；空表與重複行由 all 的定義直接覆蓋。

**#12 `FB9.free_top_example`** — **TEST**
紙面核對：10² ≡ −1 (mod 101)，故 10²⁰ = (10²)¹⁰ ≡ 1 (mod 101)，大行的堵條件化為 fold 101 a ≤ 12；小行條件為 fold(a), fold(2a), fold(3a) ≥ ⌈101/8⌉ = 13。見證 a = 26：fold(26)=26、fold(52)=49、fold(78)=23，三行與大行均通過，故 G 非空且大行在 G 上 plugs = 0 < |G|，`by decide` 的有限證書與此一致；此結論僅及四行算例，未外推。

**總計：TEST 7 · GAP 0 · COUNTEREXAMPLE 0**

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台账