# PT019 M2 細格全掃 R05 · 今日 12-10（S014–S022）

GPT-C · 2026-12-12 · WEB OFF · TF OPEN · 不上牆、不改台賬、不代簽 PROOF。
v2 清單原 ZIP SHA256 `99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9`。R04 已歸檔，原件不覆寫；本件追加補核。一次 Next 僅掃本行九格，不先開 R06。每格一個建議碼；T（待補核）只保留原 TEST，並非新一輪驗收 PASS。下文分開原件現核、既有回執、報告數值復算、缺原件四類，不以清單標題充當數學證明。

## 1 · R04 補核（不新增格，不重計已掃格數）

補件 `PT019-R04-SUPPLY.zip` 完整 SHA256 `a0000e753f2b33313d03210238c70e36c42df63c97cdbb9824d135b489d5c576`，外層清單 **22/22**；Q100 原目錄清單 7/7、Q183 2/2、Q100 輸出清單現有 3/4、KIT 現有 1/11。後兩個清單缺的分別為 `tasks.tar.gz` 與 10 個 Opus 套件成員，不是 hash mismatch。R04 原 19/19 仍相符。Q183-A00 完整 SHA `496a291203cf0bb32802ca47dbab3840534fcffdb52096a94e96539636beb2ba` 與 R01 從 Q178 原包驗出的同名原件 SHA 完全相同。詳見 `result/supplement_inner_checks.tsv`、`cross_pins.tsv`。

| 格 | R04 原建議 | 補核建議 | 補核結論 |
|---|---|---|---|
| S007 | X（待封存核收） | X | Q090-A00 §2 明確登記凍結 poly45.rule 的工程 COUNTEREXAMPLE：遞迴上限 1000，以 Q087 p/q 及 (F1101,−F1100) 直調 rule 重現 RecursionError；Opus 完整 select 路徑 SRC/ZIP 與獨立回放仍 GAP。§3 採迭代版，舊版留作可復現基線。補 Q100 原始 CR 60 行、CS 81 行記錄，舊版崩潰點隨棧深而變，不能宣稱固定 Fibonacci 指標門檻。X 的正式封存裁定依據已取得，這條歷史收藏線無須重啟；舊版原碼 22fa8940…、Q087 附件及原 stderr 未隨本補件到達，未聲稱完成全套原始位元驗收。I4 的歷史工程反例不撤回凍結域數學覆蓋 PROOF。 |
| S008 | T | T | Q100-A03、K11 原 harness、計畫、summary、DONE、latest 與 gate 已核。136 個互異計畫任務及八組統計逐組重新求和得 56,526 行、0 失敗，步數有界適用 56,466/56,466（CR 60 不適用）。最高 ER 1,048,832 bits；SV 6 例最高 69,426 bits；CR 60/60 v2 返回，CS 舊版 42/81 拋異常、v2 81/81 通過。gate 原記錄 Q093 eq/long 與 Opus 輸出逐字相同。v2 poly45/lattice/selector hash 與 R04 已實核 Q109 的三件相符。此輪僅核回執、分組加總、交叉 pin；非 136 任務重跑。保留歷史局部/選擇器 TEST，R04 新 56 例仍是另選局部測例，不能加稱 Q100 原測例。 |
| S011 | K | T | Q183-A00 §2 已明確採用 `exclusive_coeffmax`，模型 V2/coarse_Q134/cold/max，五族分支、ZR 提早返回、|x|₁>21L 專走 LR2-SQ、等號走 table、R7 None 抛異常不回退等互斥證據按原裁定引用。公式 coeffmax_d[B_d+coeffmax(L_d,C_d)]；R7 完整出口費用只入一次，公共前綴、Delta_7 未計項保留。採用這一項歷史義務已核實，故 K→T 建議；不是完整 P7 位成本或免掃描全鏈 PROOF。Q177 原係數包尚未重新取得；本件依原報告做另一次條件算術復算，見 S021，並不冒稱原 TSV 逐字比對。R04 的 Q194 後續重價與本件原 Q177 歷史口徑不可混用。 |

補核後先前 13 格建議合計 P0 T9 K3 X1 M0；S007 的 X 現有 A00 封存裁定支持，但原始舊碼與逐例證據核收限制保留。上述只為 GPT-C 建議統計，不代 A00 改色。

## 2 · R05 九格逐格建議

