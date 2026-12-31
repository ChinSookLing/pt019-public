# PT-019 · M6 R18　離線重放

先讀主報告 §1、§2.1、§6。狀態為數學 IDEA、計算 TEST、Lean 4 OPEN。

在解壓後的目錄用 CPython 3.12.16 標準庫執行。保留斷言，不用任何安裝。下列範例在臨時目錄重建輸出，原件不變。

~~~sh
set -eu
sha256sum -c SHA256SUMS
base="$PWD"
work="$(mktemp -d)"
cp ./*.py "$work/"
cd "$work"
for f in main18 check18 audit18
do
  python3 -B "$f.py" > "$f.txt"
  cmp "$f.txt" "$base/$f.txt"
done
cmp receipts18.json "$base/receipts18.json"
~~~

- gate18.py 為部分構造。solve(V) 回傳時間與路徑，或 None 與停止位置。plan(V,P) 計算保證，bridge(V,P,s) 對給定子時間嘗試接回。只傳整數與 Fraction，不傳浮點數。cap 回傳峰值、達峰相位和三元組，基值 1 時三元組為 None。
- gates15.py 與 gates17.py 沿用 R17 同名原檔。只將必要函數接入讀出器。main18.py 另用 prime_power 比較。
- main18.py 寫入 receipts18.json。每列含父組 V、分子 a、分母 d，依類型附平移或層數資料。check18.py 不匯入構造器，直接驗證各層。
- audit18.py 使用固定偽隨機種子及小範圍精確枚舉，僅為對照。程式輸出中的 possible 與 output 均限各自測試條件。
- Arithmetic18.lean 供後續 Lean 4 編譯。此環境未編譯，沒有形式化完成聲明。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳
