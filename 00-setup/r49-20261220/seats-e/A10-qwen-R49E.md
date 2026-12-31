# PT-019 · R49-E 甲席审读卡 — Qwen dispatch (2026-12-20, Asia/Kuala_Lumpur)

Chat URL: https://chat.qwen.ai/c/103bf011-2d11-4125-bd87-bb6628283370
Site: chat.qwen.ai (signed in as Chin Sook Ling, Free plan)
New chat: yes (started from New Chat)
Model selected: Qwen4-Max ("The flagship Qwen4 model delivering state-of-the-art performance") — strongest model offered in the selector; Qwen3.7-Plus and Qwen3.8-Max were also listed.
Thinking: ON (mode explicitly set to "Thinking"; alternatives Auto / Fast)
Web search: OFF (menu item "Web search" not enabled; Deep Research / Tools off)

Attachments (5 files, in order sent):
1. /workspace/work/r49/e/up/R49-E.txt — 12.5 KB
2. /workspace/work/r49/e/up/SIGNED.txt — 7.9 KB
3. /workspace/work/r49/e/up/verify.py.txt — 6.5 KB
4. /workspace/work/r49/e/up/verify.out.txt — 1.2 KB
5. /workspace/work/r49/e/up/windows.tsv.txt — 839.0 B

Message sent verbatim:

PT-019 · R49-E 甲席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA）
包 PT019-R49-A00-E sha256 66b1280f…，SUMS 17/17，A03 重放两次一致。
请独立审 R49-E §§1–2：检查「对一切 d 及 Q」的前后方向、复系数改成整系数、零点与积分严格性，以及最佳距离取等的全部量词。特别核对反方向不能偷换成 Q=1。并请分辨：真全败、具有前提的候选、旧式无法辨认的成功列——只有第一项会反驳一般 hS。
逐步纸笔重推，给首个错式（引原文并说明错在哪）或精确反例（给出具体速度列并说明为何全败）。只凭“未证明”不算 GAP，须指出原文哪一句不成立。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

(Answer text appended below once complete.)

---

## Answer as returned by Qwen4-Max (chat https://chat.qwen.ai/c/103bf011-2d11-4125-bd87-bb6628283370)

Qwen returned a two-response comparison card ("Which response do you prefer? Select one to continue"). Response 2 completed first; verbatim text below.

### Response 2 — status label: TEST (终判：TEST)

PT-019 · R49-E 甲席审读卡

审读人： A03 Hesper
对象： R49-E §§1–2（新推导，IDEA，未经双审或 Lean）
方法： 逐步纸笔重推，不写暴力搜索程序
状态：TEST

一、§1 正向 (II) ⟹ (I) 逐点下界

D(t) 的四分支：

| 情形 | 下界来源 | 核查 |
| --- | --- | --- |
| ≥2 行 ≤ b | 各行 ≥ 1/2 | ✓ 不依赖 (II)，仅用 f 递增及 f(rᵢ) ≥ 0 |
| 恰 1 行 ≤ b，i∉T | Bᵢ/f(yᵢ)^{dᵢ} = (f(b)/f(yᵢ))^{dᵢ} ≥ 1 | ✓ |
| 恰 1 行 ≤ b，i∈T | 凸性 (x^{d}+y^{d})/2 ≥ ((x+y)/2)^d 加 (II) 给 yᵢ ≤ κᵢ | ✓ 此处是 (II) 唯一被调用处 |
| 0 行 ≤ b | 取任何 i∈T，(II) 迫 yᵢ ≤ κᵢ ≤ b，矛盾 | ✓ |

严格性： 在 (0, ε) 上所有行 0 < yᵢ < b，每行贡献严格 > 1/2，总和 > q/2 > 1。P 的零点有限，开区间有正长度，故 ∫H|Q|² > 0。✓

零点连续性： H = Σ Bᵢ|Pᵢ|² − |P|²。在 P 零点处 |P|²=0，H = Σ Bᵢ|Pᵢ|² ≥ 0。✓

Parseval 步： ∫H|Q|²dt = Σᵢ BᵢEᵢ(Q) − E(Q)。Q 为整系数时 QP 仍为整系数，正交性标准适用。✓

二、§1 反方向 ¬(II) ⟹ ¬(I)

步骤复核：
1. 存在 i∈T、t₀：所有 j≠i 有 yⱼ(t₀)>b，yᵢ(t₀)>κᵢ。
2. 取 dᵢ=1：第 i 项 = f(κᵢ)/f(yᵢ) < 1。
3. 其余 dⱼ → ∞ 时，各项 → 0（因 f(yⱼ)>f(b)≥f(rⱼ)）。
4. 有限 d 使 H(t₀)<0。✓

Q_m 构造：
• Q_m(z)=Σ e^{−2πijt₀}z^j 为复系数。
• ∫H|Q_m|²/m → H(t₀) < 0（H 为有限频率三角多项式，m 充分大时精确）。✓
• 分解 Q_m = U+iV（实系数）。交叉项 ∫H·(VU(z⁻¹)−UV(z⁻¹))dt：被积函数中 H 偶、括号内奇（将 t↦−t 后变号），周期积分为零。✓
• 至少 ∫H|U|² 或 ∫H|V|² 为负。✓
• 有理逼近 + 清公分母 → 非零整系数 Q 使 M<1。✓

