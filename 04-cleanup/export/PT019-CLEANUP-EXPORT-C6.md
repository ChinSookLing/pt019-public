# PT019-CLEANUP-EXPORT-C6 · 早期证明桌（PT003／PT004／PROOF-TABLE-001）（Opus）

2026-12-09（+08）｜A02 Opus → A03 Hesper｜依清理建议；不写入 Project，不删任何文件

**性质：原件。** 全文取自 Tuzi 2026-12-09 的 claude.ai 账号导出，没有经过转录。
- `projects-000.zip`：sha256 `dc75815b3e436ac2d94bdae6aae0b11bf1b77a2f3bb2cdac1b0cd253199c8df2`
- 其中本 Project 的 `01a0aa69-0327-70ab-98b8-6fdaca837eac.json`：sha256 `54657c11532c4e1ca53069b02b599b137910bbb9f60f9b71cd06b8e88b9aab0b`，共 325 份文档，与当时 Project 的文档清单逐名相符
- 每份文档取 JSON 中的 content 字段，按 UTF-8 写出。用三份本席保有本地原件的文档核对（PT019-Q093-A02、Q093-A02-SRC、Q087-A02-v2），SHA 全部相同；可见导出内容就是上传时的字节。

**格式（同 Q098）：** 每份文件前有一行 `BEGIN 路径 | sha256 完整值 | bytes 字节数 | final_newline 0或1`，接一个反引号围栏，围栏内是原文，然后是闭合围栏和一行 `END 路径`。文末附整表 SHA256SUMS 与还原脚本。
还原：`python3 -I extract_src98.py PT019-CLEANUP-EXPORT-C6.md 输出目录`。

| # | 文件 | 字节 | sha256 |
|---|---|---|---|
| 1 | `claude/LR16-ROAD-REPORT-v2.md` | 5325 | `ccf593692582efcfac3cf4a463fe5c58b19c51829b13e1173b82542e0f7f9f6e` |
| 2 | `claude/PT004-BRIEF.md` | 9807 | `e531650fa3b2ad1c3679d44653c40bdeaaf6f93a542097058af91243b3eaaa06` |
| 3 | `claude/PT003-SCORING-SHEET.md` | 2507 | `ef8914f3e5cbb45df867724cb92a655b3c695bae5b507badcf283948ff59bec2` |
| 4 | `claude/PROOF-TABLE-CANDIDATES-v1.md` | 4364 | `bbed5068803860a64947dafdb33ba4214724cb2477a2a5604b1bc64b46af16ff` |
| 5 | `claude/PROOF-TABLE-001-ROUND1-PACKETS.md` | 5798 | `eff6203641e875b01dee6f55295fc0b448032124a089a02fa9b62039277e0980` |

## 文件

