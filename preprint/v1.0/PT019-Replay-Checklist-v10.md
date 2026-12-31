# PT-019　復跑清單（Replay checklist）

v1.0　｜　2027-01-01　｜　WHY、TF-N、D12a 仍為 OPEN

第一步先對照另外交付的摘要，確認取得正確版本的 ZIP。以下命令從解開的總交件根目錄執行，使用兩個空目錄。離線環境需先提供 Python 3.12、Lean 4.16.0（含 Std）、unzip、sha256sum 和 cmp。作者自查使用 Linux x86_64，沒有打包工具鏈。

~~~sh
set -eu
sha256sum -c SHA256SUMS
for i in 1 2
do
  mkdir "review-$i"
  unzip -q PT019-Replay-v10.zip -d "review-$i"
  (cd "review-$i/PT019-Replay-v10" && sha256sum -c SHA256SUMS)
  (cd "review-$i/PT019-Replay-v10" && python3 -I -B replay.py) > "review-$i.log"
  tail -n 1 "review-$i.log"
done
cmp review-1.log review-2.log
~~~

預期末行為 `PASS PT-019 v1.0 | WHY / TF-N / D12a OPEN`。不同平台的 Lean 版本列可能不同。作者版日誌為 `replay-1.log`、`replay-2.log`。中止、資源不足或缺工具應記為未完成。

| 對象 | 本次基準 | 應查檔案 |
|---|---|---|
| 內層清單 | 56 個檔案，清單不計自身 | `SHA256SUMS` |
| 逐例與調度 | 676 筆輸入，666 個相異有序輸入。Python 核對 default、early、gates、classic 四種模式 | `results/first.csv`、`results/routes.jsonl` |
| Lean 具體證書 | `All676.lean` 只涵蓋預設模式（default）676 筆輸出。其餘模式由 Python 核對 | `cube/lean/All676.lean` |
| 公式圖譜 | 29 組完整 D3 與 1 組四行子題，26 項僅索引。12、16、2 筆分別為公式命中、僅結果驗收、反例證書 | `atlas/`、`atlas_check.py`、`results/atlas-audit.json` |
| 配對和標號 | 51 個速度對，234 個行與標號的組合，32 筆交接成功。後兩項含負對照 | `evidence.py`、`results/tables45.json`、兩張明細 CSV |
| 半圈鏈和高度 | 8 條局部聲明。檢查 §2、§4、附錄 B 的定義對齊 | `local/Bridge02.lean` |
| 公理輸出 | 28 次模組編譯。918 行回報，912 行相異，扣除逐筆證書後餘 236 行 | `results/axioms.txt`、`results/appc.json` |
| 負對照和竄改 | 多一行的控制例可驗 NO，正式域拒收。截鏈及改差額兩例均被拒 | `replay.py`、`cube/certificate.py` |

`replay.py` 會從暫存目錄重編。`local/audit.tail` 用於補印 Relay60 的指定公理。`results/lean.log` 是歷史子集，不能代替本次兩份日誌。公理回報僅覆蓋指定聲明，不代表對每個定義進行完整稽核。

## 發布版抽查

1. 以 N=2、單行 1 確認恰到半圈要繼續驗收，正解為 1/2。改成非嚴格越界會錯。
2. 以頁 7 的 N=8、B=5、C=1 核查反證使用了哪些前提。
3. 比較頁 11 的 V8 和最後一列。前者有整除行，後者的總數雖足夠卻缺一個標號。
4. 逐字對照圖表與開區間的嚴格性，檢查聲明是否只證所宣稱的方向。復跑結果不單獨構成簽核。

5. 對照附錄 A 第 11 項，超過窄表高度的 (1,2,5) 仍在 1/4 通過。第 29 項指定的九個分母上 1,636 個分子失敗，分母 11 另有 $2/11$。第 30 項分母 30 失手，$5/12$ 通過。

## 檔案版本

總包內的 PDF 是保留作者文件屬性的發布原檔。第 7 節印出的 SHA-256 只對應 `PT019-Replay-v10.zip`。各層的 `SHA256SUMS` 請在該層根目錄核對。不要重新壓縮後再比對 ZIP 雜湊。公開發行請從總包抽取檔案，以免平台在單獨傳輸 PDF 時加入內容憑證而改變位元組。
