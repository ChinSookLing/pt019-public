# PT-019　圖表清單（Figures and tables）

v1.0　·　2027-01-01　·　33 頁

圖 1 放在 Markdown 同層。離線閱讀請先完整解壓總包。圖 B 只放在復跑包內。下列數值資料的路徑從 `PT019-Replay-v10.zip` 解壓後的根目錄算起。

| PDF 頁 | 圖表 | 可重做的檢查 | 來源 |
|---|---|---|---|
| 1 | 表 1　同分母驗算 | 四人，三行 (1,11,12)，19/48 的三個差額為 28、20、0 | `cube/lean/All676.lean` 的 `Replay.cert664` |
| 5 | 表 2　規則與次序 | 預設 11 格，替代順序另含 G1。R5 半圈鏈充分性見半圈引理 | `cube/route.py`、`local/Bridge02.lean` |
| 6–8 | 表 3　必要條件 | P1–P11 逐項附前提。P10 待核且未使用。P11 反設可接回而得矛盾 | `local/InductB.lean`、`local/Gap45.lean`、`local/A00K49S.lean` 及 §4 紙面推導 |
| 10 | 表 4　兩端配對 | 15、15、21 對起步，末欄分別為 0、0、4 | `results/table4-pairs.csv` |
| 11 | 表 5　接手標號 | 4 張表分別缺 1、2、2、1 個標號。首個缺口各自給出一個正證書 | `results/table5-labels.csv`、`results/tables45.json` |
| 13 | 圖 1　半圈負對照 | (1,3,4,7) 在 1/4 門檻的五次退出。此表比合法域多一行 | `fig01-chain.svg`、`ab/replay.log` |
| 14 | 表 6　分流 | 676 筆，666 個相異有序輸入。單跑集合相交，首中依次序歸屬 | `results/first.csv`、`results/routes.jsonl` |
| 17–24 | 附錄 A　圖譜 | 8 張續表，每頁 7 項。12 筆公式命中、16 筆僅結果驗收、2 筆反例證書、26 項僅索引 | `atlas/PT019-MASTER-FORMULA-INVENTORY.csv` |
| 27–28 | 附錄 B　謂詞及局部聲明 | 來源行號、PC 前提、本原性、半圈鏈 | `local/Bridge02.lean` 與第 27 頁各原始模組 |
| 29–30 | 附錄 C　標籤及代號 | 指定域、條件式、判定器依歷史分類分開列號。公理回報按行計 | `results/appc.json` |
| 31 | 附錄 C.7　AI 貢獻表 | 13 個席位按工作紀錄列出。作者與貢獻者分列 | 計畫工作紀錄及各席自報 |
| 補充包 | 圖 B　歷史工作流程 | 公開版圖檔保留原始位元組。歷史示例 646,646 筆限於該輪指定集合 | `Figure-B.md`、`PT019-figB-workflow-public-2027-01-01.png` |

各圖的 SHA-256 見復跑包內的 `SHA256SUMS`。圖 1 同時列在總包清單。
