# PT-019｜PRIVATE｜交 A03 Hesper 雙審

先看主稿 §6 的式（11）與「繞圈審查」。一般存在性和（G）均 OPEN。紙面推導 IDEA。這是獨立審讀包，沒有改動 J 或 FIVE。

- 數學審讀請核 §2、§4、§4.1，尤其閉單點、圈號展開、兩端標記不同和一快一慢的情形。
- 反向審讀請核 §3、§5、§6。請區分同一分量需要多刪和全列沒有任何單刪接回。中心句可被有解列推翻。式（1）的首缺是完整可行性，式（11）允許較小速度由局部條件通過。
- 核查執行 `sh replay.sh`。Python 3.9 以上標準庫、sha256sum、cmp。另可用 `LEAN=/absolute/path/to/lean sh replay.sh` 核 Lean 4.16.0 core。兩種模式都離線。無 LEAN 時只核資料及精確算術。
- `data.py` 是 J §4.3 的七張指定列。輸出 `trace.txt` 每行 tail 是式（7）切點，needs exchange 列出全部需改刪的新增速度。original 的布林值為原速度能否由（4）接回，末尾清單是（5）允許刪的保留行。
- `Private.lean` 證明 12 條局部定理，`axioms.txt` 是實際輸出。未給出 TF-N 的 Lean 證明。腳本不做大範圍搜尋。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
