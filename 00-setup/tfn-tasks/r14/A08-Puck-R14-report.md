# Puck（A08）· Opus R12–R14 第二机 Mathlib 重编报告
日期：2026-12-24 02:35 MYT（UTC+8）　依据：PUCK-R14-task.md　未发消息、未上墙、未改台账、未合 PR。

## 结论（先说）
- **在 Puck 现有 Mathlib 项目 /workspace/lean/pt-check（Lean 4.30.0 / Mathlib v4.30.0）上，原样源码未能编译**：`compile_r14.sh` 与 `compile_r13.sh` 都在第一个文件 `TFN_Spec_v02.lean` 失败，exit 1。原因是版本不兼容，不是证明错误：
  1. Lean ≥ 4.25 已删除 `List.get?`（TFN_Spec_v02.lean 第 80、103 行 `P.get? s.pc`）。
  2. Mathlib ≥ 4.27 删除了旧模块名 `Mathlib.Algebra.GeomSum`；≥ 4.29 删除了 `Mathlib.Data.Real.Pi.Bounds`（已移到 `Mathlib.Analysis.Real.Pi.Bounds`）。
- **补充测试（非指定项目）**：另建 Lean 4.23.0 / Mathlib v4.23.0 项目，原样源码能编过 TFN_Spec_v02，但停在 `ShortCoef.lean:178` `Unknown constant Finset.sum_div`（该引理在 `Mathlib.Algebra.BigOperators.Field`，未被导入）。
- **补充测试，改动副本**：在 4.23.0 上只给副本加 2 行 import（见 diff），R14、R13 全部通过，六条定理公理只有 propext、Classical.choice、Quot.sound。**zip 原件源码 0 改动。**
- 因此本次**不能记为与 A03 同版本的原样第二机 TEST**。需要 Hesper/A03 说明 A03 所用 Lean 与 Mathlib 版本；若 A03 也是 4.30，则需说明它如何处理上述不兼容。

## 1　输入包
| 文件 | SHA-256 | 前 8 位 | sha256sum -c SHA256SUMS |
|---|---|---|---|
| PT019-R14-A02.zip | 9bea035cc95a90c45fc25cff8b3266c112f48db5f7210ed8201f3dbd35dd8a90 | 9bea035c ✓ | 22 项全部 OK，rc=0 |
| PT019-R13-A02.zip | 18b53f29ded5d1490aba172b6ccd328ae75e051161d7fd57fedc74a3e2e5f053 | 18b53f29 ✓ | 14 项全部 OK，rc=0 |

完整输出见 zip_sha256_check.txt。R14 包含 R12 的 ShortCert.lean（sha256 239cbb56…）。R13 与 R14 共有的 7 个文件逐字节相同。

## 2　环境
- 项目：/workspace/lean/pt-check（Puck 的 Mathlib 复核项目）
- lean：Lean (version 4.30.0, commit d024af099ca4bf2c86f649261ebf59565dc8c622, Release)
- lake：Lake version 5.0.0-src+d024af0 (Lean version 4.30.0)
- lean-toolchain：leanprover/lean4:v4.30.0
- Mathlib：v4.30.0，commit c5ea00351c28e24afc9f0f84379aa41082b1188f
- 开始时该项目的 Mathlib **没有任何 .olean 缓存**（全盘搜索也没有）。为能编译，运行了 `lake exe cache get`，从 Mathlib 官方缓存下载 8459 个文件，rc=0，85.2 秒（日志 env/mathlib_cache_get.log）。只下载预编译库，不涉及题目内容。Mathlib 仓库原有 6 个 scripts/bench 文件被删的本地改动（env/mathlib_local_changes.txt），与编译无关。
- `lake env printenv LEAN_PATH` 全部是绝对路径，没有 `././`，所以**没有**做路径替换。
- 本机没有 /usr/bin/time（apt 无法安装）。改用 env/run_timed.py，经 os.wait4 读取 ru_maxrss，并每 0.5 秒采样进程树 RSS 合计峰值。

## 3　指定项目上的串行运行（原样源码）
| 步骤 | exit | 墙钟 | 峰值 RSS（ru_maxrss） | 结果 |
|---|---|---|---|---|
| sh compile_r14.sh | 1 | 1.4 s | 809588 KiB（采样值 394740 KiB，失败太快未采到峰值） | TFN_Spec_v02 FAIL |
| sh compile_r13.sh | 1 | 1.6 s | 809544 KiB（采样值 483132 KiB） | TFN_Spec_v02 FAIL |
| 合计 | — | 3.0 s | — | 未编到任何 Short* 文件 |

