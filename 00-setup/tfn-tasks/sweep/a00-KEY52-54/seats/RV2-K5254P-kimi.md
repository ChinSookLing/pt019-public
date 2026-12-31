Kimi · 梅玫色

# RV2-KEY52-54-PARITY · 非作者數學補審回件（A04 Kimi）

**總計：34 條 TEST，0 GAP，0 COUNTEREXAMPLE。** 巨型 `decide +kernel` 證書（loRay 預算、hiTwo、三條 Remains 的 Cap/enough）本席核到結構與可行性，精確值以雙編記錄（A08 c92f3950、A00-R e726e9d0）為錨；其餘全部逐行手核。

**第 1 項（非作者 Lean 重建，不計分）：** 記錄在案。A08、A00-R 雙編 PASS，本席不重複計分。

---

## 52 B（4 條）

- **A00K52.pass — TEST。** 逆向從 `Accept` 合取 ⟨lo, hi, rows⟩ 經 `Bool.and_eq_true`、`decide_eq_true_eq`、`List.all_eq_true` 逐行還原，與 `acceptB` 的合取式形狀一一對應；正向走 `acceptB_sound`。布林雙向等價成立，公理 [propext, Quot.sound]，無 sorry。
- **A00K52.member — TEST。** 對 xs 歸納：nil 矛盾；cons 分 `if` 兩支，真支 `Option.some.inj` 得 p=x 為頭，假支走 ih 後 `mem_cons_of_mem`。成員方向正確。
- **A00K52.order — TEST。** cons 步對 h 與目標以同一條件 `a` 分支出；`if_pos a / if_neg a` 覆寫後分別 `exact h / ih h`。追加候選串不改變首個命中，保序成立。
- **A00K52.stable — TEST。** `List.flatMap_append` 後直接套用 order，run 層穩定性成立。

## 54 B（6 條）

- **locate — TEST。** 對 Aligned 歸納，頭部命中給 `t.1`，尾部走 ih；列表對齊為同序配對，無重複遺漏。
- **to_accept — TEST。** Ray 解構 17 分量，⟨U<A, A≤N·P⟩、valid、locate 回接、budget 餵入 A00K53 `certified`（已簽）；任意合法權重（1≤a≤q≤N、A·q=a·N·P 窗口內任意 A）均被接受，帶號回接由 certified 層完成。
- **liftRay — TEST。** 凍結輸入構造正確：N=m+1（7≤m 給 2≤N）、`vals I = W` 由 `map_map` + natAbs∘ofNat=id 得證；橋接 `Terminal.iff_hit`（已簽）。公理含 Classical.choice，如實申報。
- **hiRemains — TEST。** 六合取完整：長度 rfl（11 行）；Pos 由 decide；Primitive 用 B 與 B−1 連續整數技巧（g∣B ∧ g∣B−1 → g∣1 → g=1）手核成立；Cap、enough=false 為 kernel decide，雙編背書；¬Ray 接 hiNo（R 組）。
- **loOld — TEST。** `enough 12 lo = false` 單點 decide，各測試模數由 kernel 全覆蓋，雙編背書。
- **thirdRemains — TEST。** 結構同 hiRemains；third 與 hi 僅末行不同（41588223233356800 = 36B），Primitive 仍由 B、B−1 給出，與末行無關 ✓。

## 54 S（14 條）

- **final_reduction — TEST。** `Terminal.project` 展開後雙向：正向丟 ¬Ray 直接用 h；反向 `by_cases Ray`，是則 liftRay、否則補第六合取成 Remaining。二分窮盡，無遺漏。
- **complete_if — TEST。** run 命中走 `sound`；未命中由 `with_engine` 得 ¬Solution，與 `final_reduction.mpr solved I` 矛盾。明確為條件式，solved 前提如實保留，未冒充 TFN_Exists。
- **hiSafe — TEST（全手核）。** N=12，a=3，D=24B，閾值 min ≥ 2B。逐行折距（r = 3v mod 24B）：

| v | r | min(r, D−r) |
|---|---|---|
| B−1 | 3B−3 | 3B−3 |
| B | 3B | 3B |
| 12B | 12B | 12B |
| 12B + jB/8 + 1（j=1..8，第八擾動行 j=8 = 13B+1） | 12B + 3jB/8 + 3 | 93B/8−3, 45B/4−3, 87B/8−3, 21B/2−3, 81B/8−3, 39B/4−3, 75B/8−3, 9B−3 |

全部 ≥ 2B，約束行為 B−1（3B−3）。零公理。
- **loRay — TEST（結構手核＋雙編錨）。** 參數 q=1, a=1, b=B−1, L=scale/(B−1), U=2L, P=scale, A=12·scale。手核：least 成立（B−1 為 lo 最小元）；A·q = a·N·P 兩側同為 12·scale ✓；A ≤ N·P 取等（合法）✓；U < A ✓；P = L·b 要求 (B−1)∣scale（decide 證書）。Aligned 11 個 cons 與 lo 的 11 行同序，見證依次為 v−1 形（B−2, B−1, 12B−1, …）。各 band E = x+1 ≈ 1.6e139 > U ≈ 3.3e138，quota 全走小分支，預算 L+costSum ≤ U 結構可行；精確值由 kernel 雙編背書。
- **loHit — TEST。** liftRay（m=11）rfl + Pos + loRay 接回；僅斷言 Hit 存在，未聲稱等於 JS 首解 ✓。
- **inMask — TEST。** 見證 i = j−left−1；i < fee 由 j < x+w ≤ right 給出，截減安全（j > x ≥ left → j ≥ left+1）。開端點處理正確。
- **covered_bad — TEST。** Bad 的方程 j = E + Q + k·N·Q 與三分支完全咬合：k=0 入 s.mask（E < E+Q < E+2Q ✓），k=1 入 t.mask（E+NQ < E+(N+1)Q < E+NQ+2Q ✓），k≥2 由 2NQ ≤ kNQ 與 j ≤ U ≤ E+2NQ 矛盾排除 ✓；首支 U ≤ E 由 omega 直接矛盾（含 E=U 邊界）。
- **two_accept — TEST。** hole 由 fee_s+fee_t ≤ L < 2L 給出共同 j；解 ⟨N·P−j, N·P⟩，0 < a 由 j < 2L < N·P；逐行走 locate → ¬Bad（j ≤ 2L ✓）→ pass_row → rc_abs 帶號。同一 j 對所有行同時成立是**推出**而非預設。
- **two_hit — TEST。** 凍結橋同 liftRay，帶號與正表轉換一致。
- **reduced — TEST。** 正向丟 ¬TwoSpans；反向 `by_cases TwoSpans` 分流 two_hit / h，依賴閉合。
- **hiTwo — TEST（結構手核＋雙編錨）。** b=B−1（hi 最小元 ✓），L=sizeHi/(B−1)，P=sizeHi；spans s=[11c1, 13c2]、t=[23c1, 25c2]（c1=sizeHi/(13B+1) < c2=sizeHi/(12B)），fee 和 ≈ 0.55·sizeHi/B < L 可行；11 cons 對齊；大 band 走 Covered 左析取（E ≈ 1e149 > 2L）。精確值 kernel 雙編背書。
- **tooFast — TEST。** 3N·b ≤ v 經 Matches 方程消 N、消 b 得 3NQ ≤ L；Covered 兩析取分別需 2L ≤ E 或 2L ≤ E+2NQ，但 E+Q ≤ NQ 給 E+2NQ < 3NQ ≤ L < 2L，精確失效不等式閉合。`generalize N*(L*b) = D` 的內聯歸納正確。
- **thirdLimit — TEST。** least 給 b ≤ B（B ∈ third，1∣B），36B 行作證 36b ≤ 36B ✓，量詞覆蓋所有最小行。
- **nonempty — TEST。** 同一見證 third 同時滿足 Remaining、¬TwoSpans、Hit（3, 24B, thirdSafe），全合取閉合。附核：thirdSafe 末行 36B → r = 108B mod 24B = 12B，min = 12B ≥ 2B ✓（形式簽屬 R 組/A03）。

## Parity B（10 條）

- **shift — TEST。** 兩情形手核：r<d 時 dist 和 = r+(d−r) = d；d≤r 時 = (2d−r)+(r−d) = d。**邊界 r=d**：(d+d) mod 2d = 0，dist(d)+dist(0) = d+0 = d ✓。`Nat.mod_eq_sub_mod` 使用正確。
- **oneOdd — TEST。** 由 shift 得 N·dist r + N·dist r′ = N·d ≥ 4d；若兩項皆 < 2d 則和 < 4d，矛盾。純單位二選一，未夾帶全表降人 ✓。
- **hit_lo — TEST（全手核）。** N=12，a=3/2048，閾值 min ≥ 171。基剩 B ≡ 1280、B/8 ≡ 672 (mod 2048)：

| v | r=3v mod 2048 | min |
|---|---|---|
| B−1 | 1789 | 259 |
| B | 1792 | 256 |
| 12B | 1024 | 1024 |
| 9B/8+1 … 2B+1（j=9..16） | 1763, 1731, 1699, 1667, 1635, 1603, 1571, 1539 | 285, 317, 349, 381, 413, 445, 477, 509 |

- **hit_hi — TEST（全手核）。** a=1/2048：min 依次 769, 768, 1024, 351, 321, 993, 383, 289, 961, 415, 257，全 ≥ 171 ✓。
- **hit_third — TEST（全手核）。** 前十行同 hi；末行 36B ≡ 1024，min = 1024 ✓。本證書獨立於 1/(8B)，未沿用其兩席 ✓。
- **hit_OEO_A — TEST。** (1,4,5)，a=1/3：r = 1,1,2，min 全 = 1，4·1 = 4 ≥ 3 ✓。
- **hit_OEO_B — TEST。** (1,4,9)，a=3/8：r = 3,4,3，min = 3,4,3 ≥ 2 ✓。
- **hit_standard6 — TEST。** (1..5)，a=1/6：min = 1,2,3,2,1；v=1、v=5 取等 6=6（取等合法）✓。
- **hit_Kimi — TEST（全手核）。** a=7/32，閾值 4：r = 7,13,27,27,16,8,24，min = 7,13,5,5,16,8,8 ✓。
- **hit_Neon — TEST（全手核）。** a=7/64，閾值 8：r = 13,54,36,50,32,43,37，min = 13,10,28,14,32,21,27 ✓。

---

## G2 回答

**沒有。** final_reduction/reduced 是全稱化歸，Hit 在結論側；complete_if 的 solved 為如實保留的條件前提；TwoSpans/Ray 只作條件假設，由 hiTwo/loRay 構造、tooFast/thirdLimit 排除，未進全局前提；nonempty 與八條 hit 為構造性見證。two_accept 的共同 j 由 hole 定理**推出**，未回到「一個預先固定的選擇對所有行同時成立」——防繞圈檢查通過。

**54 R 備註：** 雙遍驗收確認屬 A03 職責，本席不代簽；§7 所引哈希（A08 c92f3950、A00-R e726e9d0）與簡報一致，記錄在案。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账