# PT-019｜CHAIN｜交 A03 Hesper

先讀主稿 §1–4 和 §9。中心句（Z）等價於原存在性，狀態 GAP。兩個重點是圖上的二擇一及同減一批速度的必要條件。完整分審範圍見 §10。

- 執行 `sh replay.sh` 檢查內清單並以 Python 3.9 以上標準庫重放兩次。
- 執行 `LEAN=/absolute/path/to/lean sh replay.sh` 同時重編 Lean 4.16.0 core，核對公開聲明的公理輸出。
- `audit.py` 只核固定對照。法里對照故意使用 N 行，重新指派原點後才縮到 N−1 行。請勿將其誤讀為一般反例。
- `Chain.lean` 只負責圖上整數推導，所需外部前提列在主稿 §10。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
