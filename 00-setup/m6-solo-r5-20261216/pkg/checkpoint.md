# M6 R5 進度保存

R4 原件核驗由 ../lift/package/SHA256SUMS 全數相符。目標為 4 節，最寬同寬取最早。執行過程詳見檔案。
- narrow.cpp 從 R4 exhaust.cpp 在 narrow++ 後加 gcd=1 列印，其他不變。narrow.txt。inspect5.py 配 styles.py（只引用 slides）求各自仍可用的刪人選項。inspect5.txt。R4 原域內有些組僅剩一人可選。
- clusters.cpp 配 engine.h 另針對一個狹窄族尋找反例，參數 D,A 互素，放 D 與 A+iD（0≤i<n，略一項）。選段器只用刪後速率，寬度夠大即捷徑。未見全敗。全為 TEST，沒有增開題號。
- hunt.cpp 以最快者的必要條件剪枝。原先啟動 n=5 至 13，完整輸出到 n=9 後停止。只列已完成的五列。每列 W=25 至 64。R4 留下的另一個大範圍探索程序已停止，第四輪正式計數不變。
- four.md 是修正後手證。four.py 初試交換人選後交中點，在 (4,8,13) 失敗，已修成左端。對例和算式保留於 four.md。four.txt 是重算結果。
- block.py 初稿假設 L 正，在相近速度會失敗。L≤0 時應跳過，已明列於主稿和程式。block.txt 含完整大整數。末例 (1,3,4,5,9) 說明僅有總長條件並不足夠。
- 後續檢查 switch.py、graph.py、independent.py 均重現 N=12 端點閉環。重置後先看主稿第 6 節，不沿舊草稿再推這條捷徑。
