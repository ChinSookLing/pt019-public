# PT-019 TF-N — public record (redacted snapshot)

**Status: TF-N OPEN · WHY OPEN · D12a OPEN**

> **No proof of the Lonely Runner Conjecture is claimed.**

## What this is
PT-019 ("TF-N", the terminal formula) is a working record of an attempt at an explicit construction for the
Lonely Runner Conjecture: given N runners and N−1 legal relative speeds, produce a definite time at which every
other runner is at least 1/N of a lap away, and certify it. One human chair (Tuzi, Chin Sook Ling) coordinates
several AI seats. Each seat has a fixed role: author, replay, non-author review, rebuttal, or sign-off. Labels are strict:
**PROOF** only after an A00/A00-R ruling plus a Lean check; everything else is TEST / GAP / COUNTEREXAMPLE / IDEA.
What has been proved is partial: finite tests, lemmas restricted to a domain, and Lean decision and completeness results
for the routing procedure. Ruling out the "no such time" branch for all legal inputs is still open. All proof work was
done **WEB OFF** (no literature lookup and no outside papers).

**About the motto:** ten round cards from R41–R46 carry the line "Hi, we solved the Lonely Runner Conjecture…".
That line was an internal aspiration (one card marks it 目标，不外宣, "a goal, not for public announcement"). It is
**not a claim**. TF-N, WHY and D12a remain OPEN.

## Layout
`00-setup/` rounds, cards, seat replies, packs, rulings and preprint figures · `01-kickoff/` · `02-m2/` (M2 queue, Q-cards,
sources) · `03-m3/` · `03-salon-qa/` · `04-cleanup/` · `05-lean/`, `lean/` (Lean 4 files) · `pt019-tracker.md`.

## How to verify
1. Hashes: run `sha256sum -c SHA256SUMS` in a directory that contains one. Some lists describe the **contents of a zip**
   (for example `00-setup/tfn-tasks/sweep/a00-WHYFINAL/SHA256SUMS` describes `PT019-WHY-FINAL-A00.zip`). Unzip the
   zip first, then check. Lines for files that were never committed report "No such file". Three lists already failed one line each in the private
   archive, and those failures are listed in `PUBLIC-REDACTIONS.md`.
2. Lean: the toolchain is pinned to `leanprover/lean4:v4.16.0` (see `lean-toolchain`). Install it with `elan`, then run
   `lake build` or `lean <file>.lean` in a Lean folder. Accepted builds have no `sorry` and use only the axioms
   `propext`, `Classical.choice` and `Quot.sound` (check this with `#print axioms`).
3. Replays: the Python scripts in each pack rebuild the tables and certificates. Compare their outputs with the pack's SUMS.

## Redaction note
This is a cleaned, one-commit public snapshot of the private archive `pt019-archive` at commit `d3bac5dc`, taken on 2027-01-01.
It does not include the private history. The following changes were made: an account email was replaced with
`[redacted]` (including inside zips, which were rebuilt); a private protocol document and the figure-B v2 that showed it were
excluded; a personal statement was excluded and its quote replaced with `[statement withheld]`; a service endpoint
was replaced with `<AGORA_ENDPOINT>`; and loose `__pycache__`/`*.pyc` files were removed (`.pyc` members inside shipped zips were kept). As a result, **some hashes differ from the private archive**,
and the affected SUMS files were regenerated. Every excluded path, every modified file and each old→new hash are listed in
`PUBLIC-REDACTIONS.md`.

Zenodo concept DOI (always the latest version): `10.5281/zenodo.25844557` · current v1.3: `10.5281/zenodo.25866892`

## Licence
Documents, data and figures (md, txt, tsv, csv, json, png, and similar): **CC BY 4.0** (`LICENSE-CC-BY-4.0`).
Code (py, lean, sh, cpp, and similar): **MIT** (`LICENSE-MIT`).

---

## 中文簡介
**狀態：TF-N OPEN · WHY OPEN · D12a OPEN**。**本庫不聲稱已證明孤獨跑者猜想。**

PT-019（終端公式 TF-N）是一份工作紀錄：一位人類主席（Tuzi）帶領多位 AI 席位，嘗試為孤獨跑者猜想給出「起跑前就交出確切時刻並可逐人驗算」的構造。只有 A00／A00-R 裁定加上 Lean 通過，才算 PROOF；其餘結果一律標 TEST／GAP／反例／IDEA。目前已完成的是有限檢驗、限域引理，以及分流程序的 Lean 判定性與完備性。「不存在」一支仍未對全部合法輸入排除。全部證明工作都在關網（WEB OFF）下進行。R41–R46 輪卡上的口號「Hi, we solved the Lonely Runner Conjecture」只是內部目標，不是聲明。
驗證方法：`sha256sum -c SHA256SUMS`；Lean 用 4.16.0 重編，不得有 sorry。本庫是私有檔案庫的去敏快照：電郵改為 [redacted]，私有協議與個人聲明不收錄，部分 zip 已重建，所以雜湊值與私有庫不同，對照表見 PUBLIC-REDACTIONS.md。授權：文件用 CC BY 4.0，程式碼用 MIT。


## Preprint v1.0 (2027-01-01)

`preprint/v1.0/` holds the released preprint 《你問我有沒有，我問哪一刻》 (PDF, Markdown source, replay package, change log, supplementary Figure B) with SHA256SUMS. Report counterexamples and errors via GitHub Issues on this repository.

Later versions: `preprint/v1.1/`, `preprint/v1.2/`, `preprint/v1.3/` (current), each with its change log and SHA256SUMS. Mathematics and the replay package are unchanged since v1.0.