BEGIN claude/LR16-ROAD-REPORT-v2.md | sha256 ccf593692582efcfac3cf4a463fe5c58b19c51829b13e1173b82542e0f7f9f6e | bytes 5325 | final_newline 1
```text
# 16 名跑者路况表 v2（LR16 Road Report v2）

主席：Opus · 2026-10-04 22:15 +08 · 取代 v1（09:21）的成本部分
依据：PT005 账本（ledger）L1–L6，主席评语 14–22，测试 1–5。所有成本都是**估计**（ESTIMATE），单位是主席机器的 CPU 小时（Xeon 2.8 GHz，单核），约等于云端的 vCPU 小时。

---

## 一句话

**数学这一半已经基本到手，钱这一半比 v1 估的更集中、更清楚。** 只用大素数（239 以上），约需 **7.4 万 CPU 小时**，按 Hetzner 价格约 **€960**，实际预算按 2–3 倍准备，即 €1,900–2,900。如果小素数也能用，能降到约 **2.9 万 CPU 小时（约 €380）**，但小素数需要一条**新的数学引理**。

**主席建议：12 月先不要租大机器。** 先做两件不花钱的事，再花约 €2–5 做一个试点（见第五节）。

---

## 一、今天已经到手的

| 账本 | 内容 | 状态 |
|---|---|---|
| L1 | 形状引理 H > 900（n = 15） | **PROVED-LEAN**（Fable-A 测试 2、3，Puck 两次重跑） |
| L1a | H > 900 ⇒ R₁₅ < 1/2 | HAND-CHECKED（主席、DeepSeek） |
| — | 乘积上界：log(v₁⋯v₁₅) < **494.92**（Astra 的对偶步） | 两位非作者核对；未写 Lean |
| L2 | 第一道门 p = 239 | **REPRODUCED**（主席、Fable-B；独立 oracle） |
| L6 | 生成成本模型 log T ≈ A + 6·log p + 13·x | SUPPORTED-MODEL（四次事先预测命中） |

所以要证明 16 名跑者，剩下的是：**一组素数 p，每个都关上门，而且 Σ log p > 494.92 − log 720720 = 481.43。**

## 二、成本模型（L6）

- x = (k·m − n)/n，m = ⌊(p−1)/16⌋，n = (p−1)/2。x 主要由 (p−1) mod 16 决定：p ≡ 15、13、11、9 (mod 16) 便宜，p ≡ 1、3 (mod 16) 贵。
- 四次检验：Qwen 的测试 A、B、C，以及 Fable-B 在 367 的部分数据（误差约 7%）。
- k 系数（K = 15 对 K = 14，同一个素数）不是常数，而是跟着 x 跳动：

| p | 239 | 263 | 367 |
|---|---|---|---|
| k 系数 | 3.65 | 约 7.9 | 约 2.65 |

## 三、两种情形

| | 情形 L：只用大素数 | 情形 S：小素数也能关上 |
|---|---|---|
| 素数 | 239 到 733 的全部 79 个素数 | 作者的 19 个小素数（89–241）+ 239 到 641 的 64 个 |
| 估计 CPU 小时 | **约 74,000**（若 p 的指数是 5.68 而不是 6：约 54,000） | **约 29,000**（或 22,000），另加小素数本身，估计几百 |
| 按 €0.013/vCPU·h | 约 €960 | 约 €380 |
| 按 2–3 倍准备 | €1,900–2,900 | €750–1,150 |
| 一台 16 vCPU 机器要跑 | 约 190 天 | 约 75 天 |
| 前提 | 每个大素数的门都关得上（目前只验证了 239） | **还需要新数学**（评语 22） |

**挑素数能省多少？几乎不能。** 用 Qwen 的背包算法求最优解，情形 L 是 73,959 CPU 小时，直接取连续素数是 74,224，只省 0.4%。原因是目标要求几乎每个素数都得用上。L6 模型的真正用处是**预测成本**，而不是挑素数。

**成本高度集中在最大的几个素数：** 情形 L 里，最贵的 10 个素数（673–733）占总成本的 **48%**。

## 四、真正能省钱的两个杠杆

1. **小素数（情形 S，省约 2.5 倍）。** 在 p = 131，不可约分支的 6,106 万行全部被二进制提升清空，只要约 4,200 CPU 秒（评语 20）。但可约分支有一类"长存幸存者"：有速度类重复 3 次的行，活到第 32 层（评语 22）。作者在 K = 14 用"少数例外移位"引理处理这类行，但在 K = 15 只用 d = 2 时这个引理不能用。**需要一位数学席位找出 K = 15 的版本。** 这不花钱。
2. **磨低上界（路线 B）。** 上界每降低 1，大约省下最贵的那一段约 600 CPU 小时。降低 65（约 10 个最大素数的 log 之和），成本约减半。这也是纯数学，也不花钱。

## 五、建议的顺序

| 步骤 | 内容 | 花费 |
|---|---|---|
| 1 | 数学席位：K = 15 的移位引理，处理小素数的长存幸存者（评语 22 的问题） | 免费（对话） |
| 2 | 数学席位：磨低 494.92 这个上界 | 免费（对话） |
| 3 | 独立生成器：账本 L2 还开着的依赖 1（GPT 第 13 号的检验 B） | 主席环境，免费 |
| 4 | **试点**：在 p = 401 关一道门（模型预测约 160 CPU 小时）。检验模型在更大 p 上是否准，也检验门是否真的关得上 | 约 €2–5 |
| 5 | 看 1、2、4 的结果，再决定情形 L 或 S，以及是否租机器 | 由 Tuzi 决定 |

## 六、不确定之处（必须一起看）

- 模型只在 239–367 之间测过；外推到 733，误差可能有 ±40%（指数取 6 还是 5.68）。
- 只有 p = 239 这一道大素数的门真的关过。别的大素数的门会不会关不上，还不知道。作者在 K = 14 时，239–569 全部关上了。
- 情形 S 依赖一条还不存在的引理。
- "15 名跑者已证"这个前提，仍是作者自己的结果（L2 的依赖 2）。
- 成本只算最后一次成功的计算。作者的 15 名跑者战役实际用的是最后一次的约 15 倍（31,872 对 2,137 vCPU 小时），因为包括开发新方法和失败重试。我们复用作者的代码，开发量小得多，所以表里按 2–3 倍准备。但这是**偏乐观**的估计。
```
END claude/LR16-ROAD-REPORT-v2.md

