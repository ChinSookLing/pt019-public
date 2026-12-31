# PT-019 FIVE｜給 Tuzi 與 A03 Hesper

主稿為 PT019-SWEEP-FIVE-A00.md。先看 §2 的反例和 §4 的替代式，再審 §§5–7 的適用域。§8 可獨立審。

## 重放

在本目錄執行完整重放。只需要 Python 3 標準庫、POSIX shell、sha256sum、cmp。設定 LEAN 為本機 Lean 4.16.0 的絕對執行路徑就會額外重編並比較公理輸出。未設定時會明示跳過。

```sh
sh replay.sh
LEAN=/absolute/path/to/lean sh replay.sh
```

用 `sh replay.sh quick` 跳過較慢的 child.py。完整重放會在同一張指定輸入上從兩端各做一次，沒有遍歷其他速度組。

|檔案|核甚麼|
|---|---|
|mother.py|前綴法里區間和後續逐行求交，由母題驗子題。峰頂用左右界逐次求交。|
|child.py|單行閉段分治求交，由子題驗母題。峰頂以候選對與全行核查。兩程式的最快行放寬判定採相同公式，生成保留列分量的演算法不同。|
|bounds.py|紙面常數、兩組大參數的有限判據 (9)、兩條高行與低行端界。未逐行展開這兩組大輸入。|
|adjacent.py|相鄰行選分子的 16 組指定分支與極大整數示例。|
|Five.lean|10 條局部整數引理和 4 條數值證書。無 import、無 sorry、無自訂公理、無 native_decide。只覆蓋各自列出的代數假設和結論。|
|*.txt|各自預期的輸出，axioms.txt 為實際編譯輸出。|

## 原稿定位

本件能單獨審讀，所用舊稿 SHA-256 如下，原件未改動。名稱皆為 PT019-SWEEP-名稱-A00.md。

- I　1f60d43feeadf408cb73ade88e94a2e937380642c786f6b2f924122eba331ebd
- CROSSINGS　1fbdb335d12f8cbab76922388a56ddcb17a14511f9c6aacd6c3c86f4e8b70f29
- SIFT　9d26bc6aea624a3aba57d4f537ce0e3e143d28a2a413b688482495646d7107df

新增內容與一般證明的分界按主稿 §9。雙審只需返回算式或適用域有疑問的位置。沒有修改台帳。
