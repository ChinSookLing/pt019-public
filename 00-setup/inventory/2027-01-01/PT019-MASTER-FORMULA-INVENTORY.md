# PT-019｜終端公式資產盤點（Master Formula Inventory）第一輪

A03 Hesper · 2027-01-01 · Tuzi 00:00 指派 · 關網（WEB OFF）· 不開 Q、不改台帳、不上牆、不公開

主表：`PT019-MASTER-FORMULA-INVENTORY.csv`（56 行，一行一條「輸出時刻或化約表格」的公式／構造，不收一般引理）。重建：`python3 build_inventory.py`（每個例子都用精確整數 D3 重算：r=a·v mod D，z=min(r,D−r)，Δ=N·z−D，全部 Δ≥0 才算通過）。

狀態用語：PROOF 只用於 A00-R 已簽項目；其餘一律 TEST／GAP／IDEA。來源不清楚的寫「needs source」，不自行補公式。

## 一　計數

| 項目 | 數目 |
|---|---:|
| 公式／構造總數 | 56 |
| 有無條件保證域（GUARANTEED，條件只讀輸入） | 23 |
| 條件式保證（依歸納假設 IH 或依外供核心） | 9 |
| 判定器（必停，YES 或證明無解；YES 本身不保證） | 3（MC-R5、KEY-60、E2） |
| Lean total（在所述範圍內必命中） | 19 |
| Lean 條件式 total（IH／外供） | 7 |
| 在魔術方塊 1.1 內（本身就是一格） | 12（R1–R5、C1–C6、G1） |
| 與方塊某格同式或已嵌入 | 5（KEY-17、KEY-52、KEY-60、E2、FB-7） |
| 不在方塊內 | 39 |
| 附精確 D3 例子且通過 | 30／30（其餘 26 行標 needs source） |

## 二　不在方塊內、而且直接輸出時刻的公式（22 條）

方塊沒收、但輸出時刻的：

1. **KEY-12C-5** 五人：無 5 倍數 ⇒ 1/5；否則 t_j=(x+j)/5。N=5 全稱，PROOF。
2. **KEY-12C-count** 計數定理：L_p>U_p+E_p ⇒ a/p 或 (aNu+g)/(pNu)，p=2N+g。PROOF。例子 N=5 (1,2,7,10) → 4/11。
3. **KEY-13** 六人：1/6、x+j/3、(k+jM)/(6M)。N=6 全稱，PROOF。
4. **KEY-14** 七人：1/7、s+j/7、k/(7q)。N=7 全稱，PROOF。
5. **KEY-15** 許可模數 k/(Nq)，complete_iff。PROOF。
6. **KEY-16** 偶 N 族的 a/(2N)（xq≡1 mod N）。只限該族，屬方法邊界，PROOF。
7. **KEY-82A** First(1,Nu)：t=1/(Nu)，條件是 Ratio。PROOF；同式於 C5，條件不同。
8. **KEY-82B** 頂行窗口 (Nk+1)/(NM)，條件是 Sharp，pick_complete 為 iff。PROOF；同式於 C6 的 + 支。
9. **FB-9 free_top** 計數：逐行擋數和 <|G| ⇒ ∃a<q。PROOF。
10. **AB45.small_pass** (2N+1)/(2Nh)，只管 v≤N 的行。PROOF；式樣同 R2。
11. **AB170.grid** a=2+7⌊m/2⌋，d=7m，適用兩個六人族。PROOF。
12. **KEY-2 grid_exit** 格點左移 1/(NM)。SIGN-003 限域；同型於 C1。
13. **KEY-6** 核心列＋兩自由行。SIGN-006；顯式式子 needs source。
14. **KEY-8 Thm B** 長度 ≥2k/(NS) 的閉段。要外供閉段；SIGN-008。
15. **KEY-10 D** 偶 N 帶 1/2+1/(Ng)。TEST。
16. **KEY-18..20** N=8/9/10 區間模板。TEST；原檔有 sorry，經 A03 補丁才通過。
17. **KEY-35 lift_all** 分母 qD，分子 A+(j±1)D。要外供核心解；PROOF。
18. **KEY-46** ladder/build_exit。PROOF；式子 needs source。
19. **KEY-48** phase_exit。PROOF；needs source。
20. **KEY-50/51** raw/weighted/boosted/fine_exit。PROOF；needs source。
21. **KEY-53** 共同安全格。PROOF；needs source。
22. **KEY-17 的完整 2N 格 k/(2N)**：方塊只用到 1/N、1/(2N) 兩點（C2）。總表把它算作同式（EQ）。

直接可接進方塊的候選有 1–5、7–11。這些條件都只讀輸入，又有 Lean total。KEY-82A、82B 與 C5、C6 重疊，可以考慮換成已簽版本。

## 三　已證失敗條件（供 P1..Pk）

意思是：某條規則（或全部）失手時，表必定滿足的條件。只列 PROOF 級：