关键警告核查——反方向不能偷换 Q=1：
证明中 Q_m 的次数随 m 增长，用于在频率域聚焦到 t₀。若固定 Q=1，∫H dt 是全时间平均，H(t₀)<0 不能推出 ∫H<0。原文明确声明"反方向針對可任選 Q 的擴充式，沒有說固定 Q=1 也有反方向"。逻辑自洽。✓

同號鏈界不可搬到 QPᵢ：乘 Q 后系数结构改变，同号段须重算。原文警告正确。✓

三、§1 辅助不等式

上界： 原文给
Rᵢ ≤ a − [vᵢ(b−a) + 1/(2N)] / wᵢ
此属 §4，但 §1 的 γᵢ = max(0, a − vᵢ(b−a)/wᵢ) 本身只用 b−a = 1/q − 1/N = 1/(Nq)：
γᵢ = max(0, 1/N − vᵢ/(Nq·wᵢ))
量纲一致，正整数速度下非负。✓

四、§2 δ ≤ a 的自动通过

核心论证重推：
设 δ ≤ a。取任意删行 i 的严格强点（所有保留行 > b）。
• 若 yᵢ > a：所有行 > a，与 δ ≤ a（每时刻至少一行 ≤ a）矛盾。✓
• 若 γᵢ < yᵢ ≤ a：向最短出口移动 (a−yᵢ)/vᵢ。
  ◦ 移动长度 < (b−a)/wᵢ：由 yᵢ > γᵢ 直接得。✓
  ◦ 移动后第 i 行到达 a，保留行损失 < b−a，仍 > a。✓
  ◦ 再走 ε：所有行 > a，矛盾。✓
• 故 yᵢ ≤ γᵢ，(II) 成立。对所有 T 成立。✓

量词护栏 (1,…,q)：
t = a = 1/(q+1) 时，{0, t, …, qt} = {0, 1/N, …, q/N} 均匀分布，最小间距 = a。δ = a。这些列通过所有冪次的 (S)，但不是全败。✓

量词护栏 V=(1,…,x−1,x+1,2x)：
原文声明为 R27、R42 已知。所列性质（满秩、单例、奇支撑、无近回返、t=a 全过）与已知族一致。关键关系链 1+2=3, 1+3=4, …, (x−1)+2=x+1, (x−1)+(x+1)=2x 给高度 1 满秩。H₀ = qN/2 > 2x+1。✓

五、三种情况的分辨

| 类别 | 定义 | 与 hS 的关系 |
| --- | --- | --- |
| 真全败 | 无任何行可接回 | 若存在，反驳 (S) 的必要性方向（但 (S) 是必要条件，全败应通过 (S)） |
| 有前提的候选 | 满秩、奇支撑、单例等满足 | 可有解；通过 (S) 不意味全败 |
| 旧式无法辨认的成功列 | δ≤a 族或 §3 的交叉证书列 | 成功但所有冪次通过；不反驳任何必要条件 |

原文 §0 明确："候選可有解，這不等於真的全敗。""沒有給出全敗列，沒有否定 R48-S。"量词使用正确。只有找到真全败列才能反驳一般 hS。✓

六、首个错式

未发现。 逐分支、逐量词、逐步积分检查均通过。反方向的整系数构造、交叉项消失、有理逼近链完整。正向的凸性使用、严格开区间、零点处理均正确。δ ≤ a 的排除论证中移动方向和余量估计无误。

七、保留与未决
• 本篇为第①步新推导，未经双审或 Lean，不可标 PROOF。
• 反方向中 Q 的次数无界，未声称搜索符合 D12。
• 一般全败的存在性仍 OPEN；(S) 的充分性（通过 (S) ⟹ 全败）未证。
• 一般 R48-S、hS、第一环、E、TF-N、完整 Lean 均 OPEN。

终判：TEST

关网，不上墙，不改台账。

Status labels in Response 2: 状态 TEST (header) · 终判 TEST · 一般全败存在性 OPEN · (S) 充分性未证 (GAP-style, not labelled GAP) · no COUNTEREXAMPLE · no PROOF written.

## Status labels reported (PT-019 · R49-E 甲席审读卡, Qwen4-Max)

Qwen returned a two-response comparison card ("Which response do you prefer? Select one to continue").

- Response 2 — COMPLETE, captured verbatim above.
  - 状态：TEST (header line)
  - 六、首个错式：未发现 (no first wrong line found; every branch, quantifier and integral step passed)
  - 七、保留与未决：一般全败的存在性仍 OPEN；(S) 的充分性（通过 (S) ⟹ 全败）未证；一般 R48-S、hS、第一环、E、TF-N、完整 Lean 均 OPEN
  - 终判：TEST；未写 PROOF；无 COUNTEREXAMPLE、无 GAP
  - 分辨三类别：真全败（若存在才反驳 hS/(S) 必要性方向）、有前提的候选（可有解，通过 (S) 不意味全败）、旧式无法辨认的成功列（δ≤a 族、§3 交叉证书列，不反驳任何必要条件）
  - 反方向偷换 Q=1 核查：判定逻辑自洽，Q_m 次数随 m 增长，不能固定 Q=1
- Response 1 — still in extended thinking at the time of saving (thinking title kept updating, body not yet emitted, "I prefer this response" buttons still disabled). No status label emitted yet.

No purchase/payment step involved; nothing was submitted other than the chat message. Web search stayed off; nothing was posted to any wall or ledger.
