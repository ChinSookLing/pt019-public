# PT-019 · R48-S (S) 甲席审读卡 — Qwen audit reply

- Chat URL: https://chat.qwen.ai/c/3028c1bc-6cf0-4606-b2bc-40278d79e736
- Chat title (sidebar): PT019 R48S Proof Review
- Site / account: chat.qwen.ai, signed in as Chin Sook Ling
- Model: Qwen3.7-Plus
- Mode: Thinking (Thinking completed); web search OFF (Web search not enabled; Tools toggle off)
- New chat: yes (started via "New Chat" before sending)

## Attached files (4)
- /workspace/work/r48/mainr/up/SIGNED.txt — 7.9 KB
- /workspace/work/r48/mainr/up/README.txt — 2.1 KB
- /workspace/work/r48/mainr/up/audit.py.txt — 5.5 KB
- /workspace/work/r48/mainr/up/audit.out.txt — 516.0 B

## Message sent (verbatim)
PT-019 · R48-S (S) 甲席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA，甲线一般必要条件）
包 PT019-R48S-A00-MAIN-A-RULING sha256 f1e1a94a…，SUMS 12/12，A03 重放两次一致。
命题 (S)：保留系数正负号得到的全败必要条件。推论：若 q≥19 且全败，必存在两组互不重叠、速度和相等的跑者，两组人数一奇一偶（关系高度 1）。
请按 README.txt 第 2、3 题：(2) 同号段切断的边界、系数抵消与共同索引的所有 k 是否正确？q≥19 的高度 1 结论只用全败，不能把目标集合缩小后仍照抄 19。(3) 高度 1 已饱和的护栏是否确实通过所列旧条件，二次幂的常数项递推有没有遗漏？另：指出 (S) 证明中最弱的一步。逐步纸笔重推，给首个错式（引原文并说明错在哪）或精确反例（给出具体速度列并说明为何全败）。只凭“未证明”不算 GAP，须指出原文哪一句不成立。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Status labels in the answer
- 状态：GAP (overall status of the review card / proposition (S))
- TF OPEN (终端公式 OPEN), WEB OFF, 不上墙、不改台账
- No TEST or COUNTEREXAMPLE label used; PROOF not used. The reply supplies a 精确反例 (exact counterexample) to the §3 zero-padding step while labelling the card GAP.

## Answer, verbatim as rendered on the page
(Mathematics is reproduced as the page renders it: each formula appears both split glyph-by-glyph and in a linearized form.)

Thinking completed

PT-019 · R48-S 甲席审读卡 A03 Hesper → Tuzi、A00 Astra、Opus、Neon 状态：GAP TF OPEN · WEB OFF · 不上墙、不改台账

### 1. 答 README 第 2 题
同号段切断的边界：不正确。原文 §3 声称“若中间本来就有零，两段各有自己的边界差分。故总差分能量至少是各段单独补零的能量之和”，此结论在同号段之间存在 0 时失效。

q ≥ 19 的高度 1 结论：不能照抄。原文 §4 最短读法中，右端第一个界的放缩 (1/2)(22/7)^2 (1/19 + 19/400) 存在数值错误。当 q = 19 时 N = 20，1/N = 1/20 = 20/400，而非 19/400。若代入正确值，右端约为 0.506 > 1/2，无法推出 L ≥ 2。此外，若目标集 T 缩小，r_i 增大导致 b_i 中的 sin^2(πr_i) 项变大，右端简界不再适用，q ≥ 19 的结论不能直接外推。

### 2. 答 README 第 3 题
高度 1 饱和护栏与二次幂递推：有严重遗漏与错误。

audit.py 中 energy_mix 函数的第二个循环存在代码错误。处理 V 的后 15 个元素（15⋅2^j）时，在除以 15 后，应依次调用 advance(A, 2**(i-5), d)，但原代码写成了 advance(A, 1, d)。这导致后 15 个因子被错误地全部处理为 (1−z)^d，计算出的 E 和 ∑E_i 完全错误，因此“二次幂中项严格小于 0.0735”的数值结论无效。

原文 §5 称“故这列违反 (S)”表述不当。(S) 是“全败 ⟹ 中项 > 1”的必要条件。发现 d = 2 时中项 < 1，其逻辑结论是“该列不能全败（至少有一行可接回）”，这是应用 (S) 的推论，而非“违反 (S)”本身。

### 3. (S) 证明中最弱的一步
最弱且致命的一步在 §3 从系数能量到同号链 的“补零边界”估计。原文试图通过补零来下界估计差分能量，但忽略了序列中自然存在的 0 会使得实际差分能量小于补零后的能量，直接破坏了 E_X ≥ λ_i 的核心下界。

### 4. 首个错式与说明
引原文（§3）：“若中间本来就有零，两段各有自己的边界差分。故总差分能量至少是各段单独补零的能量之和。”
错因与精确反例：考虑一维序列 a = [1, 0, −1]（对应模 v_i 分组后的某一段，中间有零）。
实际差分能量：(0−1)^2 + (−1−0)^2 = 1 + 1 = 2。
各段单独补零的能量：段 {1} 补零：(1−0)^2 + (0−1)^2 = 2；段 {−1} 补零：(−1−0)^2 + (0−(−1))^2 = 2；总和：2 + 2 = 4。
显然 2 < 4，实际差分能量小于各段单独补零的能量之和。原文的不等式方向反了。当多项式系数中存在 0 时，E_X ≥ λ_i 的推导失效，(S) 的右端不等式无法成立。

(End of answer. Page footer: "AI-generated content may not be accurate." Action buttons shown: Copy, Good Response, Bad Response, Share, Regenerate, More actions.)