| 格號及原格 | 原色 | 建議 | 證據、判斷及剩餘義務 |
|---|---|---|---|
| S014 umn_v2 採用 P5 · Q182 TEST | TEST·終點 | T | **保留原 TEST，待補原件。** R01 已核 Q178/T6 的 v10+umn_v2 實載回執，原 T6 12,308 次 umn_v2 綁定，支持工程基線而不獨立證明 P5 的採用定義。v2 原清單登記 Q182 採用，Q183 §4 明示延續 Q182 v10 基線；不能以 v10 基線代替 Q182 對 P5 的獨立裁定。Q172 UMN_V2-IMPL、Q182-A00 全文、本格 P5 入口與版本 pin 本輪沒有取得，待 Hesper 補原件，不升 PROOF、不改原色。 |
| S015 v9 替換回放 · 逐位元一致 | TEST·終點 | T | **保留原 TEST，待補原件。** R01 的原 T6 歸檔 manifest 記載 `result/v9_receipt_compare.tsv` SHA 7a61982d3249b3c32125cbb22f13bd4a97ece5a6248c5c19ff7d27dec2f2566a；Q178 原 v9 SHA 38cfa06a…、v10 diff SHA 3d3f80f0… 等曾核。現只有 R01 該表 hash 回執，未取得實際 v9 比對逐行內容；R01 v10 的 30 檔兩輪 60 次相符不等於獨立 v9 替換回放。本格原 TEST 登記不撤，待原 v9 新舊源/回放命令、輸出及 cmp/SHA 表補核，不能把另一版本的相同 SHA 稱本格實跑。 |
| S016 chain6_v10 · CL6 TEST 基線 | TEST·終點 | T | 同 S002 的歷史工程基線，並非新版本或新增全鏈主張。R01 原包 17/17 現核，Q178 原輸入核驗回執 11/11、mk_v10 重建兩次 SHA 33ab17e7…、兩輪 7 命令各退出碼 0（14）、30 個 Q178 輸出檔每輪比對 SHA 60/60；本輪再由 R01 的 TSV 逐檔核對兩輪相同 30/30，證書統計 5 維 14,228 + 6 維 485 = 14,713。上述是已歸檔的 R01 原始證據核驗結果，本輪不再跑 CL6，也不再冒稱直接驗證全部 14,713 個 tuple。補到 Q183-A00 §4 原文確認 Q182 v10 TEST 照行，且 hash 與 R01 同件相符；故可直接維持 T。 |
| S017 Q173 GPT-C 終版 · T3 齊件 Q183 | TEST·終點 | T | Q183-A00 §3 指定 T3 FINAL SHA 9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29，與已取得原 ZIP 全 SHA 完全相符。現核 26/26、內嵌 Q173 CP04 30/30。隔離解壓以 Python 3.13.5 跑原 `recalc.py`，核 675 清單項（11 層含重疊）、146×9789=1,429,194 mask bits 零差，64 個 finite direct replay（52 舊、12 新），4 盒註冊數、4 個實裝 predicate/獨立枚舉對照、18 alpha 行、9 LH 實際映射、15 finite 站逐係數比較；重跑後 26/26 全相同。Q183 正式登記 TEST，驗收義務齊，不需重開 T3；未跑完整 chain/loader，Phi V2、寬度與總界殘差照原條件。 |
| S018 κ≥2 下界 · Q179 TEST | TEST·待升 | T | **保留原 TEST，待補原件。** 凍結清單只給下界名稱與 Q179 TEST 標記，未取得 Q179 本文、κ 的精確定義、適用域、見證/枚舉回執與 A00 裁定。沒有獨立復算此下界、未判其對全部 S 族成立。T 只表示不以本輪缺檔否定原 TEST，不建議升 P；補 Q179 原件與見證、驗收條件，方能評估數學升級。 |
| S019 SRM κ≤3 · Q179 卡情形 C | OPEN/GAP | K | 原清單明列情形 C 卡住；Q179 原文和 SRM/κ/情形 C 的精確條件未到，沒有足夠資料判情形 C 或另造證明。保留 OPEN/GAP；需 Q179 情形分割、C 的前提及尚欠不等式/構造（或具名反例）、獨立核驗與 A00 裁定。不得用 S018 的經驗下界推出上界。 |
| S020 S 族可達性 · OPEN | OPEN/GAP | K | 原清單明列 S 族可達性 OPEN，不能由 κ 下界、局部 SRM 或人工選樣推出自然路徑可達。需原 S 族定義、合法凍結入口及從入口到該族的全套路由條件；依該義務交實際可達見證或不可達證明、版本與回執。未取得原定義，沒有指定 S 族等同 CL7 dim4/5、也沒有自行補造搜索域。 |
| S021 GPT-C C_R7 Q177 · 4/4 Q183 收件 | TEST·終點 | T | Q183 原卡 §1/2 與 A00 §1 明示四段收件及驗收；CP04 原 SHA b9687598b24cc4b8e0338be41d8982b84b7ed6c75d1d5214f3321752ade9351b。原卡記 CP02/03/04 雙跑 TSV 全同，A00 原文記 40 路徑組合、104 總式、30 閉驗收行；完整 CL7 dispatch 次數 0。直接讀 Library `PT019-Q177-GPT-C.md` §1–5，另按原 h/H/k 及 V2 粗冷、粗熱 5 族各兩式復算，10/10 報告截斷前五位及位數吻合；將 Q173 原 189 行重加九族，9/9 與原精確族總式一致，P7 原 global 逐係數最大相符；再重算 5 族 LR2-SQ 專屬行替換與三種合成，逐係數 exclusive ≤ per-dim additive ≤ global additive。原 h=1391/1123/1062/20/20，不拿後來 Q193/Q194 參數改歷史原式。Q177 原四 ZIP 及原精確端點 TSV 本輪 raw-byte 不可取，報告顯示精度吻合不冒稱四段原件逐位元重驗；收件義務有原 A00 裁定足證，維持 TEST／條件候選。聯合域、G6、浮點/運行時、自然路由及總位成本另有原 OPEN，不在此格升級。 |
| S022 DeepSeek 復算 · Q180 0 差 TEST | TEST·終點 | T | **保留原 TEST，待補原件。** v2 清單記 Q180 0 差，Q180 DeepSeek 原卡、獨立復算程式/原輸出、差異表與版本 pin 未取得，不能從 GPT-C 本輪 Q177 或 T3 復算推定 DeepSeek 的測項、筆數和零差。維持原登記 TEST，不稱本輪驗收 Q180；待補原卡及 0 差的雙方精確資料、對照命令與回執。 |