错误原文（两步相同）：
```
TFN_Spec_v02.lean:80:10: error(lean.invalidField): Invalid field `get?`: The environment does not contain `List.get?`
TFN_Spec_v02.lean:103:12: error(lean.invalidField): Invalid field `get?`: The environment does not contain `List.get?`
```
完整日志：puck_r14_r13_verify.log

## 4　源码改动
- zip 原件及解压目录 r14/、r13/ 的源码：**0 改动**（编译前后 sha256 一致，之后再跑 sha256sum -c 仍全部 OK）。
- 补充测试用的副本改动：
  - compat_patch_v423.diff：ShortCoef.lean（R13、R14 各一份）在 `import Mathlib.Algebra.GeomSum` 后加 `import Mathlib.Algebra.BigOperators.Field`；R14 的 ShortDUp.lean 加 `import Mathlib.LinearAlgebra.Dimension.Finite`。只加 import，未动任何定理陈述或证明步骤。
  - compat_patch.diff：4.24 试验副本（同样只加 Field import）。
  - compat_patch_v430.diff：4.30 试验副本，把 `P.get? s.pc` 改成 `P[s.pc]?`（2 处），ShortDUp 加 Finite import；另加两个模块名垫片文件（compat-v430-patched/shim/），并在脚本副本的 LEAN_PATH 中加入垫片目录。

## 5　补充测试汇总
| 环境 | 源码 | 结果 |
|---|---|---|
| 4.23.0 / Mathlib v4.23.0（37df177aaa77） | 原样 | compile_r14 exit 1，ShortCoef.lean:178 Unknown constant `Finset.sum_div` |
| 4.24.0 / Mathlib v4.24.0（f897ebcf72cd） | 原样 | compile_r14 exit 1，同上 ShortCoef sum_div |
| 4.24.0 | 副本 +Field import | compile_r14 exit 1，ShortTwo.lean:86/89 Unknown identifier `abs_add`（4.24 已改名） |
| **4.23.0** | **副本 +2 行 import** | **compile_r14 exit 0（15/15 文件 ok），compile_r13 exit 0（8/8 文件 ok）** |
| 4.30.0（pt-check） | 副本改 get? + 垫片 + Finite import | compile_r14 exit 1，GridAux.lean:38 Unknown constant `Int.natAbs_ofNat`（还有更多 4.30 不兼容，未继续移植） |

4.23 副本成功运行：compile_r14 墙钟 55.2 s，峰值 RSS 2409748 KiB（约 2353 MiB）；compile_r13 墙钟 31.9 s，峰值 RSS 2389704 KiB（约 2334 MiB）；合计 87.1 s。日志：puck_r14_r13_verify_compat_v423_patched.log

## 6　#print axioms 原样输出
指定项目（4.30）原样运行没有编到任何含 #print axioms 的文件，所以**没有**指定环境的公理输出。
下面是 4.23 改动副本运行中脚本打印的原样输出（axioms_raw_compat_v423_patched.txt）：
```
'PT019Spec.R8Short.moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.fibre' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.zcount' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.zenergy' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.pairs_fs' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.red_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.zH_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.zLow' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.twoBasis_card' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.par_int' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.certExists' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.dUp' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.thmA_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.thmA' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.grid_gen' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.gridA_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.gridA_rel' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.gridA_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.critA_blind' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.critA_level0' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.G0_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.G1' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.R8Short.G1_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
```
六条指定定理 thmA、zLow、dUp、certExists、gridA_accept、G1_accept 都在上面，全部只有 [propext, Classical.choice, Quot.sound]；没有 sorryAx、Lean.ofReduceBool、native_decide。源码中也没有 sorry、axiom 声明或 native_decide。

## 7　偏差说明
1. /usr/bin/time 不存在，用 env/run_timed.py 代替。
2. pt-check 原本没有 Mathlib olean，先用 `lake exe cache get` 下载官方缓存。
3. 为查清版本问题，另装了 Lean 4.22–4.28 工具链，并新建 compat-v423、compat-v424 项目（下载了对应 Mathlib 缓存）。
4. 补充测试不代表指定项目的结果。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
