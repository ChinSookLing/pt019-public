# PT019-T5-R2-Kimi ｜ T5.4 投影引理与最后两步引理 ｜ Kimi（A04）答复

- Chat URL: https://www.kimi.ai/chat/1a2a1324-5592-8dee-8000-09cec814d155
- Chat title: 投影引理审阅
- Model: K3.1 Pro, Thinking effort High, web search OFF (no web-search tool/plugin enabled)
- Attachments in chat: PT019-T5-A00-PLAN.md (16.43 KB), PT019-Q288-A00.md (22.1 KB), PT019_TFN_F_v02.py (5.43 KB)
- Reply captured 2026-12-23 (Asia/Singapore) via the message's own Copy control (Markdown with LaTeX); no regenerate, no loop.
- Full rendered page also saved as PDF: /workspace/web/downloads/PT019-T5-R2-Kimi-A04-reply-295d2c19.pdf
- Note: through the end of section (b) plus the first line of (c) the text below is the Copy-control Markdown verbatim (LaTeX intact). The closing part of (c) and (d) is recorded from the rendered page text, where formulas show as plain text instead of \( \) markup.

## Kimi 答复（逐字）

## T5.4 席审结论（TEST）

以下均按任意相异行数 \(p\ge2\)、\(n=p+1\)、\(\theta=1/n\) 审读；只判断两条条件引理及其与反例、F-v0.2 的关系，不由此推出 F-v0.2 的全域覆盖。

### (a) 投影引理：PASS

固定起点 \(z\) 和省略行 \(c\)，记原路径为 \(y_i\)、旁路为 \(x_i\)。每个 \(R_v\) 都是单调不减函数，且 \(R_v(u)\ge u\)，因此归纳得到

\[
x_{i+1}
=\max_{v\ne c}R_v(x_i)
\le \max_{v\ne c}R_v(y_i)
\le \max_{v\in U}R_v(y_i)
=y_{i+1}.
\]

这里 \(R_v\) 的单调性与两个 max 的包含关系次序正确，没有交换或反向使用。

设旁路在 \(x_h\) 以 \(t=R_c(L)\le R\) 接回成功。对 \(v\ne c\)，记旁路所用闭区间为

\[
I_v=\left[\frac{k_v+\theta}{v},\frac{k_v+1-\theta}{v}\right],
\qquad k_v=\lfloor vx_h\rfloor ,
\]

则 \(t\in I_v\)，且 \(t\) 对全列安全。

- **若 \(t\ge z\)**：因为 \(t\) 是全列安全点，从任何不超过 \(t\) 的位置作单行向右修正都不会越过 \(t\)。故
  \[
  x_h\le y_h\le t.
  \]
  又 \(t\in I_v\)，所以
  \[
  k_v\le vx_h\le vy_h\le vt\le k_v+1-\theta<k_v+1,
  \]
  从而原路径在 \(y_h\) 对所有 \(v\ne c\) 使用完全相同的圈号、相同的 \(L,R\)。同一个 \(t=R_c(L)\le R\) 因而也是原 D 的成功格；若原 D 更早命中，结论更强。

- **若 \(t<z\)**：旁路单调推进给出 \(t<z\le x_h\)。于是
  \[
  k_v+\theta\le vt<vz\le vx_h<k_v+1,
  \]
  所以原 D 在首格 \(z\) 已经与旁路在 \(x_h\) 使用相同的其他行圈号，可立即以同一个 \(c,t\) 接回。

闭区间端点也一致：\(L=R\) 合法，\(t=R\) 合法；由于 \(\theta>0\)，上述右端仍严格小于下一整圈，不妨碍圈号相等。

### (b) 最后两步引理：PASS，但原稿有一处理由应补明

取原 D 在同一起点的最早命中步 \(h\le p-2\)，末行为 \(c\)，全列安全时间为 \(t\)。

若 \(t<z\)，与 (a) 的第二情形同理，省略 \(c\) 的旁路在第零步即可复用原命中格的其他行圈号并接回。

以下设 \(t\ge z\)，则 \(y_h\le t\)。每次严格推进任选一条达到 max 的驱动行：

1. **前 \(h\) 步未选过 \(c\)**：省略 \(c\) 不改变这段路径，旁路在第 \(h\) 步直接复用原命中格。
2. **前 \(h\) 步已选过 \(c\)**：把原更新数学上延长至 \(y_{h+1}\)。若此时全列安全，则在第 \(h+1\) 步完成；否则只剩 \(c\) 可能不安全，再走一步仅由 \(c\) 驱动，在第 \(h+2\) 步全列安全。

