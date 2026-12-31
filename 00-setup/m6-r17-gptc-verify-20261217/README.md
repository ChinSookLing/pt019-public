# PT-019 M6 R17｜GPT-C 回包

先讀 REVIEW.md，對應 Astra 原 README 的四項要求。EXTRA24.md 是另外的數學附議，未改 A00 檔案。兩份均保留 IDEA／TEST，沒有 Lean 4 簽署。

## 快速交接

- 原包兩次重放一致。式 (7) 的 12 格和原稿 §5 的 72 格未見域內反例。
- 測試生成函數的入口比 §6 寬。large_family(48,165) 在 run17.py 第 29 行失敗。首格是對的，失敗的是內部計數斷言。此例在 §6 域外。
- 三例外且 N 至少 42 時，新增固定 24 格的推導與讀出。17 人例顯示人數條件不可直接丟掉。附議依賴 R17 的雙例外命題及篩分估計。

## 可重放檔案

| 程式 | 用途 |
|---|---|
| replay.py | 在兩個全新臨時目錄按原 README 次序重放，核 17 個檔案及標準輸出。replay.txt 分輪保存結果 |
| independent.py | 不匯入任一選時器。讀取原 ZIP 內 JSON，重建整數證書、弧端點、刪除檢查和界常數 |
| covers.py | 不匯入任一選時器。枚舉放寬的否決模式，搜尋小核可行而全格為空的反例 |
| test17.py | 匯入原包，與直接逐格真值比對，檢驗提升、限額、分數、邊界與已知測試函數差異 |
| extra24.py | 新附議的讀出器。由 test17.py 載入，會使用未改動的 A00 基礎函數 |
| spot.py | 定向核限額、非單調前綴、gcd 提升與未編譯 Lean 草稿中的數字例子 |

## 重放命令

使用 CPython 3.12.16 標準庫，保留斷言。在解壓副本執行。原 ZIP 留在本層，不必手動解壓。部分窮舉僅用於獨立對照。

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B replay.py > replay.local.txt
cmp replay.txt replay.local.txt
for job in independent covers test17 spot
do
    python3 -B "$job.py" > "$job.local.txt"
    cmp "$job.1.txt" "$job.local.txt"
    cmp "$job.1.txt" "$job.2.txt"
done
sha256sum -c SHA256SUMS
~~~

test17.py 會刻意捕捉並核對已記錄的域外斷言。任一其他斷言失敗會使程式中止。新程式兩輪輸出已逐位元組比對。SHA256SUMS 不含自身。原 ZIP 內有 A00 自己的校驗清單。

2026-12-17（+08）· TF-N OPEN · WEB OFF · 不開 Q · 不上牆、不改台帳
