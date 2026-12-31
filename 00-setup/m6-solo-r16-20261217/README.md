# PT-019 · M6 R16｜離線重放

先讀 PT019-M6-A00-SOLO-R16.md。§3 是 16 人反例，§4 是無固定上限的最少改動人數，§5–7 是大人數只差一人時的限域構造。IDEA 與 TEST 分開，TF-N 仍為 OPEN。本包沒有可宣告的 Lean 4 結果。

## 重放

使用 Python 3.12 標準庫、保留斷言。在解壓後的檔案目錄內先核 SHA256SUMS。如只需核現成證書，執行第一行即可。要重生成，在副本內執行其餘三行。

```sh
python3 -B check16.py
python3 -B run16.py
python3 -B check16.py
python3 -B control16.py
```

每支程式的標準輸出均可和同名 .txt 比對。run16.py 在目前目錄重建 receipts16.json 與 cases16.json，然後可再用 sha256sum -c SHA256SUMS 核對。

- gates15.py 是 R15 原件。gates16.py 內的 solve16 接非零整數相對速度序列，回傳有理時間或 None。None 只表示這套分支未交證。數學適用域見主稿。
- one_release 的 audit=True 會列完新增的平移格。full=True 表示該格有精確計數，其他大格的票數不可當作安全格數。
- minimum_cut 計 H 最少要改動幾位才可使 b 移動。能否使所有人安全，另由證書檢查。
- one_slow 直接實作主稿 §5–7。輸入用歸一化後的相對速度。這個專門入口和 one_release 分開。
- receipts16.json 存 5 張完整證書及三張可按參數重建的大族證書。大分數的指紋取約分後小寫十六進位分子、斜線、分母的 ASCII 位元組，不加換行。
- cases16.json 保存 216 組測試生成參數、平移規則、票數、實際分子分母。R_input=0 代表注入與小指數互質的大因數，R_input=-1 代表慢速度由 x 整除鏈產生，ext=-1 代表定向第三批。這些是測試生成參數，數學上的 R 一律由輸入重算。
- check16.py 用另一種方法驗收，未匯入 gates15、gates16 或 run16。control16.py 只在有限對照中包含小格逐點枚舉。正式選時器不呼叫這兩支程式。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上牆、不改台帳
