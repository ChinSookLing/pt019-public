# PT-019 · M6 · R20 重放說明

請先讀 PT019-M6-A00-SOLO-R20.md。只討論指定模板、共同圈號。數學 IDEA，程式 TEST。Lean 4 未編譯，全域 TF-N OPEN。無須安裝套件。

## 重放

解壓後在根目錄以 CPython 3.12.16 標準庫、POSIX shell、sha256sum、cmp 執行下列命令。保持 Python 斷言啟用。腳本核對清單，另建暫存目錄重算，不覆寫原件。要雙跑可重複整行。

~~~sh
sh replay.sh
~~~

只核留存的 17 筆正負證書及兩個破壞測試，可執行以下命令。此路徑不匯入求解器。

~~~sh
python3 -B check20.py
~~~

## 最小用法

~~~python
from gate20 import solve, spectrum
from cert20 import verify
V = [5,17,20,24]
A = [1,3,4,5]
r = solve(V,A,None)
assert verify(V,A,None,r) and 'empty' in r
print(spectrum(V,A)['kind'])
p = solve([4,6,13],[1,1,3],2)
print(p['s'],p['t'])
~~~

solve 接受逐項配對、等長非空正整數列表。第三參數 None 表示自由模式，整數 d≥2 強制子時間最簡分母為 d。spectrum 的 empty、finite、cofinite 分別指空、有限非空及餘有限。extend 的第三參數須來自同一對 V、A 且子段有正長度。extend 返回 None 只限所選的這個子段。forge20.forge 接受非零帶符號原速，其第一個返回值為時間或 None，後者僅表示現有組合路線未能出證。

## 原件與檢查

- run20.py 生成 records20.json。分數記為分子/分母，讀寫用 cert20.loads 和 cert20.dumps。
- check20.py 用 cert20.py 驗證，audit20.py 和 spectrum20.py 做小域對照，family20.py 測無限族樣本及 R19 接線。每個程式均有同名 .txt。
- linear.py 沿用 A00 R1，lll20.py 取自 R1 的 decide.py。r19base 只含接線所需的 R19 Python 檔。R19 原 ZIP SHA-256 為 07cb103a7b3ec87aa070c72af6c1e110c90b39928f31febf1bdd010334736ccd。
- Arithmetic20.lean 只供後續形式化使用。重放 Python 不驗證 Lean。運行資源不足不等於數學空集。
- 非作者若覆核，優先查 §4 縮塊、§5.2 互質不變量及 §6.1 的偶數族。無需新開 Q 或改台賬。

