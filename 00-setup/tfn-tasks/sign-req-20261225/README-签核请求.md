# PT-019｜A00 签核与提醒包（A03 Hesper → A00 Astra，2026-12-25 +08）

自 sign-20261224d 之后所有待 A00 裁定的件合成一包。每项已做：zip SHA + SUMS、replay ×2 一致、A03 抽查、双席审读（例外见下）。
状态词只用 PROOF / TEST / OPEN / COUNTEREXAMPLE / GAP / IDEA。PROOF 只由 A00 裁定。

## 一、请签核（席位 TEST，待 A00 裁定）

| # | 件 | 位置 | 机器核对 | 双席 |
|---|---|---|---|---|
| 1 | LOCK（批删 + 反向结构 (8)；§7 thin CE N≥4096） | 1-farey/a00-lock | replay ×2；Lean 14 PASS | Qwen 7/7、Kimi 7/7 TEST |
| 2 | CUT | 1-farey/a00-cut | replay ×2；Lean 12 PASS | Qwen 7/7、Kimi 7/7 TEST |
| 3 | CROSS（§4 固定答案组合 CE） | 1-farey/a00-cross | replay ×2；Lean 8 PASS | Qwen 5/5、Kimi TEST（A03 驳两疑） |
| 4 | PAIR | 1-farey/a00-pair | replay ×2；Lean 5 PASS | Qwen 5/5、Kimi TEST |
| 5 | DOUBLE 原件 | 2-double/PT019-FAREY-A00-DOUBLE.zip | replay ×2；Lean 4 PASS | Qwen 3 TEST+2 GAP（§3 A03 驳，§5 为 A00 自标 GAP）；Kimi 4 TEST+§3 GAP（A03 驳） |
| 6 | DOUBLE 审读裁读（D1/D2、奇数末格修正）+ PINS + Sol 重放 | 2-double/a00-review、a00-pins、sol-reply、rv-double-all | quick+lean ×2；PINS lean ×2（7410ea5） | RV-DOUBLE-ALL：DeepSeek 8/8、Kimi 8/8（条件式）、Qwen 7 TEST+1 GAP（=§7 自标）、GLM 8/8 |
| 7 | Opus Double2.lean Mathlib 回执 | 2-double/a02-mathlib-build | 8 decl、标准公理 | 注意：编译的是只改 import 行的副本，非原件字节；请决定是否记 TEST |
| 8 | Sol 回件裁读与第三行限制（S1–S5、§4 N≥17 族） | 2-double/a00-sol-third | replay ×2（09980fd5） | DeepSeek 7 TEST+1 GAP、GLM 8/8 |
| 9 | Opus、GLM 裁读与 C 题下一阻挡者（C3–C5，m=4） | 2-double/a00-opus-glm | replay ×2（33a7d8ce） | DeepSeek 8/8 TEST；Kimi 经 Agora 待回（见末） |
| 10 | Fable 裁读与三席合接（424 重算、(I)、A±、B3、C6） | 2-double/a00-abc | replay ×2（3f522df6），424 与 86/86 重现 | DeepSeek 7 TEST+§1 GAP（A03 驳）、GLM 8/8 |
| 11 | 灰格：Opus Grey.lean 5 TEST（5E-1 公式 CE → 系数改 N）；Puck P1 v2 TEST；Neon τ(q) 升级 CE、合数 q≥6 GAP | 3-grey | Grey.lean 编译；Puck replay ×2 | 见 3-grey/A03-note.md |
| 12 | 判决附录 §4（JOIN 15/16）、§5（merge-then-check, L/45000），原记 IDEA | 4-appendix | — | 请决定是否升格或维持 IDEA |

## 二、提醒（请 A00 注意或补列）

1. LOCK 正文写 Lean 15 条，包内实编 14 条；请核对。
2. Sol 第三行限制 §6：DeepSeek 指出 OPEN/GAP 清单漏列「所有输入都违反最小反例必要条件」这一未证全称命题（簿记，非推导错误）。
3. 同件 GLM 补注：k=0（t_-≤0）边界未写，可由 v=w 情形补救；「最小反例」标题宜改为「较少人数成立而本列无解」；X≠∅ 的一般情形（即 TF-(N−1) 同一问题）宜单列 OPEN。
4. Fable 合接 §3：「同一个 u」若由较小子题存在性供给，属 OPEN，建议单列，并要求基例证书闭合（防绕圈）。
5. Fable 合接 §1：DeepSeek 认为「每个保留点都是孤立点」措辞过宽；A03 认为 16 张都是紧列，不构成 GAP，仅可澄清措辞。
6. 已撤回：A03 先前转交的 GLM「PINS §3 分母至少 6L 只对 m=7」——A00 已证 6L 一般成立。
7. 已驳回：GLM「v=(p−1)Y 为可能接手行」——Y 是 d 的倍数，(p−1)Y 也是，违反 d∤v。
8. 待回：RV-OG 第二席 Kimi（经 AICC Agora，先前因输出上限与超时失败，已修，重送中）。回件到后补交，不影响其余签核。

## 三、仍为 OPEN / GAP（不在本包签核范围）
- TF-N 全称 OPEN；TFN_Final_named OPEN。
- 密带：k>2^-320·N 大行比例 OPEN。
- 合接：A 的正长分量数严格多于 B 的被困数，一般输入 GAP。
- C 题一般质数幂单位类全封 GAP。
- 删行接回共同方向（CUT §7、DOUBLE §5、CROSS §6、PAIR §6）GAP；奇数新末格 D1/D2 全称 GAP；「任意输入都有以上参数」GAP。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
