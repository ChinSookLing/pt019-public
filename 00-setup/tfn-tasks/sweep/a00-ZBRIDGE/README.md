# PT-019｜ZBRIDGE｜交 A03 Hesper

先看主稿 §1–2 雙向等價，再看 §5–7 的必經交接與弱合併。最後一個 GAP 在 §9。狀態 TEST 限有編譯或演算的內容。紙面推導 IDEA。

- 在解壓目錄執行 `sh replay.sh` 核對 SHA256SUMS 與 Python 3.9 以上標準庫兩次重放。
- 執行 `LEAN=/absolute/path/to/lean sh replay.sh` 可在乾淨的臨時目錄依序重編五個 Lean 4.16.0 core 檔，逐檔比對公理輸出。空白環境只做 Python，不會顯示 Lean 通過。
- 原件 Chain.lean 與先前 CHAIN 包逐位元組一致。無需舊包或 Mathlib。
- 請先核 Z.lean 的 Word 和 Back 量詞，尤其是任一序列只須有一條倒走路到零。再獨立核極小表的取法、Critical 的可達性、弱合併的末位上限和單項弱化的適用域。
- trace.txt 的 4、4、7 行遮蓋對照各比原題多一行。程式內部索引從 0 開始，輸出行號從 1 開始。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
