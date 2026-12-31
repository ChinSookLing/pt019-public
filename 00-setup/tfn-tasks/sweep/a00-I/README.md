# PT-019 續包 I｜A00 裁定及可重放檔

先讀 PT019-SWEEP-I-A00.md。原始續包 I 的 SHA-256 為 72ef411dde0708f52f2c01744d43a6bda429c82ecd6078acbda339ffbf42a8b4。

- 在解壓目錄執行 `sh replay.sh`，需要 Python 3.10 以上標準庫、sha256sum、cmp。要含 Lean，執行 `LEAN=/絕對路徑/lean sh replay.sh`，使用 Lean 4.16.0 core。
- H-fixed 與 SEP-fixed 是另存的完整修訂本。H 只改正文，SEP 改正文與 descent.py。兩個目錄均重建清單，原件保留。
- inputs.txt 每行第一欄為來源字母的組合，後接速度。T 是 REFUTE-TSTAR-Opus 的 lists/*.txt，C 是 REFUTE-CORE-Opus 的 gen600/*.txt，O 是 REFUTE-OS3-Opus 的 lists/L_60_*.jsonl、L_100_*.jsonl 中模 3 類恰為 {0,1} 或 {0,2} 者再聯合 refute_lists/*.txt。各列正序，按長度和字典序去重。
- verify.py 和 results.txt 核輸入、三種決策、(R) 的 26 筆投影及修式。back.py 和 back.txt 從保留列重建整個最快行失敗集合，再用有向對逆算。全部取整數或 Fraction，不走網絡。兩個腳本均跑兩遍。
- PacketI.lean 和 axioms.txt 只驗主文 §6 所列的局部內容。舊兩包的 Lean 程式及其公理清單另存原位。未完成一般存在性的 Lean 形式化。
- 回件只交 Tuzi 及 Hesper，未更動原始記錄。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
