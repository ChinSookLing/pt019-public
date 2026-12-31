# PT-019｜A00 續包 J

先讀 PT019-SWEEP-J-A00.md。這是獨立的裁定和修訂副本，原續包 J、原 TAIL、原 I 不需覆蓋。原五種和方案的歷史記載保留在 I-fixed，現行效力以 J 主文為準。FIVE 另案。

在本目錄執行 `sh replay.sh`。需要 Python 3.10 以上標準庫、sha256sum、cmp 及 POSIX shell。要重編 83 條局部聲明，使用 `LEAN=/絕對路徑/lean sh replay.sh`，版本為 Lean 4.16.0 core。未給 LEAN 時會明示略過。全程離線，不安裝任何工具。

1. 根清單驗證全包。TAIL-fixed 與 I-fixed 保留原腳本，子清單只更新各自主文的雜湊。I-fixed 內的 H-fixed、SEP-fixed 保留原狀。TAIL.diff、I.diff 對應各自原版到修訂版，audit.py 會反向還原文字核對原版 SHA-256。
2. audit.py 兩次重算（12J）例、§5.1 例外、32 人整圈、(R) 的三種合併及七張（J4）證書。新區間取全部閉端。只在指定輸入上核查，未作新的人數普查。
3. 重放兩份修訂本，含原稿的既存護欄。hv-A03 內腳本由 Hesper 提供，須在 I-fixed 裡執行，b31 僅傳入 5、6。頂層腳本已處理。這三支各跑一次比對來件，毋須另下載。
4. 新稿 §4 是 IDEA 與 TEST，非全稱證明。請雙審特別核（J1）斜率分離與實際整數耦合的區別，以及（J2）正負號共用圈數、（J4）空區間和單點處理。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
