# PT-019 M6 第七輪重放

在解開後的目錄內使用 Python 3.12.16 標準庫，保留斷言。先核對檔案，再跑正文的五個程式。

~~~sh
sha256sum -c SHA256SUMS
for f in cycle holes route audit weight
do
  python3 -B "$f.py" > "$f.replay" && cmp "$f.txt" "$f.replay" || exit 1
done
~~~

* cycle.py 的 choose 接受非零整數速度序列，p、q 須滿足正文第 3 節算術假設。各種未取得時間的回傳都只表達局部分支情形。若全部為 p 的倍數，請約去公因數重選入口。sharp 只用在正文第 2 節的質數 q。末尾有限網格比較只作 TEST。
* holes.py 的 solve 用於第 5 節，返回方法及時間，條件不滿足時返回 None。route.py 的 first 按第 4 節、第 2 或 3 節固定 q=2N−1、再第 5 節試。audit.py 補充核對其他 p 和合數的可逆位置，並單獨驗第 6 節閉區間。
* weight.py 用 search.py 的整數刻度閉區間。第 6 節例子另由 relations.py 的分數實作獨立核。weight.py、audit.py、cycle.py 內大量網格與區間迴圈為對照用途，不屬於必跑的構造器。
* 第六輪完整 zip、lifts.py、relations.py、narrow.txt 保持原件。原 zip SHA-256 為 f6b77f94754dc33314d1d4f8c895faad64f77476fc13713bf1eb496648c6a733。
* search.py 和 dense.py 是探索草算，未作正文證據。單獨執行時會逐圈列舉，速度慢。search.txt 是各參數找到的失敗數，dense.txt 是對各 N 求最短奇數項關係長度至少 5 的缺號對數及新高紀錄。dense.py 探索在完整 N=64 後中止，附檔已把上限改為 64。兩者未重跑整個探索。records.md 保留初試及修正，應以主稿為準。
