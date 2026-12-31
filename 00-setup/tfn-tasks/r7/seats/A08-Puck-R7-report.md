# PT-019｜R7 FINAL｜Puck｜A08 收到，十二列覆核

版本：來源包 `PT019-R7-A00-FINAL.zip`（SHA-256 `6d28d4dbbdc42f18d9962e725529201334ca18ba195c32f19c790e9cd367991d`），卡 `cards/Puck.txt`；題目 v1.0-r1。
Puck 覆核稿，2026-12-23（+08）。席審：**TEST**。全程 WEB OFF，未用 Lean（見 §5）。

## 1　精確假設

- n = N 人，V 有 n−1 個速度，門檻 1/n，等號安全。安全集 S = { t ∈ [0,1] : 對每個 v ∈ V，n·‖v t‖ ≥ 1 }。
- λ_i = 把第 i 個速度寫成其餘速度的整數組合時，係數絕對值之和的最小值（不能表示則為 ∞）。與 Critical.md 的定義相同。
- 下列結論只綁定 `tests/a08.json` 這十二列；Box 部分只綁定已存的 R7 記錄，沒有另起大樣本。

## 2　十二列與 λ

| 項 | 結果 | 席審 |
|---|---|---|
| `tests/a08.json`（`0620433e…fe72`）對 R6 交件 `PT019-T5-R6-A08-coregoal.zip`（`0f45dd1629652ad8297d3388d97e370bfc645dc2ac767a89d59316ab48cd3e16`）的 `report.json` `hard_samples` | 十二列逐列相同，順序也相同（N6_all_ge_N↔R6_N6_0 … N12_has_eq_Nm1↔R6_N12_0） | TEST |
| `probe_r7.py` 第 115 行的 R6 字典（工作區檔與 29fbe47a 包內檔逐位元組相同，`58c4f2b3…6f15`） | 與 `a08.json` 相同 | TEST |
| 另一批 | 沒有找到另一批十二列 | TEST |

**λ 的定義（R6 原碼）：** R6 的 `deliverable/verify_samples.py` 中 `min_l1_up_to(W, v, N)`，W = V 去掉該行；逐行求 Σ|c_j| 最小的整數組合，預算只搜到 N。所以 R6 報表的 `>N` 表示「> N」，截斷後即 ≥ n。這是**逐行**最小總係數和，不是整列的某個總量，也不是別的量。R6 報表 `row_min_l1` 截斷後與本次獨立重算（另一個剪枝 DFS）十二列全部相同。

**Astra 的計數：**
- 每行 λ_i ≥ n 的列：**4 張**，R6_N6_0、R6_N7_0、R6_N8_0、R6_N9_0。與 Astra 相符。
- 符合 Critical.md（n ≥ 7 且每行 λ_i ≥ n−1）的七人列：**R6_N7_1**，λ = [6,6,6,6,6,6]，n−1 = 6。加上上列共 5 張。與 Astra 相符。
- 備註：R6_N6_1 每行 λ_i = 5 = n−1，但 n = 6，不在 Critical.md 的範圍內（六人仍用 Short.md 的 ≥ 6）。

## 3　tests/puck.txt 獨立覆核

方法（`puck_final_verify_fast.py`，不匯入 `tests/puck.py`、`tests/width.py`）：每個速度 v 的安全閉區間為 [(nk+1)/(nv), (nk+n−1)/(nv)]，k = 0..v−1。所有端點都落在網格 1/D，D = n·lcm(V)，所以用整數對 (A,B) 表示 [A/D, B/D]，從 [0,1] 起按速度由小到大逐個做雙指針閉區間交集，相接的區間合併。得到互不相交的閉區間 [a,b]：a = b 是孤立點，b > a 是正長度段。
- μ = 各段長度之和（Lebesgue 測度）；longest = 最長段長；規格化長度 = **M·longest**，M = max V（與 `tests/width.py` 的定義相同）；components 含孤立點；isolated = 孤立點數。
- 另做定點檢查：每個端點、正長度段中點、端點 ±10⁻⁷、網格 j/1009，共逐點比對「在交集內」與直接定義，十二列 **0 個不符**。
- 全程約 3.6–3.8 s（三次）。

| 欄位 | 逐欄比對（12 列 × 6 欄 = 72 格） |
|---|---|
| λ、μ、longest、M·longest、components、isolated | **72 格全部相同，0 差異** |

**R6_N10_0：** 正長度段 3,562 個，最長 1/8050，孤立點 **336** 個，components 3,898 = 3,562 + 336。**同時有正長度段和孤立點：是。**
外殼 hi − lo（最大右端 − 最小左端）= 1999/2000，而 μ ≈ 1.106×10⁻⁴，longest = 1/8050。所以 hi − lo **不是**安全窗寬度；本覆核沒有用它。
另有孤立點的列：R6_N10_1 有 2 個，R6_N11_1 有 24 個（與 puck.txt 相同）。

