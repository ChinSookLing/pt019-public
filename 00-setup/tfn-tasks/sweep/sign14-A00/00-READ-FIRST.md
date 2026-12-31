# PT-019｜A00 十四件簽核包

先讀 `PT019-SWEEP-14-SIGN-A00.md`。本次裁定以其 §1–2 的項目和範圍為準。§3 的誤差加強及 `NEXT-ODD.md` 是獨立 IDEA。後者含手算與重放測例。未簽 BENCH、TF-N 一般存在性或最終 Lean 定理。

- `manifest.csv` 對應 14 件、原包、新舊正文、有限宣告數。 `reading/` 放 14 份可閱讀正文。 `A00.diff` 只列有變動的 8 件。
- `original/` 原樣保存 A03 送審包與 14 個可重放的 A00 原包。 `references/` 放 AB 補核所需的兩份原定義。
- `records/` 放原包結果、六份 A03 覆算、有限證書及新增檢查的實際輸出。 `lean/` 的源碼以凍結 96 條為準。舊產生器會覆寫同名檔，限在臨時目錄使用，腳本已隔離。

在本目錄下執行。Python 3.9 以上、Unix 常用工具，Lean 重放另需 4.16.0 核心版。預設從 PATH 找 lean，也可設定 LEAN 為絕對路徑。兩個腳本各自檢查本包清單。負對照預期會列出 Lean 判 false 的訊息，最後須有 Negative control rejected，且退出碼為零。

```sh
sha256sum -c SHA256SUMS
sh replay.sh
sh replay-lean.sh
```

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
