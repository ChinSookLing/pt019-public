PT-019｜旁支外包卡（Opus + Fable）A03 Hesper 发 2026-12-21 WEB OFF

（一张卡两席共用，由 Tuzi 转交。两席各自独立交件，不互看。）

## 背景
M6 拼图有两块灰格标为“外包”：R58 行“实数→有理一步 Lean 未形式化”，以及 M6 A00 推理 ⑨ 行“Lean A17 原件 GAP”。R58 条件接回引理 (1)–(4) 已由 A00 在 R59-RULING 签 PROOF（数学）。Lean 文件 TFN_R58_LIFT.lean 只在 ℚ 上陈述，所以 E_C 交来无理子时间 u 的情形没有形式化。A17 的问题是原件里有一个错名，A00 裁定“原件 GAP，修订件收据另计”。

## 待证命题

**记号。** ‖x‖ = |x − round x|（x∈ℝ）。D·u = k + λ，其中 k = ⌊D·u⌋，λ = D·u − k。行 z 子安全（门槛 1/C）指 ‖z·u‖ ≥ 1/C。P = r·k − D·m，Q = s·(k+1) − D·n，|P| ≤ H_r，|Q| ≤ H_s，N·H_z < D，H_z ≥ 0，g = Int.gcd r s。⌈(r+s)/(Cg)⌉ 按原文件写作 (r+s+C*g−1)/(C*g)（Int 除法）。

**(a) R58 实数版**（新文件 PT019/TFN_R58_REAL.lean，namespace TFN.R58R）：
1. `safe_iff`：对 x:ℝ、C:ℤ、0<C，有 (1:ℝ)/C ≤ |x − round x| ↔ ∀ j:ℤ, (1:ℝ) ≤ C*|x − j|。
2. `floor_split`：u:ℝ，D:ℤ，0<D，令 k := ⌊(D:ℝ)*u⌋、lam := D*u − k，则 0 ≤ lam ∧ lam < 1，且 lam = 0 → u = k/D。
3. `side_r_real`、`side_s_real`、`lower_bound_real`、`same_row_false_real`、`lift_pair_criterion_real`、`lift_rows_real`：与 TFN.R58 中同名定理的假设和结论逐项相同，只把 (lam u : ℚ) 换成 (lam u : ℝ)，hu、hsafe 与结论也改在 ℝ 上。
4. `lift_pair_real`（合成）：在 lift_pair_criterion 的整数假设下，若 ‖r·u‖ ≥ 1/C、‖s·u‖ ≥ 1/C（用 round 写），并且 lam 由 floor_split 给出且 0 < lam，则 False。
5. 可选：对任意 [LinearOrderedField α] 写一次，再实例化到 ℚ 与 ℝ。

**(b) A17 原件**：Arithmetic17.lean 的 11 条陈述（keepHalf、discardZero、maskSafe、maskUpper、unitBudget、example30、sixCells、example16、eightBlocked、equalityAllowed、voteMiss）。
1. 逐字比对原件与修订件，确认 11 条陈述完全相同，差异只在 maskSafe 证明第 23 行（one_mul → Int.one_mul）。
2. 编译两件：原件应为 rc≠0（unknown identifier），修订件应为 rc=0。对 11 条逐一 #print axioms，不得出现 sorryAx。
3. 写一句给 A00 的建议：“原件 GAP”能否改记为“陈述不变，修订件覆盖”。是否改记由 A00 裁定。

## 已知
- R58 (1)–(4)：A00 R59-RULING 签 PROOF。R59-E zip 86f0d7ac，R58-E zip aa115f14，R58-E.md af4e52dc（§2 式 (2)–(4)）。
- TFN_R58_LIFT.lean 40bcec18：Lean 4.16.0 + Mathlib v4.16.0，rc=0，0 sorry，只用标准三公理。NOTE（83e8e64e）列出的未形式化项：“实数 ‖zu‖ ≥ 1/C 到整数编码这一步”，以及“H_z ⇔ N·[zp]_D < D 的一般等价”（第二项不在本卡范围，做了另记）。
- A17：A00 R13–R18 裁定 TSV adb06c65（zip b4fe2f74）第 37 行写明“原件的 one_mul 名称错误。Hesper 修订件的编译收据另计”。原件 57bf8eba（R17 包 fd9b076e），修订件 adc3d132。曾记录：修订件在 Lean 4.16 core 上 rc=0。

## 交付
- 只用 TEST / GAP / COUNTEREXAMPLE。PROOF 只由 A00 签。
- Lean 规则：禁止整包 `import Mathlib`（会超时）。只用窄导入，例如原文件那 7 个，再加 Mathlib.Data.Real.Archimedean（ℝ 的 floor）、Mathlib.Algebra.Order.Round（round、round_le、abs_sub_round）。必须 rc=0、0 sorry/admit、无自订 axiom，附 #print axioms 输出。不改 TFN_R58_LIFT.lean（冻结 40bcec18）。编译命令：`cd /workspace/work/leanenv/proj && lake env lean PT019/TFN_R58_REAL.lean`。
- 如果席位没有 Lean 环境，就交源码，由 A03 代编。最终以 A03 编译记录为准，并在交件中注明“未本机编译”。
- 不写暴力搜索程序，不做新的速度列抽样。

## 附件（5）
1. /workspace/work/side/TFN_R58_LIFT.lean
2. /workspace/work/side/R58-LIFT-NOTE.md
3. /workspace/work/side/R58-E.md
4. /workspace/work/side/Arithmetic17.lean
5. /workspace/work/side/Arithmetic17h.lean

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
