GLM · 靛藍

以下按補審單逐條裁定（共同區 26 + GLM 區 6 為本席應審 32 條；Kimi 區 2 條為非作者代審，型別與證明照單核對）。行號依各自模組。

## 共同區（26 條）

1. **`Relay64.trace_of_reach` L31 — TEST**：對 `Reach` 歸納逐一鏡像兩個構造子（start 給空邊列、step 在舊列前加 `(x,y)`），存在性證畢，無缺口。
2. **`Relay64.trace_of_reach` 之後 `Relay64.trace_valid` L38 — TEST**：對 `Trace` 兩構造子分類，終點有效性分別來自 start 的 `hx` 與 next 的 `hy`，覆蓋起點與延長兩情形。
3. **`Relay64.edge_data` L43 — TEST**：對 Trace 歸納，頭邊用 `trace_valid t`、`hy`、`j`，尾邊用歸納假設，`∀ e ∈ E` 量詞與方向（fst 舊、snd 新）均與構造一致。
4. **`Relay64.half_prefix` L53 — TEST**：start 情形由 `hp` 得 `0 < x.v` 與 `ht: x.v ≤ 0` 矛盾；next 情形或遞迴取舊前綴並以 `mem_cons_of_mem` 補邊集包含，或經 Relay61 已簽之 `no_skip` 得 `2*y.k = y.v` 後取整段為 G；型別只要求邊集包含，業已逐邊給出。
5. **`Relay64.least_of_nat` L204 — TEST**：`Nat.strongRecOn` 下若存在更小見證則強遞迴，否則 `Nat.le_of_not_gt` 證 a 即最小，是獨立於其他引理的良序論證。
6. **`Relay64.minimal_of_not_why` L214 — TEST**：先對 N 取最小（`least_of_nat` 於 `∃ W, Bad n W`），再對同一 n 下 `V.sum` 取第二層最小，`hs ▸ ms` 完成同人數的總和比較，兩次良序層次分明。
7. **`Relay64.smaller_safe` L229 — TEST**：`nonempty_of_size hm hl` 供非空，`no_full_iff_safe` 把 ¬Full 轉為 Safe；若 Full 則 `Bad M W` 與 `m.2.1` 得 `N ≤ M`，與 `M < N` 矛盾，敘述如型別所示成立。
8. **`Relay64.sum_strict` L243 — TEST**：對 V 歸納，成員在頭時用尾段 `sum_map_le` 加頭項嚴降，在尾時用歸納假設，標籤嚴降與位置成員的分開處理正確。
9. **`Relay65.old_le` L41 — TEST**：對 E 歸納，基例 `le_refl`，匹配邊時 `ih` 經 `le_max_right`、不匹配時直接 `ih`，含無入邊情形。
10. **`Relay65.edge_le` L51 — TEST**：對 E 歸納，頭邊（`subst` 後）用 `le_max_left`，尾邊兩分支分別經 `le_max_right` 或直取 `ih`，任意邊位置與相同目標 `e.2.v` 均覆蓋。
11. **`Relay65.push_le` L64 — TEST**：遞迴時把量詞弱化到尾段（`mem_cons_of_mem`），頭邊匹配時 `Nat.max_le` 同時收新需求與尾段上界，上界量詞完整。
12. **`Relay65.stage_pos` L77 — TEST**：對 i 歸納，第 0 輪 `stage … 0 v = 1`，其後每輪經 `old_le` 單調保正；`push/stage` 對全體 Nat 定義，表外標籤同函數涵蓋。
13. **`Relay65.good_edges` L82 — TEST**：由 `edge_data t e he` 取 `.1.1` 與 `.2.1.1` 即兩端速率成員，無額外假設。
14. **`Relay65.fixed_of_fits` L98 — TEST**：`push_le` 取 `h0 = le_refl`、入邊條件經 `need_iff.mpr (hf _ he)`，與 `old_le` 作反對稱；表外或無入邊的 v 使入邊量詞真空，等式仍成立。
15. **`Relay65.stable_next` L105 — TEST**：`funext` 逐點套 `fixed_of_fits` 得 `stage (i+1) = stage i`，改寫後即原 Fits，固定點推論獨立於終止上界。
16. **`Relay65.sum_one` L128 — TEST**：對任意 V 歸納，第 0 輪標籤恆為 1，逐項和即 `V.length`。
17. **`Relay65.reduction` L181 — TEST**：`least_solution` 給 `leastLab ≤ id` 於 V，`sum_strict hl hv lt` 得嚴降，`least_full` 對同一張 `V.map leastLab` 給 Full，兩結論出自同一改表。
18. **`Relay65.left_half` L192 — TEST**：`Join.1` 兩倍後與 `2*y.k ≤ y.v` 乘 `x.v` 合併，再以 `hy : 0 < y.v` 作 `Nat.le_of_mul_le_mul_left` 消去，乘法消去與正性齊備。
19. **`Relay65.applies_to_trace` L200 — TEST**：對 Trace 歸納，頭邊直接套 `all`（x 有效性來自 `trace_valid t`），尾邊經 `left_half (p _ hy.1)` 傳遞半圈條件後用歸納假設，端點條件 `ht` 用於頭邊。
20. **`Relay65.change_le` L218 — TEST**：`split` 後替換分支 `c ≤ b = v`、未替換分支 `v ≤ v`，皆由 `omega` 收尾，含 b 不在表之情形。
21. **`Relay65.change_pos` L222 — TEST**：替換點用 `hp : 0 < c`，其餘點用 `p _ hv`，任意 b（含不在表）均成立。
22. **`Relay65.incoming_suffices` L230 — TEST**：左端經 `change_le hc` 放大，`y.v = b` 時套 test，否則 `change` 在 y.v 處為恆等並用 `fit_id hn j`；test 量詞涵蓋全部 Valid 節點對（含自邊 x = y），是全稱判準而非個案。
23. **`Relay65.no_minimal_change` L242 — TEST**：`half_of_full` 由 Minimal 的 Full 取真半鏈，`applies_to_trace` 給 change 的 Fits，`rigidity` 在 `b ∈ V` 處得 `b ≤ c`，與 `c < b` 矛盾。
24. **`Relay65.family_strict` L331 — TEST**：α = (9h−2)/2，h ≥ 1 時手核：α ≥ 3 > 0；α < 6h−1 ⟺ 9h−2 < 12h−2；α+1 < 6h ⟺ 2 ≤ 3h；2α+1 < 12h−1 同第二式，四項合取全部成立。
25. **`Relay65.triangle_half` L338 — TEST**：具體 Trace 為 ⟨1,0⟩（k=0、1 ∈ V）→⟨3,1⟩→⟨2,1⟩，兩邊 Join 與表 `[1,2,3]` 逐一 `simp` 核過，末點 2·1 = 2 取等成立，非僅改後取等。
26. **`Relay65.triangle_rigid` L342 — TEST**：兩邊 Fit 給 `2·f1 < f3`、`2·f3 < 4·f2`，配正性得 f1 ≥ 1、f3 ≥ 3、f2 ≥ 2，對所有正整數標籤 f 成立（Rigid 定義本就不限合法 Bad，與 [1,2,3] 非 Bad 的註記一致）。