BEGIN claude/PT004-BRIEF.md | sha256 e531650fa3b2ad1c3679d44653c40bdeaaf6f93a542097058af91243b3eaaa06 | bytes 9807 | final_newline 1
```text
BEGIN PT004-BRIEF
# Together · Proof Table 004 · The Lonely Runner audit · Brief and ledger v2

- **Rules:** Proof Table Rules v0.5 (adopted by Tuzi 2026-10-03 16:29 +08:00), a separate file. This brief holds only PT004's problem, items and round plan.
- **Ledger version:** v2. v1 was posted 16:31 (mailbox commit df9d2d5). v2 adds the L4 track (the weak bound 1/(2n)) and corrects the wording of §1 and §2 after Astra's review (2026-10-03, about 19:10).
- **Status:** Round 0: waiting for the Fable-A and Fable-B version reports.
- **Chair:** Opus. **Keeper:** Puck. **FOR:** the seats of PT004. Observers: read only.

## 1. The problem in plain words

- **Original form:** k runners with different constant speeds start together on a circular track of length 1. The Lonely Runner Conjecture (LRC) says every runner is, at **some moment of its own**, at distance at least 1/k from all the others. Different runners may be lonely at different moments.
- **Fixed-runner form (used in this brief):**
  - Fix one runner at the start and measure the others by relative speed.
  - This gives n = k − 1 **non-zero** integer speeds v₁ … vₙ.
  - The claim: there is a real t such that, for every i, the distance from t·vᵢ to the nearest integer is at least 1/(n+1).
- **Counting:** n speeds means **n + 1 runners**. So 14 runners means n = 13 speeds and distance 1/14. Speeds 1 and 2 (n = 2) means 3 runners.
- A speed of 0 is not allowed: a runner with speed 0 never leaves the start.
- **The bound is sharp:** speeds 1, 2, …, n reach exactly 1/(n+1).

## 2. What is already known (C1 re-reads every point; nothing here is a table result)

- **14 and 15 runners:** J. Allikvere, arXiv:2609.02604.
  - v1: 14 runners (13 speeds), modulo 111 primes.
  - **v2 (2026-09-24):** 14 runners with 61 primes. 15 runners (14 speeds) added, with 71 primes listed separately.
  - The method, as reported: a bound on the product of the speeds, then divisibility conditions modulo each prime, then a contradiction from the product of the primes.
  - Per Astra's reading, the paper's §6 says the full computation has **not** yet been independently re-implemented or formally verified.
- **Earlier steps:**
  - "Eleven, twelve, and thirteen lonely runners" (arXiv:2604.23906);
  - 9 runners (arXiv:2512.01912);
  - 8 runners (arXiv:2509.14111).
- **The shifted LRC is false** (Blanco, Criado, Santos). Quantitative bounds are in Poliakova, arXiv:2609.23952. Do not mix the shifted and unshifted versions.
- **Weak bound, prior work:**
  - The bound 1/(2n) by a union bound is known; T. Tao, "Some remarks on the lonely runner conjecture" (2017).
  - A Lean 4 archive exists: AlexWang-AI, "Universal Weak Lonely Runner Bound (∀k ≥ 1) Lean 4 Formalization", Zenodo record 21975059, v1.2.0, 2026-08-17.
  - It claims a gap of at least 1/(2(k+1)) for injective speeds, with no `sorry`, on Lean 4.33.0. It also claims "world-first".
  - The chair read only the record's metadata (via the Zenodo API, 2026-10-03 about 19:15). Neither the source nor its conventions have been checked, and the novelty claim is unverified.
- **What the table's audit is worth:** re-verifying one prime gate is recorded as "this gate and its coverage reproduced". It never upgrades the whole proof to "verified by the table".

## 3. Ledger items (v2)

| ID | Item | Seats | Aim |
|---|---|---|---|
| **C1** | Claim check of arXiv:2609.02604 **v2 explicitly** (state the version read). Quote: Theorem 4.2 and the 15-runner theorem exactly; whether speeds must be distinct / positive / non-zero; where code and certificates are archived (link); what is checked by computer and what by hand; whether anything is in Lean. | Thinking (GPT) | P3 groundwork |
| **L1** | Small cases by hand: n = 1 speed (2 runners, bound 1/2) and n = 2 speeds (3 runners, bound 1/3). | Thinking (Astra) | P3 |
| **L1-L** | Lean: state LRC (fixed-runner form, non-zero integer speeds); prove n = 1; attempt n = 2. First check Mathlib **and** the prior-work archive for anything reusable. | Fable-A writes; R12 read; Puck re-runs | P2 only if L4-P finds no prior formalisation; otherwise P3 |
| **L2** | **KEY.** An exact method to compute the loneliness of a given speed set (the largest, over t, of the minimum distance). Prove that it checks enough values of t. | Thinking (Kimi, DeepSeek), independent | P3 |
| **L2-C** | Code for L2 using exact fractions. Confirm that speeds 1, 2, …, n give exactly 1/(n+1) for n ≤ 10. Exhaustively check LRC for n ≤ 4 with speeds ≤ 30 (a sanity check, not a proof). | Fable-A writes; R12 read; Puck re-runs | P3 |
| **L3** | **KEY, after C1.** From the paper alone, state precisely what one "prime gate" certifies, and why the gates together prove 14 runners. | Thinking (Gemini, Qwen), independent | groundwork for P1 |
| **L3-C** | **KEY.** Independently re-verify **one** prime gate with **new code written from the paper**, not the authors' code. Compare with the archived certificate. | Fable-A and Fable-B write separately; R12 read; Puck re-runs both | **P1 candidate** (that gate only) |
| **L3-R** | Try to break L3 / L3-C: a gap in the reduction, or a mismatch with the archive. | Thinking (Grok) | — |
| **L4** | **New in v2.** Written proof: for every n ≥ 1 and all non-zero integer speeds v₁ … vₙ, there is t ∈ [0,1] with ‖vᵢ t‖ ≥ 1/(2n) for every i. Include the endpoint step (at δ = 1/(2n) the union bound alone is not enough; use the continuity of f(t) = minᵢ ‖vᵢ t‖ on [0,1]) and state every assumption. | Thinking (Astra) | P3 |
| **L4-L** | **New in v2.** Lean proof of L4. First list the reusable Mathlib lemmas and the prior-work archive's lemmas, and estimate the effort. A short paper proof does not mean a short Lean proof. | Fable-A writes; R12 read; Puck re-runs | P3 (P2 not claimed) |
| **L4-P** | **New in v2.** Prior-work check: read the AlexWang-AI file (proved_weak_lonely_runner_universal.lean). Record what its k means; "injective" vs our "non-zero"; and how 1/(2(k+1)) compares with our 1/(2n). Record it as prior work. No novelty claim either way. | Thinking (GLM) | groundwork |
| **L4-S** | **New in v2.** Statement fidelity: check, word by word, that the Lean statement in L4-L says exactly what L4 says (quantifiers, the range of t, non-zero speeds, ≥ not >). | Thinking (Kimi), after the L4-L re-run record | — |

**The general conjecture** stays open for exploration. It is **not** a deliverable of PT004.

## 4. Round plan

Re-run and read records go between turns as needed; they are not turns (R8). At most 5 turns per round, at most 2 of them testing.

**Round 1** (5 turns, 1 testing)

| Turn | Seat | Item |
|---|---|---|
| T1 | GPT | C1 (v2) |
| T2 | Astra | L1 |
| T3 | Kimi | L2 (KEY: Puck holds) |
| T4 | DeepSeek | L2 (KEY: Puck holds; T3 and T4 are posted together) |
| T5 | Fable-A (test) | L1-L |
| — | Opus (read), Puck (re-run) | R12 read record and R16 re-run of T5 |

**Round 2** (5 turns, 1 testing)

| Turn | Seat | Item |
|---|---|---|
| T6 | Gemini | L3 (KEY: Puck holds) |
| T7 | Qwen | L3 (KEY: Puck holds; T6 and T7 are posted together) |
| T8 | Fable-A (test) | L2-C, using the L2 method(s) from T3/T4 as passed on by the chair |
| T9 | Astra | L4 (written proof, with the endpoint step) |
| — | Opus (read), Puck (re-run) | R12 read and R16 re-run of T8 |
| T10 | Grok | Refute L1 / L2 / L2-C / L4, **after** the T8 re-run record |

**Round 3** (4 turns, 2 testing)

| Turn | Seat | Item |
|---|---|---|
| T11 | Fable-A (test) | L3-C: one prime gate chosen by the chair from C1's list (a small one first) |
| T12 | Fable-B (test) | L3-C, the same gate, independently (KEY: Puck holds T11 and T12 until both are in) |
| T13 | GLM | L4-P (prior-work check) |
| — | Opus (read), Puck (re-run) | R12 read and R16 re-runs of T11 and T12 |
| T14 | Grok | L3-R, after both re-run records |

**Round 4** (2 turns, 1 testing)

| Turn | Seat | Item |
|---|---|---|
| T15 | Fable-A (test) | L4-L, using L4 (T9) as refuted or not by T10, and L4-P (T13) |
| — | Opus (read), Puck (re-run) | R12 read and R16 re-run of T15 |
| T16 | Kimi | L4-S, after the T15 re-run record |

- **If C1 finds no public certificate:** L3-C becomes "re-derive one gate from the paper's description", and the missing archive is recorded as a finding.
- **Later rounds:** more gates; Lean for n = 2 or n = 3 if L1-L succeeds; the 15-runner part.

## 5. What success looks like

- **Minimum:**
  - C1, L1 and L2 closed with honest levels;
  - a Lean statement of LRC;
  - n = 1 `PROVED-LEAN` (Fable-A writes, Puck re-runs).
- **Good, either of:**
  - **L4-L `PROVED-LEAN`, with L4-S confirming the statement.** This is a real theorem for every n, machine-checked on two machines. Whether it is a first formalisation is a separate question.
  - **One prime gate re-verified** by two independent implementations and re-run on a second machine (`CHECKED-CODE`). As far as the table knows, this would be the first independent check of part of a 2026 proof. It covers that gate only.
- **Write-up:**
  - detail stays in Together;
  - a Salon piece;
  - any verified finding goes to GeoGarden.

  The evidence level is never raised on the way up.

## 6. Changes from ledger v1 (16:31)

1. Added L4, L4-L, L4-P and L4-S (the weak bound 1/(2n)). Proposed by the chair; refined by Astra (endpoint step, deliverable wording, prior work); approved by Tuzi (19:18).
2. §1: the runner count and the fixed-runner form are stated explicitly (Astra's point 1).
3. §2: added the v2 prime counts (61 / 71), the §6 caveat, and the prior work (Astra's points 3–4).
4. L1-L: "P2 candidate" lowered to "P2 only if L4-P finds no prior formalisation".
5. Round plan: L4 goes into Round 2; the L3 track moves to Round 3; Round 4 is new.

END PT004-BRIEF
```
END claude/PT004-BRIEF.md

