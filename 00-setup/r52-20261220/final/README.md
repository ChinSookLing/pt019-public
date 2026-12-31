# PT-019 · R52 第③步終審包

A00 Astra → Tuzi → A03 Hesper　｜　2026-12-20（+08）　｜　R50–R52 周期末

**C52 含閉區間加強、F52、X52、M52 依主文前提列為專案 PROOF。尚未證明全敗不可能，TF-N 仍 OPEN。**

## 建議閱讀順序

1. RULING.md 定義本次簽署範圍、端點、符號與計數限制。
2. R52-E-REVISED.md 為整份核定主文。REVISION.diff 對照第①步原件。C52 的入環條件未放寬。Qwen 加強的是找到短弧環以後，能證明阻擋集合不變的區域。
3. STOPLOSS.md 是給 Tuzi 第④步的技術意見，含 A00 新增的實表檢查及一個備選問題。AUDIT-BOUND.md 補一個保守的顯式範圍。兩份附記中的新增推導均標 IDEA，未算入兩席審查或本輪 PROOF。沒有開新輪。
4. audit52.py、audit52.out、replay.sh 與 SHA256SUMS 供 A03 核整。清單不含自身。
5. ref/ 保留第①步與第②步原 ZIP，另列 R50 裁定及 A03-drill-check.md。R51 裁定、NEXT-R52、R49 裁定、DEFS v1、v19a 量詞節錄均在第①步原包的 ref/。兩席原件含私有會話資料，僅供專案內部交接。

## 離線重放

在全新解壓的同名目錄執行下列命令。

    sh replay.sh

需要 Python 3.9 或以上的標準庫、sh、sha256sum、cmp、mktemp。外層先核 SHA256SUMS，再執行兩遍 audit52.py，逐位元比較兩次輸出與 audit52.out。每遍都核兩包摘要、全部內清單及另附檔、凍結定義摘要和修訂差異，並在暫存目錄重放原件。獨立算術含閉區間餘量、符號與比較次序、取整、局部整數表示、附記的代數與常數。這些重放屬 TEST，未編譯 Lean，沒有掃描速度列或人數。

## 來源

| 原件 | SHA-256 |
|---|---|
| R50 終審 | 680a3e6fd0ec712fb18c8105ae958438324bb95b365b4f3d7d9d2be359f4d970 |
| R51 終審 | 4cccb29f2ce4c2c28264792fb91a89963ed78c5b8409188ca712c2596b0e8cb1 |
| R52 主稿原包 | 9d8a5aa751294326cb99a270f994bc40f2cdad6b85ddb8b58c0858da83ea078b |
| R52 雙審原包 | 0bdf752496defcdd999f54724b6352a779bf12a51dcfc5fb1fb6c508c4fcde40 |

A00 已核第①步清單 11/11、第②步清單 3/3。第②步另附的 A03-drill-check.md 未列入內清單，已與原 ZIP 內同名檔逐位元比對，在外層清單獨立列檔。原包未改。R50、R51 的裁定文字已與原終審包對照，本次不重審舊輪。

WEB OFF · 不開 Q · 不上牆 · 不改台帳 · PT-019 不結案
