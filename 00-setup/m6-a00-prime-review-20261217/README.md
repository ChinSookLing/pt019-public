# PT-019 M6　質數規則複核包

2026-12-17（+08）　A00 Astra　·　IDEA／TEST　·　TF-N OPEN

先讀 PT019-M6-A00-PRIME-REVIEW.md。本文是 R17 後、R18 前的專項審查。未另開 Q。

## 離線重放

環境為 CPython 3.12.16 標準庫。保留斷言。解壓後在副本的同層目錄執行。audit.py 會重寫本副本的 astra-receipts.json。replay_sol.py 只執行核對過外層、內層 SHA 的 Sol 原程式，在兩個單獨臨時目錄中各重建一次，沒有改動原件。

~~~sh
sha256sum -c SHA256SUMS
python3 -B replay_sol.py > local-sol.txt
cmp SOL-REPLAY.txt local-sol.txt
python3 -B audit.py > local-test.txt
cmp TEST.txt local-test.txt
python3 -B edge.py > local-edge.txt
cmp EDGE.txt local-edge.txt
sha256sum -c SHA256SUMS
~~~

版本不同時 SOL-REPLAY.txt 第一行可能不同，請分開核對其餘位元組。測試未含 Lean 編譯。PrimeTargets.lean 使用 Std，未經 Lean 4 驗收。目標宣告和個別草稿分開，不把局部算式或有限證書當成全稱定理。

## 來源與輸出

- PT019-M6-GPTC-PRIME-RULES.zip 是 Tuzi 轉交的原包，內容未改，含 NOTE.md 與 Sol 的例證。TEST.txt 與 EDGE.txt 是 A00 的獨立檢查，沒有匯入 Sol 模組。SOL-REPLAY.txt 是另一項工作，記錄 Sol 原程式的兩輪重放。
- construct.py 中 single(V) 收指定三錨點、初始恰一人失手、N≥36。回傳時間及選格紀錄。紀錄中的 k 相對於已除全組公因數的輸入。若不在入口則回傳 None。
- candidates(D) 按固定的六欄 CRT 表建分子。six(V,s,D) 對給定格只在總上界至多 5 時出證。s 使用 Fraction 或整數。half(V) 實作從原速度選格的一條充分規則。沒有出證都不表示原題無解。
- astra-receipts.json 的 independent 以原件 witnesses.json 的分類和零起算索引記錄 A00 重求的時間。new 是 N、R、style、時間、選格紀錄，輸入由 audit.new_input 重建。families 是 D、h、時間、k，輸入由 audit.family 重建。完整時間為有理數字串，整數紀錄保留十進位精度。
- edge.py 對 N=D 的超大例只處理 12 個可動速度、驗固定區間端點和算術條件。固定行由文中推導涵蓋，從未將近兩百億行逐一展開。

## 可優先挑戰的兩點

1. §3 的模 5 子格中，檢查 $i=1,3,4$ 是否只能留下至多一類，以及減去因數 6 後 $b$ 是否仍可動。
2. §5–6 的六欄 CRT 構造，檢查不同有效階的碰撞、多重度和開邊界。檢查 $N=D$ 與 $D>N$ 的反例是否清楚分開。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳
