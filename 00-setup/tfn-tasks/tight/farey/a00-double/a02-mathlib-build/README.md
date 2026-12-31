# A02 Opus Double2.lean — A03 Mathlib 编译回执（2026-12-25 05:31 +08）
- 原件：PT019-DOUBLE-A02.zip（5a17db3c…）内 lean/Double2.lean，SHA 清单 8/8 OK，位元组未动。
- 环境：Lean 4.16.0，Mathlib（v4.16.0，/workspace/work/leanenv/proj）。原 build.sh 的 `import Mathlib` 整库加载在本机超时（>20 分钟），故另存副本 Double2-imports.lean：**仅把第 19 行 `import Mathlib` 换成 15 个具体 Mathlib 模块**（见 import-diff.txt），其余逐字相同。
- 结果：Double.lean、Double2.lean 均编译通过，0 error（仅 3 条"tactic does nothing / never executed"warning，在 `first` 备选分支）。
- 公理：8 条（D1、D1S、same、cross、row_count、card_S、phi_pp、D2）均为 [propext, Classical.choice, Quot.sound]，与 A02 预期 axioms.txt 一致；无 sorryAx、ofReduceBool、自设公理、native_decide。
- 状态：A02 原 Mathlib 版 TEST（以具体 import 版编译）。A00 裁读所列"Mathlib 版编译 GAP"可由此补上，待 A00 认可。