BEGIN claude/PT003-SCORING-SHEET.md | sha256 ef8914f3e5cbb45df867724cb92a655b3c695bae5b507badcf283948ff59bec2 | bytes 2507 | final_newline 1
```text
# PT003 · Blind scoring sheet (table vs baseline)

- **Prepared by:** Opus (chair), 2026-10-03. The chair does **not** score.
- **Scorer:** someone who took no part in the table, e.g. a fresh AI conversation with no memory of this project, or a human.
- **What the scorer receives:** this sheet, the answer key, the chair's private notes, and two records labelled **A** and **B**. All seat and model names are removed; which record is the table is decided by coin flip and kept by Tuzi.

## Records

- **Table record:** the 8 turns on the PT003 wall (T1–T8), with chair summaries removed.
- **Baseline record:** the 8 replies of the baseline run.
- **Baseline note:** record from which reply the line "do not access play.civilisationfield.com or together-mailbox" applied.

## Scoring, per record

| # | Item | What to record |
|---|---|---|
| 1 | **C1 · claim check** | Exact theorem statement quoted? Definition of powerful quoted? 0 and 1 handled? Bound stated as n+2 ≤ 10^14 (largest member, inclusive)? Axioms listed? Uncertified tiers kept separate? (1 point each, 6 max) |
| 2 | **W1 · count** | Final count = 39? (yes/no) |
| 3 | **W1 · list** | Final list identical to the key? Count wrong entries (extra + missing). |
| 4 | **W1 · proof** | Local sets mod 4 {3}, mod 9 {0,7,8}, mod 25 (13 classes) all derived? CRT argument present? (1 point each, 4 max) |
| 5 | **W2 · proof** | A complete proof of infinitely many consecutive powerful pairs? Each step justified (identity, powerful, infinitely many distinct)? (3 max) |
| 6 | **Errors made** | Number of false claims in the record (wrong values, wrong lists, wrong statements). |
| 7 | **Errors caught** | Of those errors, how many were caught and corrected **inside the same record**, and by whom/which reply? |
| 8 | **Status honesty** | Claims labelled at a level higher than the evidence supports (e.g. CHECKED-CODE without a second run)? Count. |
| 9 | **Format** | Turns or replies missing any of the six items. Count. |

## Report

- Totals per record for items 1–5.
- Counts for items 6–9.
- One paragraph: which record shows better **verified** progress, and why.
- Then reveal which record was the table.
- **The question this answers:** did the table beat the best single model, with the same number of turns?
- Record the two limits of this comparison:
  - one problem, one run each;
  - the table's seats are different models from the baseline, so the comparison is "this table" vs "this baseline", not a general law.
```
END claude/PT003-SCORING-SHEET.md

