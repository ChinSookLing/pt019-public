# PT-019 · M6 R15–R19

先看 PT019-M6-A00-R15-R19.md 的五輪安排，推導在 PT019-M6-A00-SOLO-R15.md。R15 是起步實算，R16–R19 仍為計畫。未另開 Q，沒有 Lean 簽署。

## 離線重放

解開壓縮檔，進入檔案所在資料夾。只用 Python 3.12 標準庫，保留斷言，不需要網路。先跑只讀驗證，再視需要重算。

```sh
python3 -B check15.py
python3 -B control15.py
python3 -B run15.py
python3 -B check15.py
```

run15.py 會在目前工作目錄重建 receipts.json。三支程式的標準輸出分別與同名 .txt 對照。若要保留原檔，可在另一個空目錄中僅複製四支 .py，先執行 run15.py，然後執行 check15.py 和 control15.py。用 sha256sum -c SHA256SUMS 或等效方式驗證。執行環境使用 CPython 3.12.16。

- gates15.py 包含選時與計票規則。select15 回傳約分後的有理時間或 None。None 只說明本組規則未能交證。
- run15.py 生成指定例族與 9 張完整收據。定向 13 等分例與 1/363 例單獨核對。
- check15.py 不引用構造程式。另用整數區間直接數整個週期的票，逐張核對普通餘數、折疊餘數及錨點。
- control15.py 是有限對照，含逐格枚舉。正式選時路徑不匯入它。
- SHA256SUMS 覆蓋除清單本身外的全部包內檔案。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上牆、不改台帳
