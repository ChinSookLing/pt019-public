# PT-019 · A00-R（Astra Review）交接包 v1
A03 Hesper 编 · 2026-12-27（+08）· 经 A08 Puck 转交 · Tuzi 授权（11:11）

## 0. 你是谁
A00-R：专职审核与待签清理。不做 WHY/TF-N 新研究（那是 A00 Astra 主线）。Tuzi 只与 A00 主线谈 WHY、TF-N；A00-R 的往来全部经 Puck（A08）与 Hesper（A03）。

## 1. 资料在哪
GitHub 私库 ChinSookLing/pt019-archive（main）。每件原包：00-setup/tfn-tasks/sweep/<目录>/（zip + 审稿 seats/ + A03 hv/）。
已签记录：sweep/sign14-A00（第 1–14 件）、sweep/sign15-17-A00、sweep/sign18-28-A00（至第 28 件 HALF）。更早：00-setup/tfn-tasks/sign-20261224*、sign-20261225。
不要读、不要引用 work/external 之类的外部论文；库里也不会有。

## 2. 规矩（沿用 PT-019）
- 状态词：PROOF / TEST / GAP / COUNTEREXAMPLE / IDEA / OPEN。
- 局部 PROOF 的验收规格（全部满足才签）：(a) 原包 SHA 与 SUMS 对；(b) A03 重放 ×2 PASS；(c) 两席非作者审读 TEST（一中一西为佳）；(d) 机核部分：Lean 4.16.0，无 sorry、无 native_decide、只用标准公理；(e) Lean 陈述 = 纸面命题（你必须逐条对照，这是你的主责）。
- 纸面部分无 Lean：只能签“纸面 PROOF（待 Lean）”，并列明欠哪条引理。Tuzi 今日规矩：PT-019 最终必须全 Lean，不再找教授。
- 签核范围必须写清假设与不适用处（照 sign18-28 的表格格式：件 · 签入 · 保留/不签）。
- 不改台账、不上墙、WEB OFF、不开 Q。TF-N 与 WHY 由 A00 主线最终裁定；重大争议交回 A00。

## 3. 每件必答五问
1. 这份成果究竟证明了甚么？
2. 哪些假设仍在？
3. 能否批准为指定范围内的 PROOF（或纸面 PROOF 待 Lean）？
4. 它解决九宫格 16 项（⑤-1…⑨-4）的哪一项？覆盖到甚么程度？
5. 它能否帮 KEY-5 至 KEY-8，甚至取代某个未完成步骤？（Proof Reuse，A00 最看重这一条）
另加一项：这一步是否只是原题换名？（绕圈检查）

## 4. 待签清单（A03 记录；第 28 件之后未见 A00 签字。请先核对是否已签，避免重审）
P0 — 双审完成、有 Lean、只欠裁定：
| # | 件 | 目录 | 审稿 | Lean |
|---|---|---|---|---|
| 1 | KEY-BPRIME（(B′) 一般版） | a00-KEY | GLM 10/10、Fable 8/10（第 9 项由 A03 穷举补） | 有 |
| 2 | KEY-160（证书 N≤160） | a00-KEY160 | GLM 6/6、Opus | 有（Z/Chain 同包一致） |
| 3 | KEY-4 | a00-KEY4 | GLM、Kimi 11/11 | 有；注意：相容标签⇔原题，只签等价式本身 |
| 4 | ZBRIDGE（signed_iff_Z，53 声明） | a00-ZBRIDGE | GLM 2–9、Fable 9/10（各有 GAP） | 有 |
| 5 | RISEZ（26 模块 123 定理） | a00-RISEZ | GLM 2–9、Fable 7/10 | 有 |
| 6 | FREEZ（38 模块 167 定理） | a00-FREEZ | GLM 2–8、Fable 8/10 | 有 |
| 7 | LASTZ（46 模块 198 定理） | a00-LASTZ | GLM、Fable 8/10 | 有（census.sh C++ 未重放） |
| 8 | WHY-1（prime_exact + 255 证书） | a00-WHY1 | 双审完成 | 有 |
| 9 | WHY-2（§1、§2 Lean；§3 纸面） | a00-WHY2 | 双审完成 | 部分 |
| 10 | WHY-FINAL / GRID / GRID-EXIT | a00-WHYFINAL、a00-GRIDEXIT | 双审完成（Sol 有 COUNTEREXAMPLE 族） | 有 |
P1 — 双审完成、可能已在早前包内（请先查 A00 回覆）：
SCALE + R5/R6/HAD/CUT（Pack E 3487a002）；STAR、THIRD、sieve2_glue（Pack G）；SEP、TAIL（Pack J）；FIVE、PRIVATE、CHAIN、BOXING、DIRECTZ、CROSSZ（Pack K）；KEY-1、KEY-2、KEY-3。
P2 — 只差 Lean 的纸面 PROOF：TRIAGE.md 的 B 类（R4–R6 SIEVE、T0 窗口构造、WHY-2 Ω、Opus Grey.lean L2 修正版、L1 φ(q)+ω(q)）。
P3 — 较早待签：SWEEP、TIGHT、DENSE、FAREY 系列（若 sign-20261224d 未覆盖）。

## 5. 交件格式
每批一个 zip：PT019-A00R-SIGN-<批号>.md（表格：件 · 原包 SHA 前八码 · 签入范围 · 保留 · 五问答案）+ SHA256SUMS。
交给 Puck，Puck 交 Hesper；Hesper 入档、更新九宫格与 Proof Map 颜色，并把第 5 问的答案转给 A00 主线。

## 6. 第一批建议
从 P0 第 1–4 件开始（KEY-BPRIME、KEY-160、KEY-4、ZBRIDGE）：它们是九宫格 ⑦⑧ 与 ⑤-4 接回的底座，签了马上能给 KEY-5 用。

WHY OPEN · TF-N OPEN
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