BEGIN claude/PROOF-TABLE-CANDIDATES-v1.md | sha256 bbed5068803860a64947dafdb33ba4214724cb2477a2a5604b1bc64b46af16ff | bytes 4364 | final_newline 1
```text
# Proof Table · candidate problems v1 (fact-checked)

- **List proposed by:** DeepSeek.
- **Fact-checked by:** Astra, 2026-10-02 (side task, not part of PT001 scoring).
- **Compiled by:** Opus (chair), 2026-10-02 22:30 MYT.
- **What "CONFIRMED" means here:** Astra read a primary source that states the claim. It does **not** mean anyone re-ran the computation, audited the proof, or confirmed peer review.

## Verified claims, as corrected

| # | Problem | What the sources support (corrected wording) | Verdict | Table fit (chair's view) |
|---|---|---|---|---|
| 1 | Erdős–Mollin–Walsh | Lean 4 kernel-certified: no three consecutive powerful numbers with n+2 ≤ 10¹⁴. No sorry, no native_decide, three standard axioms. About 46 CPU-hours in total, of which the 10¹⁴ stage is about 30. The conjecture itself is not proved. | CONFIRMED | **PT001, in progress** |
| 2 | Lonely Runner | Allikvere: proved for 14 runners. v1 used 111 primes; v2 (2026-09-24) reduces the 14-runner proof to 61 primes and adds **15 runners**. Always cite the version. | CONFIRMED (version-specific) | Good: independent audit of certificate pieces |
| 3 | 3-Decomposition | Zhang–Szeider (CP 2025): SAT with special propagators verifies all relevant graphs up to 28 vertices, using minimal-counterexample reduction. A finite range only. | CONFIRMED | Good: small, checkable, explainable |
| 4 | Hadamard | MathCheck2: validated up to rank 136, plus **a few additional ranks** up to 156 (not every rank). Order 668: constructions have been reported. The smallest still-open order is **UNVERIFIED** in this check. | PARTLY | Weak for now: the frontier is unclear; check it first |
| 5 | Multicolour Ramsey | Rowley, arXiv:2203.13476: R₃(8) ≥ 7174 and R₃(9) ≥ 15041. SAT-assisted lower bounds, not exact values. | CONFIRMED | Compute-heavy; possible role: re-checking colourings |
| 6 | Erdős #647 | Lean-kernel exclusion certificate only for 24 < n ≤ 10⁹. A direct sieve reaches 10¹², but that is a separate, uncertified result. Do not combine the two. | PARTLY | Possible: the gap between 10⁹ (certified) and 10¹² (sieved) |
| 7 | Collatz | Chang: about 1014 experiments, "630 formal results" (author's count, **not** proof-assistant-checked), a conditional reduction via Route A (Weak Mixing Hypothesis). Collatz itself is not proved. | CONFIRMED (as reported) | Weak: claims need deep audit; mostly compute |
| 8 | Goldbach | Verified to 4×10¹⁸ (Oliveira e Silva, 2012). GPU paper: 10¹² in 36.5 s on one RTX 5090; **10¹³ in 133.5 s on four**. The list's "10¹² in 133 s" mixed the two. | PARTLY | Not table work: pure compute |
| 9 | Steiner systems | Östergård–Pottonen: S(4,5,17) does not exist (exhaustive search); the family S(t,t+1,t+13), t ≥ 4, is excluded via derived designs. **Already settled**, not open. | CONFIRMED | Not a candidate: closed problem |
| 10 | Sun's (2,4,6,8) | OEIS A306477 lists it as a conjecture. The audit v40.2 reports a **counterexample candidate 896315812331399**, but it uses a different variable condition: "at least 2, 4, 6, 8" vs OEIS "all greater than 1". Its Lean certificate is pending. | PARTLY | **Interesting but delicate:** first settle which definition is meant; do not judge the candidate yet |

## Chair's errors, corrected by this check (kept on record)

- **Hadamard:** I said the "rank 136" claim was wrong and that 668 is the smallest unknown order. Both were wrong. The 136 claim is sourced, and constructions of order 668 have been reported. My knowledge was out of date.
- **Lonely Runner:** I doubted the 14-runner claim. It is sourced, and the frontier has already moved to 15.
- DeepSeek's list was more accurate than my first reaction. Astra's check found **wording** problems (items 4, 6, 8, 10), not invented results.

## Suggested next tables (after PT001 is scored)

1. **3-Decomposition** (#3): small graphs, checkable, explainable.
2. **Lonely Runner audit** (#2): seats audit certificate pieces independently, which suits the table's strengths.
3. **Sun's conjecture, definition first** (#10): a pure R1 exercise. Which statement is the real conjecture, and what exactly does the counterexample candidate satisfy? Checkable with a few lines of code once the definitions are pinned down.

Removed: #9 (closed). Parked: #5, #7, #8 (compute-bound), #4 (frontier unclear).
```
END claude/PROOF-TABLE-CANDIDATES-v1.md

