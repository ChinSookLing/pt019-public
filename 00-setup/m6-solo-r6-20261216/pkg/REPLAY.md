# 第六輪重放

用 Python 3.12.16 標準庫，保留斷言。工作目錄為解開壓縮包後的目錄。`sha256sum -c SHA256SUMS` 核對所有內容。重放命令如下。

~~~sh
for p in lifts boundary relations measure bridge midpoint
do
    python3 -B "$p.py" > "$p.replay" && cmp "$p.txt" "$p.replay" || exit 1
done
~~~

- lifts.py 含指定 s 的提升構造、奇數項關係提取和最後一格才成功的例子。s 與各項時間請傳入 fractions.Fraction，不能使用浮點。ladder 判斷給定 s，不搜尋所有 s。pin 與 example 只用於文內的質數參數例。
- boundary.py 測兩種界線的反例。measure.py 以常數項算兩人異票時間的精確長度，另以小域逐段積分驗算。程式回傳 None 或未命中只對該條規則有效。
- relations.py 的 cells 與 styles.py 的 slides 均為有限對照，按速率展開。它們沒有被當成一般構造。bridge.py 中 bridge 接受選段函數，這次對照用原小域的選段資料。midpoint.py 的 sweep 僅對正文所列的短區間使用，這些段每位跑者至多兩個禁區。
- 兩個完整可追溯輸入為上輪 PT019-M6-A00-SOLO-R5.zip（內含第四輪，SHA-256 41b4f78bbce7f8349591d6715f3ccefd338214de3773efedbe5d5bf023a01d0e）及複製自該包的 narrow.txt。styles.py 也沿用第五輪。notes.md 與 checkpoint.md 是定稿前記下的範圍與條件，以主稿為準。未執行較早各包的全部程式。