- **P1 AB45-G（B1、forced、exists_large）**：互異正速、N−1 行、而且無時刻 ⇒ 缺席數＝大行數+1；缺席數·N < 2E；N < E；U+N ≤ 3E（E=Σv−N(N−1)/2，U=大行和）；每個 h>N/2 的缺席數都整除某大行。
- **P2 KEY-60**：無安全時刻 ⟺ 存在完整嚴格接力鏈（full_iff_no_safe）。
- **P3 KEY-12B**：最小反例的 primitive 高度 ≤ H(N)=(N(N−1)/2)^(N−2)（∀N TF-N ⟺ ∀j≥4 boxTest(j)）。
- **P4 KEY-17 Meter.region／C5**：存在某 |v| mod N·min ∉ [min, N·min−min]，特別是 max > (N−1)·min。
- **P5 KEY-17 2N 格**：所有 k/(2N)（0<k<2N）都失手。
- **P6 Terminal.seven、KEY-12C、13、14**：反例只可能在 N ≥ 8。
- **P7 KEY-15 complete_iff**：在該族內不存在合法的逐行許可分配。
- **P8 KEY-82B sharp_stop**：反例不能在首圈 Sharp 窗口內。首圈以外仍 OPEN。
- **P9 KEY-12C 計數**：對每個奇數 g，L_p ≤ U_p+E_p。
- **P10 FB-9 free_top**：對每個 q 和每種 W/T 分法，逐行擋數和 ≥ |G|。
- **P11 KEY-39 misses（Minimal 下）**：對每張較小的合法 Y，存在 (b,k) 無 Fits。
- **P12 KEY-68 unavoidable_descent**：Minimal 加上真半鏈缺 1 ⇒ 鏈內必有 Hard 高轉低。
- **P13 KEY-6**（SIGN-006，早期系列）：每一對刪除位置都有 max A > (N−3)·gcd A。
- **P14 KEY-2**（SIGN-003）：q≤N、唯一倍數是最大行時，每個單位類都有高速代表。
- **P15 KEY-9**（SIGN-009，在小人數 IH 下）：沒有合法的 cut、P 或單刪 F。
- **P16 KEY-78**：最小反例 M ≤ (N−1)(R−1)。根據是台帳 A00-R 註記；具名定理 needs source。

TEST 級，不能當 PROOF 用：

- C2：(Z∨H)∧(Z∨E)，有行 ≡0 (mod N)，而且有行 ≡0 或 ±1 (mod 2N)。
- R1：每個 q∈[2,N] 都整除某標準化行（初等推論，未單獨簽）。
- C3：全奇表必過，所以反例至少有一偶數行。
- AB Chain A：S < N!(N−1)!/2^{N−1}（雙席 TEST，未簽）。

## 四　重疊與重複

- C5 ≡ C1 第一候選 ≡ KEY-17 Meter ≈ KEY-82A。式子都是 1/(N·min)。
- R5 ≡ KEY-60 first_exit ≡ E2 端點引擎（(Nk+1)/(Nv) 型端點），也就是 KEY-17 讀器的終端支。
- C6 的 + 支 ≡ KEY-82B pick（例：N=4 (5,6,31)，兩者都交 9/124）。
- R1 ≈ G1（同一想法，標準化與次序不同）。
- C2 的 1/(2N) 是 KEY-17 2N 格的一點。
- C4 = KEY-55 Dyad；FB-7 primitive_lift = 方塊的 g 標準化。
- R2 (2N+1)/(4Nm) 與 AB45.small_pass (2N+1)/(2Nh) 同式（h=2m），但適用範圍相反。
- 降階族：KEY-9、12B、22、39、C4、KEY-59..73、KEY-79、FB-10。全部是「子解抬回」，都需要 IH 或外供。

## 五　缺口（第一輪未掃或來源不清）

- **KEY-1..9（SIGN-001..009）**：顯式 a/D 多數 needs source。ledger-counts 的 1238 分項沒有逐列這九批，要對帳。
- **未建行**：KEY-12、21、24、26–34、36–38、40–41、43–45、47、49/49S、54、61–78 的其他部分。按 KEY-52 覆蓋表（Opus 55 鍵分類），這些大多是 S／M／X 類引理或實例，不是獨立的取時公式。第二輪應逐鍵確認。
- **T1–T6、R1–R70 回合**：只收了 R48 的條件式 TF-N。其餘回合（如 R28 Prop A/B、R36 三秩 1/5）多為界或判準，沒有逐回合掃。
- **兩棵拼圖樹**（preprint/figures、work/puzzle）：只是狀態圖，沒有公式，未逐格對照。
- **Astra A/B 001–349**：只收 Chain A/B（AB45、AB170）及合併線（R1–R5）。其餘場次未逐場核。
- **KEY-BPRIME、KEY-160、ZBRIDGE（SIGN-001）**：needs source。
- **KEY-12B 例子** 38/111 取自任務卡，D3 已重驗，子表構造未重推。

## 六　檔案

- `PT019-MASTER-FORMULA-INVENTORY.csv`：主表。前四欄是分類：time_output、guaranteed、lean_total、cube_flag。
- `inventory.json`：同一內容的 JSON。
- `build_inventory.py`：重建程式，例子全部重算；方塊例子直接呼叫 mc11/route.py。

WHY OPEN · TF-N OPEN · 終端公式（TF）OPEN · D12a OPEN