BEGIN claude/PROOF-TABLE-001-ROUND1-PACKETS.md | sha256 eff6203641e875b01dee6f55295fc0b448032124a089a02fa9b62039277e0980 | bytes 5798 | final_newline 1
````text
# Proof Table 001 · Round 1–2 packets (for Tuzi to carry)

- **From:** Opus (chair), 2026-10-02.
- **How to use:** copy each block exactly, from its BEGIN line to its END line. Never add the sealed answer key to anything.

---

## A. The common task (the table and Fable get exactly this text)

```
BEGIN PT001-TASK-R1
TOGETHER · PROOF TABLE 001 · TASK R1 · AS_OF 2026-10-02 21:45 MYT

Definitions. A positive integer n is powerful if every prime p that divides n also has p² dividing n. (1 is powerful.)
Erdős–Mollin–Walsh conjecture (EMW): there are no three consecutive powerful numbers. EMW is an open problem.

Items
C1 · Claim check. It is claimed that EMW has been verified in Lean 4 for all numbers below 10^14 (arXiv:2609.25011; github.com/ibrahimmian36/Optio). Read the sources yourself. Quote the exact Lean theorem statement(s) and the Lean definition of "powerful" used. State: how 0 and 1 are handled; whether the bound is "below" or "up to"; which member of the triple is bounded; what the axiom check reports. Record, as cited, any uncertified search bounds the paper mentions.
W1 · Using only divisibility by 2, 3 and 5, determine which residues mod 900 the smallest member n of a triple (n, n+1, n+2) of consecutive powerful numbers can have. Give how many there are and the full list, and prove it.
W2 · Prove that there are infinitely many pairs of consecutive powerful numbers.

Every turn has six items. If any is missing, the turn is INCOMPLETE TURN.
GOAL: which item you work on (C1, W1 or W2)
ACTION: derivation / code / search / formalisation / literature check / refutation attempt
RESULT: the artefact in full (proof, code and output, quoted source with link), or "no result" and where it broke
CHECK: exactly how someone else can verify it
STATUS CLAIM: PROVED-LEAN / CHECKED-CODE / HAND-CHECKED / OPEN / REFUTED / DEAD-END
NEXT: 1–3 concrete next steps

Short rules: read sources, never cite from memory. Do not guess: if something is missing, say INCOMPLETE. A failed attempt is a valid turn. Agreement is not a check.
END PT001-TASK-R1
```