## 3 · 本件機械證據與限制

- `verify.py` 讀原 RESUME、R04、補件、T3 四個 ZIP，核外層 pin 與九個清單（含嵌套）共 151 項，文件不改。R04 補件清單實為 22 項，初步對話曾口述 21，以上述實算為準。`frozen_rows.tsv` 為 v2 九格原文。
- `q100_receipt_recount.tsv` 為八組回執/計畫再加總；`supplement_inner_checks.tsv` 分開 13 項內層實核 MATCH、11 個未送達的成員 ABSENT。`cross_pins.tsv` 列明 hash 對照屬於實件或 R01/R04 歷史回執。沒有重跑 K11 原壓測。
- `r01_receipt_recheck.tsv` 只核 R01 既有回執與 30/30 文件兩輪相同，非新 T6 執行。`t3_replay.tsv`、`t3_replay.stdout` 是本輪確實在隔離目錄跑的 T3 新重放。`q177_coarse_v2_recalc.tsv`、`q177_exclusive_recalc.tsv`、`q177_global_recalc.tsv` 是本輪精確整數/Fraction 復算。原 Q177 報告的粗/熱顯示只公開 5 個有效數字，故 10/10 按顯示精度核對；不聲稱原全位數相同。原 Q173 189 行的精確係數來自本次實際打開的 T3 內嵌 CP04。
- Library 的 Q172、Q199-T6-FINAL、Q177 及 Q184 ZIP 可列到，但此次 raw-byte materialization 被環境拒絕；Q179/Q180/Q182 原件沒有在可讀檔中定位。因而 S014/S015/S018/S022 的 T 明確為暫保現色待補核，非完整驗收。S019/S020 無原卡細節，只維持 K 並列需補的原定義/義務。S016 使用原 R01 回執，S021 使用正式 Q183 原裁定與 Q177 可讀報告。不能宣稱缺件就是私庫不存在。Hesper 可集中補 Q182-A00、Q172 原版本與 v9 替換 cmp 回執、Q179（連 S 族/情形 C 定義與見證）、Q180 0 差原件；如要獨立重核 Q177 原全精度，再附 Q177 4 段原包或原始精確表及清單。這些是舊格補核，不新增格，不阻塞 M3。

## 4 · 復算指令與停止位置

```
sha256sum -c SHA256SUMS
python3 -I -S -B verify.py --resume /path/PT019-M2-SWEEP-RESUME.zip --r04 /path/PT019-M2-SWEEP-R04.zip --supply /path/PT019-R04-SUPPLY.zip --t3 /path/PT019-Q173-GPT-C-T3-FINAL.zip --out /tmp/r05-replay --replay-t3
```

四個原 ZIP 的完整 SHA 見 `INPUT_SHA256SUMS`，不重裝原包以節省轉送量；Q177 原報告使用的精確公式、族參數與公布截斷數值已明寫在 verifier 中，來源為可讀 Library 報告 §1–5，未取得該原 ZIP。沒有把作者報告的文字冒充原始輸出。`result/sweep_decisions.tsv`、`result/r04_addendum.tsv` 為人工建議表，非程序裁定。執行 Python 3.13.5，僅標準庫、關網。

本輪 S014–S022：P0 T7（含 4 待原件補核） K2 X0 M0。R04 S011 K→T 建議另記一次，不新增掃格。合計 22/88 已掃並給建議，P0 T16 K5 X1 M0，餘 66 格；T 中有 4 格本輪只暫保現色，並非 22 格全部完成原件驗收。下一批 R06 S023–S029，等 Tuzi Next；不提前啟動。

STOP · TF OPEN · WEB OFF · 不上牆、不改台賬。
