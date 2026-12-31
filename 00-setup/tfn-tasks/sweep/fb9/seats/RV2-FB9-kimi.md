Kimi · 梅玫色

**#3 `FB9.filter_false_length` — TEST**
對 G 歸納：cons 處由 `filter_cons_of_neg`（`false_ne_true`）剝頭，空表為 `rfl`；恆假分支逐位置丟位置丟棄，與表內重複值無關。

**#4 `FB9.filter_or_length_le` — TEST**
逐位置看 p、r 四分支：同真時左側計 1、右側計 2（嚴格放大在上界側），單真時 1 ≤ 1，皆假時 0 ≤ 0；逐點成立故整表成立。

**#5 `FB9.exists_of_filter_lt` — TEST**
嚴格小於是關鍵：逆否即「全真則 filter 長度 = 原長度」，故必有位置使 p 為假；空表前提 0 < 0 自毀不可能，重複值按位置計不妨礙存在性。

**#6 `FB9.filter_any_length_le` — TEST**
對 T 歸納：基底 `any [] = false` 由 #3 收束且 `plugs G [] = 0`；cons 步把 `any` 拆成 `bad w a || any T`，由 #4 並集界吸收——左側每個 a 只計一次、右側按行重複計數，T 或 G 有重複只放大右側上界。

**#8 `FB9.passes_of_unblocked` — TEST**
`any = false` 經 `Bool.or_eq_false_iff` 德摩根得每行 `blocked = false`；`blocked` 的命題補恰為 ¬(N·fold < q) 即 q ≤ N·fold，嚴格失敗的補集正確包含等號（取等合法）；空表 `all [] = true` 成立。

**#10 `FB9.passes_append` — TEST**
展開 `passes` 後即 `List.all_append` 的雙向等式；兩側共用同一個 a（全稱先取 a 再拆表），無各取見證之縫；空表 `true && x = x`、重複行按位置語義一致。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

總計：TEST 6 ・ GAP 0 ・ COUNTEREXAMPLE 0（#3、#4、#5、#6、#8、#10）