## 4　Box 成本、pc 1333、序列化

**results_all.json：** 在 `/workspace/pt019-t5-r7-puck/results_all.json` 找到，1,768,451 bytes，SHA-256 `24d93bc16aa7d8851e8a8571654f6b3df998615ce0fffe0e6f5e8ee4feb4be94`，直接附在本 zip。29fbe47a 包內確實沒有此檔。
- 1,916 筆：完成 1,815，逾時 101。家族：B0_base 12、A0_base 15、A_R5scaled 420、B_R6scaled 335、C_adversarial 1,134。
- 環境（`run.log`）：2026-12-23 15:43:39 +08 開始，Linux x86_64，Python 3.13.5，8 核，單次上限 12 s，批次 249.74 s，總 253.76 s；凍結 `form/selector.py` `d14a1695…e2e0`，插樁版 `selector_instr.py` `cd7b7d39…122a`。

**pc 1333 勘誤（接受 A00 的更正）：** `source-map.tsv` 記 `P 1333 385 const 57 1`，對應 `selector.py` 第 385 行 `k=k-1`，即選出 b ∈ [lo,hi] 後**下降一層**。pc 1333 本身不是零維事件。

| 計數 | 主批次 1,916 | 主＋補充（3,225；移植 108 筆無下降欄） |
|---|---|---|
| pc 1333 下降 `descents_pc1333`（任何 k） | **1,760**（242 筆運行 > 0） | 2,168 |
| 其中從 k = 0 下降 `descents_pc1333_from_k0` | **0** | 0 |
| k = 0 節點 `k0_nodes` | 14（6 個小 L 基樣本：R5_N6_0 6、N7_0 1、N8_0 3、N8_1 2、N9_1 1、N10_2 1） | 14 |
| k = 0 到 consume 且 lo ≤ hi | 0（14 次 consume 的區間都是 (1,0)） | 0 |

改正後的表述：正常下降（pc 1333，k ≥ 1）確有發生，主批次 1,760 次；零維下降（從 k = 0 執行 pc 1333）為 0 次。R7 報告把 `pc1333_trigger` 寫成「pc 1333 觸發 0 次」，應改讀為「零維下降 0 次」。`pc1333_trigger = k0_consume_lo_le_hi + descents_pc1333_from_k0` 把零維非空區間與零維下降相加，兩者都是 0，所以此處沒有重複計數；日後若非零，應分欄。以上為 TEST。

**「逐位元組相同」的實際含義：**
- 主批次 18 項（`probe_r7.py` 第 212–221 行）：原版回傳 `o` 是 int 二元組；插樁版結果從 JSON 讀回，`ans` 存成十進位字串列表。比較式為 `repr(o) == repr(tuple(int(x) for x in r["ans"]))`，即兩邊都轉成 int 二元組後，比較 Python `repr` 產生的字串（形如 `(p, q)`）。18/18 相同。
- 補充＋移植 135 項（`supplement_orig_checks.json`）：`orig` 存成元組 repr `(p, q)`，`instr` 存成字串列表 `['p', 'q']`，135 項的原始字串**都不相同**；記錄的 `byte_equal` 與「轉成 int 對後相等」135/135 一致。產生此檔的腳本沒有保存在工作區，轉換步驟是從存檔格式推定的。
- 所以這是**整數對相等**，不是檔案或序列化文字的逐位元組相同。A00 的說法正確，R7 報告的「逐位元組一致」應改稱「回傳整數對相同」。

## 5　已證句、缺口、可重放證據

**已證句（本席，TEST，有限核算）：** 十二列身分、λ 定義與計數、puck.txt 全部幾何欄位、R6_N10_0 的混合結構，都由獨立腳本重算相符。

**第一個缺口：** 十二列與 Box 樣本都是有限資料，不能推出任意 n 的 CoreGoal，也不能給出 hi − lo 對任意輸入的上界。A08.md 的寬界 4n⁴·5^d + 2 仍是來源層推導，待 Lean 接入。pc 1333 的來源層歸納論證在指令層仍需暫存器、記憶體與來源語義一致。

**Lean：** 本席未附 Lean 源碼，**未重放** `proof/Gate.lean` 或 `puckTwelve`。

**可重放：** 在本 zip 解壓目錄執行 `python3 -IB puck_final_verify_fast.py [FINAL 包解壓根目錄]`，輸出應與 `puck_final_verify_fast.txt` 相同（時間欄除外）；`sha256sum -c SHA256SUMS`。

TF-N OPEN · WEB OFF · 不開 Q · 不上牆 · 不改拼圖或台帳