## GLM 補核（6 條）

27. **`Relay64.strictly_smaller` L263 — TEST**：W = `V.map (cap id f)`，長度由 `List.length_map`，總和由 `sum_strict`（`min_le_right` 配 lt）加 `map_id` 改寫嚴降，Full 由 `capped_full`；等長與嚴降的合取逐項給出。
28. **`Relay64.rigidity` L275 — TEST**：反設 `f v < v` 則 `strictly_smaller` 產生等長、總和更小的 Full 表，與 `m.2.2`（同 N 最小總和）矛盾，反向最小性用法正確。
29. **`Relay64.reduced_goal` L286 — TEST**：反證取 Minimal，`h N V m.1` 以 Bad 前件（Minimal.1 即 Bad）得半鏈與 ¬Rigid，而 `fun _ => rigidity m hh` 直接構造 Rigid，矛盾閉合；前件確是對所有 Bad 的全稱。
30. **`Relay65.minimal_test` L177 — TEST**：`exact_test … .mp` 配 `rigidity m h`，把 Minimal 的剛性轉為 leastLab 在 V 上逐點等於 id，是全稱必要條件而非存在性。
31. **`Relay65.old8_incoming` L253 — TEST**：`x.v` 七個成員值 × `x.k < y.k ∨ y.k ≤ x.k` 兩分支以 `omega` 窮盡 Join 兩式與 `2*y.k ≤ 12`；手核佐證唯一解 (14,1)→(12,1)（如 (16,1) 被 Join 第二式 112 < 108 排除），唯一性窮盡成立。
32. **`Relay65.old8_fits` L263 — TEST**：`incoming_suffices` 把檢驗化約到入 12 邊，`old8_incoming` 定邊後 `decide` 核 7·14 = 98 < 9·11 = 99，其餘邊（y.v ≠ 12）由 `fit_id` 覆蓋，全部邊均有歸屬。

## Kimi 區代審（2 條）

33. **`Relay64.sum_map_le` L235 — TEST**：對 V 歸納、`Nat.add_le_add` 逐項相加，任意映射與重複項不受影響（成員量詞逐點給出）。
34. **`Relay65.family_upper` L302 — TEST**：一般 h > 0 手核三組：第一組兩式展開後差為 `3j+1 > 0`，對一切 j 成立；第二組化為 α < 3j+1，由 α < 6h−1 與 j ≥ 2h 得 6h+1 > α；第三組化為 3j+2 < 2α，最緊 j = 3h−2 時 9h−4 < 9h−3 ≤ 2α（`ha.1`），四組式全部覆蓋，非僅 h = 1。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

总计：TEST 34（含代审 2）、GAP 0、COUNTEREXAMPLE 0。