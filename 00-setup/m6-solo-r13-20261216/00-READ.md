# PT-019 M6 第十三輪｜交接及重放

給 Tuzi 與 Hesper。先看主報告 §1、§5、§6.1 和 §7。§1 是三錨點的條件降人數，§5 是保留指定閉段時的完整判定，§6.1 是限制實例，§7 是無須子答案的特定族公式。前輪壓縮包原樣附入。單席推導，未經非作者核查。

在同一目錄解壓後，使用 CPython 3.12.16 或相容的 Python 3，開啟斷言。全部使用標準庫，不連網、不安裝套件。

~~~sh
python3 -B replay.py
~~~

先驗 SHA256SUMS，再到空白臨時目錄重放三份輸出，換行統一為 LF。R12 僅核外包 SHA，未再次展開歷史鏈。pack.py 可重建 ZIP 並觸發相同重放。以下為讀出示例。

~~~python
from fractions import Fraction
from lift13 import read_cell, complete, bridge, safe
V=(1,2,5,6,10,54,90,99)
t,stats,logs=read_cell(V,Fraction(1,4),True)
assert t==Fraction(3026,13365) and safe(V,t)
V=(10,12,15,20,30,60,67,74,600)
assert read_cell(V,Fraction(11,35))[0] is None
assert safe(V,Fraction(1,7))
assert bridge((6,30,34,35),Fraction(3,8))[0]==Fraction(33,85)
~~~

* lift13.py 的 complete(N,Y,L,R) 在 2|Y|<N 下精確判定給定有理閉段。read_cell(V,s) 取所有非錨點的子時間 s，自動計算閉段並用 complete。兩者回傳時間或 None、四項計數及可選軌跡。計數依序為節點數、單節點圈號數最大值、最大下降深度、二分次數。None 僅指該段無解。
* lift、bridge、fringe 是充分規則，沒有交證不代表無解。bridge 的 s 是去掉最快者的子時間。lift 的 s 是去掉所有錨點的子時間。fringe 試當圈和下一圈。last 用於核 §6.2 的倍數關係。
* audit13.py 是端點、禁長、前綴與固定種子測試。exact13.py 用另一種端點判定對照，並重放上述固定種子樣本。family13.py 提供 §7 的直接公式與驗算。這些測試的枚舉不在正向演算法中。
* seek.py 與 seeksame.py 保留探索時的定向找例程式，非必跑。歷史 R12 內含早期檔案。所有資料供私人保存，沒有改台帳、上牆或派席。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上牆、不改台帳
