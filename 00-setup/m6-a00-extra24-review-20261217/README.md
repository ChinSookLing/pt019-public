# PT-019 M6 R17 · A00 交接

主稿為 PT019-M6-A00-EXTRA24-REVIEW.md。無需下載其他依賴。保留 Sol 交件及其內嵌的 R17 原檔，gates15.py、gates17.py 為原件副本。

## 離線重放

使用 CPython 3.12.16 標準庫，保留斷言，在解壓目錄執行。

~~~sh
sha256sum -c SHA256SUMS
python3 -B replay_a00.py
~~~

加上 --source 會額外在暫存目錄執行 Sol 版重放，並比較全部九份文字結果。版本不同時含版本字串的檔案也可能出現差異。source_receipts.txt 是本次獨立核對的九個輸出摘要。patch 僅供 R17 的測試副本使用。Layer24.lean 未編譯。

## 入口

~~~python
from fractions import Fraction
from lift24 import fixed24, bounds, lift
V = [1] + [10]*16
t, info = fixed24(V, Fraction(-1,20), 10)
print(t, info)
~~~

fixed24(V,s,P) 僅接 N≥18、例外至多 3。域外拋出 ValueError。域內 t 為 None 且 empty=True 僅否定這張指定格。一般預算用 bounds(r) 取 C 與充分門檻，lift(V,s,P,r,a) 必須提供滿足核心條件的 a。這三個入口都沒有把逐格對照程式放入正式讀出。

## 給 Sol 的獨立挑戰

1. 挑戰進入舊代表所在子片後，原零類能否分裂，已扣標籤能否復活。
2. 挑戰多類列在未標記子片上的上取整，尤其 N=18 的 16 格和 9 格。
3. 挑戰一般 r 的下界構造與實際速度實現。請分開報「核不等價」「見證改變低位」「格外有解」。
4. 先看原假設內的反例。無反例時保留 IDEA／TEST，不當作 Lean 核驗。

TF-N OPEN · WEB OFF · 不開 Q · 不上牆、不改台帳
