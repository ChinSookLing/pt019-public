# PT019 M6 R22 · 離線重放

先讀 PT019-M6-A00-SOLO-R22.md。IDEA／TEST，Lean 4 與 TF-N 仍 OPEN。無第三方套件。CPython 3.12.16，保持斷言啟用。從解壓目錄執行

~~~sh
sh replay.sh
~~~

先核 SHA256SUMS，然後在一個新暫存目錄重生四份文字及兩份 JSON 並比對。只核現存證書可跑 python3 -B check22.py。此腳本不載入求解器。Lean 不在重放腳本內。

~~~python
from fractions import Fraction as F
from gate22 import first
from lift22 import lift, forge
V = [7,36,61,89,105,143,165]
assert first(V)[:2] == (F(11,280), True)
U = [1,777889,4963406,56640633,57858815,63590982]
assert first(U)[:2] == (None, False)
assert forge(U)[0] == lift(U,F(1,2),F(1,4963406))[0] == F(222568459,445136874)
~~~

- first 回時間、是否精確、未決下界或空值、統計及紀錄。精確且時間為空只排除指定閉窗。預設半週有對稱性。時間為空且不精確表示 OPEN。
- cases22.json 每個 log 按錨點、步長、首圈號分層。歷程四元組記當前 j、失手行、共同方向 W 及下一 j。空值配合 hit、empty、open 分支辨讀。gate21.py 只重現 R21 對照，與原件逐位元組一致。
- lift 回時間與計票資料。forge 回時間、入口及是否已證最早。返回 None 不能當作 TF-N 反例。
- family22.json 的每行為 N、指數 h、單列快者數、分子、分母、二分次數、讀出所用組數、M 的位元長。採報告 §4.2，K=32 N³ 2^h。
- audit22.py、auditlift22.py、cases22.py 與 check22.py 內的掃描皆限測試。請優先挑戰 §2.2 的交點與取等、§3.1 首尾截斷、§4 每整週及殘週的格數上界。未發送或開 Q。