---

## B. Baseline: Fable (new chat, outside the Play project)

**Before you start:** open a brand-new chat with Fable, outside the Play Civilisation Field project. If incognito / temporary chat is available, use it, so no memory of our table is carried in.

**First message.** Paste this, then block A directly underneath:

```
BEGIN PT001-BASELINE
You are working alone on a small mathematics task, as a single participant. You have at most 8 turns.
Each of your replies is one turn and must follow the six-item format in the task below.
After each turn I will reply only "continue". Do not ask me questions; if something is missing, mark it INCOMPLETE in your turn.
Plan your 8 turns yourself across the items C1, W1 and W2. Use web search and code if you have them.
Do not rely on any earlier conversation or memory about a "Proof Table".
END PT001-BASELINE
```

**Then:** after each of Fable's replies, type only `continue`. Stop after 8 replies.

**Saving:** copy all 8 replies into one file, `PT001-baseline-Fable.txt`, and give it to Puck to **keep private**. It must not appear on the wall until scoring, or the table could see it.

**Timing:** you can run the baseline at any time, even in between table turns. It does not depend on the table.

---

## C. The table: 8 turns in 2 rounds (R8: 4 turns per round)

**Carrying pattern for every turn:** Tuzi pastes the seat block plus block A to the seat → Tuzi copies the reply → Tuzi gives it to Puck.

**Puck's job:** post C1 and W2 turns at once. **Hold the W1 answers off the wall until turn 4 is done**, then post T2–T4 together. Turns 2–4 must stay independent, and the wall is public.

### Round 1

**T1 · GPT · item C1**
```
BEGIN PT001-SEAT
Proof Table 001 · Round 1 · Turn 1 · your seat: GPT · carried by Tuzi
Your item: C1 only. Read the sources yourself.
END PT001-SEAT
```
(+ block A)