第 2 种情形中，原稿“同圈，故从 \(y_{h+1}\) 到 \(t\) 全部安全”这句话单看并不充分：**同圈本身不保证安全**。不过用更新定义即可补齐。对 \(v\ne c\)，沿用原命中格的 \(k_v\)，令

\[
a_v=\frac{k_v+\theta}{v},\qquad b_v=\frac{k_v+1-\theta}{v}.
\]

原命中给出 \(t\le b_v\)，而共同推进及不越过 \(t\) 给出

\[
a_v\le R_v(y_h)\le y_{h+1}\le t\le b_v.
\]

因此其他行在整个 \([y_{h+1},t]\) 上确实安全；若再走一步，仍有
\(y_{h+1}\le y_{h+2}\le t\)，故这些行不会失效。
步数与行数计数也成立：前 \(h+1\le p-1\) 次推进至多使用 \(p-1\) 条不同驱动行，额外一步只可能再用 \(c\)，所以至少有一行 \(e\) 从未驱动。省略 \(e\) 后整段路径不变；到达全列安全点时，留下原行 \(c\) 必可接回。最终旁路至多用 \(h+2\le p\) 步，端点 \(h=p-2\) 正好取等。

### (c) F-v0.2 下仍成立：PASS，须限定为“原 D 的条件引理”

F-v0.2 中 `cells` 所实现的原 D 未改：仍使用原来的三组起点、\(h=0,\ldots,p\)、相同的 \(R_v\) 更新及逐行留末接回；只有原 D 全部耗尽后才调用 D′。因此两条引理对每一次原 D 调用继续成立。

`s` 的传递规则也未改：仍是下一层以 \(s=g_dr\) 接收上一层实际交出的原尺度时间。但要区分两点：

- D′ 不修改**同层原 D** 的起点、步数或传入的 \(s\)。
- 若 D′ 修好了某个中间前綴，后续层实际收到的 s 可以与 F-v0.1 不同；这是前綴结果改变，不是传递公式改变。两条引理仍对该次实际收到的 s 成立。

两条引理没有覆盖 D′ 的新起点和一次共同推进，也不构成 D′ 或 F-v0.2 的全域成功证明。

### (d) 九人反例与两条引理相容：PASS

九人例中 p= 8 。两条引理的逆否方向分别是：

- 由 (a)：任何省行旁路若有证书，原 D 必在相应步数内命中；所以“原 D 全失手”本身就蕴含“所有旁路无证书”。
- 由 (b)：若所有旁路无证书，原 D 仍可能在最后两步命中；对本例只可能是在 h= p− 1= 7 或 h= p= 8。

实际原 D 连第 7,8 步也全失手，与 (b) 不矛盾；(b) 只排除 h≤ 6 的原 D 命中。所报延长原推进后最早在 h= 25 命中，也在原限额之外，同样相容。

因此，1,080 条旁路无证书且原 D 全失手，恰好否定的是存在性命题 H，而不是这两条条件蕴含式。

逐项总判：(a) PASS；(b) PASS（补明 a_v ≤ R_v(y_h) ≤ y_(h+1) ≤ t ≤ b_v）；(c) PASS（仅限原 D，D′ 可改变后续实际 s）；(d) PASS。以上均记 TEST，PROOF 由 A00 裁定。

## 逐条结论（供台账）

- (a) 投影引理：**PASS** — 单调性与 max 包含次序正确、圈号固定、闭区间端点取等无碍。
- (b) 最后两步引理：**PASS**，但原稿一处理由应补明（“同圈”不保证安全，应补 a_v ≤ R_v(y_h) ≤ y_(h+1) ≤ t ≤ b_v）。
- (c) F-v0.2 下：**PASS**，须限定为“原 D 的条件引理”；D′ 不改同层原 D 的起点/步数/传入 s，但可改变后续层实际收到的 s；两条引理不构成 D′ 或 F-v0.2 的全域成功证明。
- (d) 九人反例：**PASS（相容）** — 1,080 条旁路无证书且原 D 全失手只否定存在性命题 H，不否定两条条件蕴含式。
- 总体：结果记 TEST；PROOF 由 A00 裁定。
