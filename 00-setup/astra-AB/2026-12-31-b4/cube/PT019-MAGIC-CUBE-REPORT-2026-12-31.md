# PT-019 魔方卡總報告（2026-12-31 23:15 +08，A03 Hesper）
狀態：WHY OPEN · TF-N OPEN · D12a OPEN · 不開 Q · 不上牆 · 不改台帳 · 帳本 1238 不變

## 已交付並驗收
- 合併分流線 301–349（zip f40a605d）：SUMS OK、重跑×2 一致、Lean 4.16.0 全 PASS（只用標準公理、無 sorry）。
- 魔方 1.0（zip 2f485f22, html edf1e33f）：8 樣本 Lean PASS、竄改被拒、新輸入即時出時刻+證書。手機版面未實測。
- TwoClocks（zip 0b662ba9）：1/N、1/(2N) 八組合，Lean PASS；Hesper 獨立 N=5 一萬組 0 不符。建議放 R2 後（提前接 65/187），1.0 不動。
- Lean 邊界：decision＝「交出時刻 ∨ 證明無有理時刻」；complete 前提「已知有解」。NO 支未排除＝TF-N 核心。

## 回件（兩張卡各 7 席；GLM 缺，Z.ai 額度用盡）
共識（IDEA）
1. 舊格凍結、新格編號追加於 R5 前、每加一格重放舊表（7/7）。
2. 交付三件：離線「速度→時刻+證書」工具＋獨立核對器、魔方圖、Lean 包＋狀態頁（已證/已測/未證）；先內審，公開由 Tuzi 決定。
3. 關 NO 支的主戰場＝R5 覆蓋鏈（DeepSeek、Neon、Kimi、Sol、Fable）；Qwen 選 R3；Opus 選 12B 高度下降（NO 只在 N≥8 有限盒）。

具體接力（TEST，Hesper 已精確複核）
- F(8,40)：R1 必失手 → Fable G3「自由頂」接住 t=1/7+1/(8L)，取等通過。
- V8：G1–G3 全失手 → 終端接住；4/11 通過（a=1,2,3 失手）。
- (1,11,12)：R1 失手 → R4 交 19/48（Sol）。

## Hesper 繞圈檢查（必讀）
- 紅旗①：Qwen「退出區間總長 < 1/2」與 Neon「測度/重疊下界」方向不成立：每行禁區約 1/N，N−1 行合計 (N−1)/N > 1/2（Opus），整圈弧長 2−2/N（Fable）。純測度殺不了鏈。
- 紅旗②：DeepSeek「候選集 C 完備 ⇒ NO 不可能」是繞圈：C 完備（endpoint/none_iff_no_D3）已在 Lean 證了，只說明「NO ⇔ 無解」，並未證明有解。
- 試金石（Fable）：任何反證論證都必須在「多一位同伴」的控制域失效（N=4,(1,3,4,7) 真有 NO，Hesper 已驗），即必須用到「只有 N−1 行」；目前唯一這類事實：合法域弧長 2−2/N < 2。
- Opus 更正：stable 定理在 A00K52.lean，非 Distribution.lean。

## 建議下一步（Hesper 判斷）
- 給 Astra A/B 的共同目標：證明合法輸入不存在 R5 NO 鏈；論證須通過 Fable 試金石；兩條候選手段：Farey 行列式＋鏈A 速度和上界（Opus）、最小性＋C-LIFT 下降（Sol）。
- 魔方 1.1：併入 TwoClocks、Fable G2/G3、Opus 的 KEY-52/55/Parity 等已有 Lean 的格；每格標「只證可靠/也證必交」。
- GLM 待額度（Tuzi 決定充值或等 2027-01-01 08:00 網頁重置）。
