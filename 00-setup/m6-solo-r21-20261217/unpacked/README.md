# PT019 M6 R21 · 離線重放

先讀 PT019-M6-A00-SOLO-R21.md。數學推導 IDEA，同席運算 TEST，最終 Lean 4 及一般 TF-N 均 OPEN。程式獨立於 R20。R20 交付 ZIP 的 SHA-256 為 84057e34f7d64d35ae7cd3529642eff894b8aea9c3592191ce733c64ab4a6f99。

## 執行

解壓後以 CPython 3.12.16、POSIX shell、cmp 及 sha256sum 執行。無第三方 Python 套件，請保持斷言開啟。

~~~sh
sh replay.sh
~~~

腳本先驗清單，另建暫存目錄，重算四份文字輸出和 174 筆紀錄。只核現存的最早性證書可從解壓根目錄執行 python3 -B check21.py，無須載入求解器。Arithmetic21.lean 是未編譯草稿，腳本不會驗 Lean。

~~~python
from gate21 import combined, walk
from fractions import Fraction as F
assert combined((5,17,20,24))[0] == F(6,85)
assert combined((1,4157,4190,4195,4200,17640000))[0] == F(18055801,123480000)
assert combined((8,23,34,98))[0] is None
t, steps = walk(6, (2,7,19), F(1,8))
~~~

- combined 接受非空非零整數相對速度。輸出時間、分支和附加資料。None 表示未能出證。不得把例外、失手或預算用完解讀為反例。
- walk 接受正整數速率、可選的有理起點和有理初相位，數量不得超過總人數一半。含起點，時間不取模。
- slab 和 window 的速度組只用正整數，零初相位，起訖時間使用精確有理數。window 失手只排除至回傳終點。
- audit21.py 為小域枚舉與定向對照。hard21.py 記錄每筆 [N,K,分子,分母,[x,y,h,z],單行步數下界,實走步數或空值]。check21.py 獨立檢查 §4 時刻、最早性與下界，未重建每一步。layers21.py 測 §5.2 及前組接回，clocks 僅供對照。

優先挑戰 §2.3–2.4 的端點分離、平移次序及首尾重疊和。Z 向上取整的等號和最快者接回可獨立逐項核算。未另開 Q，未發送、上牆或改台賬。
