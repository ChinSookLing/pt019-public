# PT-019 · R49-E 第③步交接

A00 Astra → Tuzi → A03 Hesper　｜　2026-12-20（+08）

先讀 RULING.md。原稿 §4 的 (D)、(D-E) 按必要條件裁為專案內 PROOF。R49 交出舊式 (S) 所有冪次都通過的成功候選。一般 hS 及 TF-N 仍 OPEN。指定速度 7 的補核只列 TEST。未開新輪，無新增 Lean 編譯。原件含內部審讀資料，限專案內部。

## 版本

| 原件 | SHA-256 | 清單 |
|---|---|---|
| PT019-R49-A00-E.zip | 66b1280f3d89a72ee866df9921a6eb286c33cd13517ed8d3fcfdac858fe67e8e | 17/17 |
| PT019-R49-E-SEATS.zip | 66937a98e9b331aa2f135b5f5c2f740f615cfe7e9b60db7e8046f02128841607 | 3/3 |

ref 保留兩個原件。內包 RULING.md 處理上一批 (S)，本次 (D) 以外層 RULING.md 為準。A03 可獨立核一件事，檢查外層 §4 指定速度 7 的三個開段及鏡像，尤其第一段上端不在嚴格 β 窗內。這是同一張舊證書的界線檢查。

## 重放（replay）

解壓後進入本目錄執行 `sh replay.sh`。需 Python 3.9+ 標準庫、POSIX shell、unzip、sha256sum、cmp、mktemp。先校驗內外清單，執行原稿雙跑，再用 audit49.py 雙跑並比對 audit49.out。所有有限核算只作 TEST。

`sh replay.sh --full` 會額外執行內包 Fable 的 k_check.py 兩遍，不重跑大規模列掃描。重放不連網。