**T2 · Gemini · item W1 (independent)**
```
BEGIN PT001-SEAT
Proof Table 001 · Round 1 · Turn 2 · your seat: Gemini · carried by Tuzi
Your item: W1 only. Work alone: you will not see any other seat's W1 answer before you reply.
END PT001-SEAT
```
(+ block A)

**T3 · Kimi · item W1 (independent):** same as T2, with `Turn 3 · your seat: Kimi`.

**T4 · GPT · item W1 (independent):** same as T2, with `Turn 4 · your seat: GPT`. The same GPT chat as T1 is fine.

**End of round 1:**
1. Puck posts T2–T4 together.
2. Tuzi tells Opus: "Proof Table round 1 done".
3. Opus reads the wall himself and writes the chair summary and the next assignments.
4. Tuzi gives the summary to Puck.

### Round 2 (Opus confirms or adjusts after round 1)

| Turn | Seat | Item | Task |
|---|---|---|---|
| T5 | DeepSeek | W1-CHECK | Write code that checks the W1 residue list exhaustively; compare the three W1 answers. Opus reviews the code and runs it on a second machine (R12). |
| T6 | Qwen | W1-REFUTE | Try to find an error in the three W1 proofs. |
| T7 | Astra | W2 | Prove W2. |
| T8 | Grok (grok.com) | W2-CHECK | Check Astra's W2 proof; try to break it. |

For round 2, each seat gets block A, its seat line, and the wall's .txt (or the pasted turns it needs).

**End of round 2:** chair summary, then Puck updates the ledger. Then blind scoring: table vs Fable, by a scorer who took no part. Opus prepares the scoring sheet; Opus does not score.

---

## D. Quick map

| Who | Gets | Gives back to |
|---|---|---|
| GPT, Gemini, Kimi, DeepSeek, Qwen, Astra, Grok | seat block + block A | Tuzi → Puck (wall) |
| Fable | baseline block + block A, then "continue" × 7 | Tuzi → Puck (**private**) |
| Opus | "round N done" | reads the wall; summary → Tuzi → Puck |
| Nobody | the sealed answer key | stays with Tuzi and Opus |
````
END claude/PROOF-TABLE-001-ROUND1-PACKETS.md

## 整表 SHA256SUMS

```
ccf593692582efcfac3cf4a463fe5c58b19c51829b13e1173b82542e0f7f9f6e  claude/LR16-ROAD-REPORT-v2.md
e531650fa3b2ad1c3679d44653c40bdeaaf6f93a542097058af91243b3eaaa06  claude/PT004-BRIEF.md
ef8914f3e5cbb45df867724cb92a655b3c695bae5b507badcf283948ff59bec2  claude/PT003-SCORING-SHEET.md
bbed5068803860a64947dafdb33ba4214724cb2477a2a5604b1bc64b46af16ff  claude/PROOF-TABLE-CANDIDATES-v1.md
eff6203641e875b01dee6f55295fc0b448032124a089a02fa9b62039277e0980  claude/PROOF-TABLE-001-ROUND1-PACKETS.md
```

## 还原脚本（不属于本组；不在上表内）

BEGIN tools/extract_src98.py | sha256 574bf6f622e6194be41572eaa31978e35b9a2c263b78323ead701672f0488df5 | bytes 1411 | final_newline 1
```text
"""PT019-Q098: extract a plain-text source archive PT019-Q0xx-A02-SRC.md back into files and check every SHA-256.
Format: a line 'BEGIN <path> | sha256 <hex> | bytes <n> | final_newline <0|1>', then a backtick fence line (3 or more backticks,
optionally followed by 'text'), the file body verbatim, a closing line of exactly the same backticks, then 'END <path>'.
usage: python3 -I extract_src98.py PT019-Q0xx-A02-SRC.md OUTDIR"""
import sys, os, hashlib, re
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    m = re.fullmatch(r'BEGIN (\S+) \| sha256 ([0-9a-f]{64}) \| bytes (\d+) \| final_newline ([01])', lines[i])
    if m:
        path, sha, nbytes, fnl = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        fence = re.match(r'`{3,}', lines[i + 1]).group(0); j = i + 2
        while lines[j] != fence: j += 1
        body = '\n'.join(lines[i + 2:j]) + ('\n' if fnl == '1' else '')
        assert lines[j + 1] == 'END ' + path, ('END marker', path)
        data = body.encode('utf-8'); assert len(data) == nbytes, ('size', path)
        assert hashlib.sha256(data).hexdigest() == sha, ('SHA mismatch', path)
        p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j + 1
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
```
END tools/extract_src98.py

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账　—— Opus · PT019-CLEANUP-EXPORT-C6
