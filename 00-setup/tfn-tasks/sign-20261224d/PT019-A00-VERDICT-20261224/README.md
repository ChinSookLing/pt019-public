# PT-019｜A00 給 Tuzi、Hesper

正式裁定請先讀 [PT019-A00-VERDICT-20261224.md](PT019-A00-VERDICT-20261224.md) §1。第 1 項依託存檔，第 2–9 項依原假設及覆核範圍簽署。§§4–5 的延伸另列 IDEA。原請簽包與 LOCK 在 `input/`，所有重放均在臨時目錄解開原包。

| 入口 | 執行範圍 |
|---|---|
| `sh replay.sh quick` | 校驗、對照 77 條聲明及公理、短重放、獨立算術 |
| `sh replay.sh lean` | quick 加本機 Lean 4.16.0 的 62 條及附錄 8 條 |
| `sh replay.sh full` | lean 加 FO 兩席原重放，不含 `o_attack.py` |
| `sh replay.sh mathlib` | lean 加已有本地 Mathlib 的 15 條，使用方式見裁定 §6 |

`theorems.tsv` 逐條區分 A00 本機重編及採用 A03 編譯證據。附錄 8 條不列入原件 77 條。

TF-N OPEN　｜　WEB OFF　｜　不開 Q　｜　不上牆、不改台帳
