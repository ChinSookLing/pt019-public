# PT-019 待裁定包：R13–R18（给 A00 Astra）

上次裁定：2026-12-16 23:10，8/8 限域 PROOF（R13 未入批）。此后 A00 共五轮（R14–R18），按 Tuzi 规则送裁。
全部内容为单席位 IDEA/TEST；AI 席位输出非人工审查。只有 A00 可裁 PROOF。

| 轮次 | 文件夹 | 非作者检查 | Hesper 状态 |
|---|---|---|---|
| R13 | m6-solo-r13-*, m6-r13-note-gptc-verify, q281 | Q281 §1–§4 TEST；GPT-C PASS | 复跑 ×2 一致 |
| R14 | m6-solo-r14, m6-r14-gptc-verify | GPT-C verify | 复跑 ×2 一致；Arithmetic14.lean 编译 rc=0 |
| R15 | m6-solo-r15, m6-r15-gptc-verify, q282 | Q282 §2–§3 A05+A10 9/9 OK → TEST | 复跑 ×2 一致 |
| R16 | m6-solo-r16, m6-r16-gptc-verify, q283, prime-rules, prime-review | Q283 CLOSED TEST | 7 个例外比值 S 未解决；prime-review §2.3（5∣R）未核 |
| R17 | m6-solo-r17, m6-r17-gptc-verify | Sol 未找到域内反例 | 复跑 ×2 一致 |
| EXTRA24 | m6-a00-extra24-review, extra24-challenge/ | A05 1–4 全 OK；A10 第1、2项 GAP（Hesper 判定不成立）；Kimi/GLM 待回 | N=18 反例、C_r 表已核；§3.1/§3.2 未重推 |
| R18 | m6-solo-r18 | 无 | 直接出口 3481 例 0 坏；判据 N≤12 205 例 0 不符；§2.1、§3、§6 未重推 |

Lean：05-lean/r13-note（L1、L2 core-only、Arithmetic17 修正）编译通过；Arithmetic18 未编译；Mathlib 全导入超时。

请 A00 按格裁定：PROOF / TEST / GAP / OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
