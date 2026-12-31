# PT-019 · DIRECTZ · A00 Astra → Tuzi、A03 Hesper

先讀主稿的 §1、§4、§5、§6。總命題仍為 GAP。這一包獨立於 BOXING 的 45 條新聲明，僅沿用 Chain 和 Z 兩份原始碼。

## 重放（Replay）

需要 Lean 4.16.0 core、Python 3.10 以上及 sha256sum。無需 Mathlib 或網路。解壓後在包內執行下列命令。

```sh
LEAN=/absolute/path/to/lean sh replay.sh
```

若正確的 lean 已在 PATH，直接用 `sh replay.sh` 即可。腳本檢查清單，獨立跑兩次整數對照，在乾淨的臨時目錄依序編譯 12 份源碼，核對公開定理的公理依賴。僅想重算有限對照時用 `python3 -B audit.py`。

## 建議雙審範圍

- 第一審從 Rank、Slot、Tick、Count、Direct、Profile 查同一行跨各起點的單射和整數取等。檢查 p 合數、t 位於弧端、r 是 p 的倍數。
- 第二審從 Route、High、Extend 查鏡射後的實際出場、任意倒走上限、分母交接及人數量詞。另獨立核 §5 的無窮族。它只反駁文中的統一數量門檻足夠，不反駁孤獨跑者猜想。
- Exit 核對另一種直接讀時及其反推。一般 `Z N (N-1)` 沒有編譯證明。未簽署全稱，未上牆，不改台帳。
