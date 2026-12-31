# 重放 · M6 R5

使用 Python 3.12.16 標準庫，保留斷言，有限核對另用 C++17。A00 單席，兩份不同算法不算非作者審查。先核 SHA256SUMS。內附第四輪原包，SHA-256 為 01e880c08a28f633f9780c24d8405f8a77a661f9801251fd708fbe708bfc7b96。主稿已內嵌 four.md。另附 checkpoint.md，以備中斷後續接。

## 主要核對

以下命令在解壓目錄執行。每一個程式的標準輸出與同名 txt 比較。narrow.txt 已附，無須先編譯 C++ 即可核對主要結果。

~~~sh
sha256sum -c SHA256SUMS
for p in four block independent switch graph inspect5
do
  python3 -B "$p.py" > "$p.replay" && cmp "$p.txt" "$p.replay" || exit 1
done
~~~

four.py 的 four 函數對寬度保證的兩支給的是較嚴種子，audit 函數另接最後一跳。switch.py 在第四輪的全窄資料中依序找一步換人失敗，graph.py 看可達範圍，均用 styles.py 的 slides。independent.py 不讀舊表或共用選段器，依次取單人閉區間的交集，保留單點，在整個週期重建十二人反例。block.py 可以獨立執行。

## 有限探索的計算記錄

~~~sh
for p in narrow clusters hunt
do
  g++ -O3 -std=c++17 "$p.cpp" -o "$p" || exit 1
done
./narrow > narrow.replay && cmp narrow.txt narrow.replay
./clusters > clusters.replay && cmp clusters.txt clusters.replay
./hunt 5 9 25 64 > hunt.replay && cmp hunt.txt hunt.replay
~~~

* narrow.cpp 取 R4 原域，列出 2,189 組全窄中的 1,556 組本原輸入。檔內 all 行的第一個數字為 n=N−1。inspect5.txt 分列有幾種人選能成功及若干例子。
* engine.h 從 R4 的有限枚舉器摘出。僅在有一段足夠寬時提前成功，否則精確比較候選，涵蓋同寬取最早。對稱反射使得只取較嚴區間左端在前半週期的項已足夠。固定寬度整數運算只限本包參數，不能拿去跑任意尺寸。
* clusters.cpp 取 n=3 至 17，1≤D≤20，D<A≤260 且互素，取速度 D 和 A+iD（0≤i<n 略去一項）。共 467,850 次，未發現全敗。此為試驗次數，未宣稱不同輸入去重。
* hunt.cpp 限 n=5 至 9、最大速度 W=25 至 64。用中心條件剪枝。若某個前半週期既約分數 a/b，2≤b≤min(2W,80)，令所有留下的 x 都有距離至少 max(1/n,(W+x)/(NW))，刪 W 已保證成功。故全敗集合必命中每個分數的失敗速度集。遞迴從未命中集合擇一分支，互斥集合數超出剩餘名額時排除。逐行列 n、遞迴節點數與送入選段器的葉數。完成列的葉數共 978,405，未發現全敗。原探索在 n=10 未完成時中止，不計後續，重放只要求完整五列。幾種資料域有交疊，不相加當作覆蓋率。

沒有從有限測試推出一般命題。
