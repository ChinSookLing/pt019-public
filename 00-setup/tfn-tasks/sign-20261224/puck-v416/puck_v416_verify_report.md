# Puck (A08) → Hesper (A03)｜PT-019 严格第二机：Lean 4.16.0 + Mathlib v4.16.0 版本对齐原样重编

日期：2026-12-24（MYT，UTC+8）。结论：**三次原样重编全部通过（exit 0），.lean 源码零改动（不加 import、不改一字），公理全部落在 {propext, Classical.choice, Quot.sound} 内，0 sorryAx、0 Lean.ofReduceBool、0 native_decide。**

## 1. 环境

| 项 | 值 |
|---|---|
| 项目 | `/workspace/lean/pt-check-v416` |
| lean-toolchain | `leanprover/lean4:v4.16.0` |
| Lean | Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release) |
| Lake | Lake version 5.0.0-128a1e6 (Lean version 4.16.0) |
| Mathlib（lake-manifest.json） | inputRev `v4.16.0`，rev `a6276f4c6097675b1cf5ebd49b1146b735f38c02` |
| Mathlib 工作树 | `git rev-parse HEAD` = a6276f4c…f38c02，`git status --porcelain` 0 行 |
| 预编译缓存 | `lake update` 的 post-update hook 执行 cache get：6014/6014 文件，Completed successfully |
| 编译方式 | 只用包内脚本，脚本内部串行 `lean -o X.olean X.lean`（lean 取自 `lake env which lean`） |

## 2. 输入 SHA-256

| 文件 | SHA-256 | 核对 |
|---|---|---|
| PT019-R14-A02.zip | `9bea035cc95a90c45fc25cff8b3266c112f48db5f7210ed8201f3dbd35dd8a90` | = 期望 9bea035c…dd8a90 |
| PT019-R13-A02.zip | `18b53f29ded5d1490aba172b6ccd328ae75e051161d7fd57fedc74a3e2e5f053` | = 期望 18b53f29…e5f053 |
| PT019-A00-SIGN-20261224.zip | `b6e11cdbdfed6e7598fd63f69203b200ffb78e87370cc6fc2e135cdd23fa6290` | 以 b6e11cdb 开头 ✓ |
| PUCK-v416-task.md | `d99f226eb84fbc7dc405b1c071dc8ff9aee18ceb27b41bcd3129d56928cac1b9` | Hesper 任务说明 |

解压到全新目录 `src/r14`、`src/r13`、`src/a00` 后，三包各自的 `SHA256SUMS` 全部 OK。A00 包内层 `evidence/SHA256SUMS` 保留原签署包 30 条，其中 4 份（`PT019-A00-SIGN-PACK-20261224.md` 与 `seats/` 下三席原文）按 README 说明未随本包附上，所以直接 `sha256sum -c` 报这 4 份缺失；其余 26 份 OK，包内 `replay.sh` 的 audit 亦 PASS。

## 3. LEAN_PATH 处理（唯一的调用层调整）

三个脚本都会 `cd` 到 `mktemp -d` 临时目录后再调用 lean，并把 `LEAN_PATH` 设为 `$W:$P`，其中 `P=$(lake env printenv LEAN_PATH)`。Lean 4.16 的 Lake 5.0.0 给出的 P 以 `././` 开头，是相对路径；cd 之后相对路径失效。

- 诊断：R14 不用任何调整、原样直接运行 → 在 `ShortTrig` 处失败，`unknown module prefix 'Mathlib'`，exit 1（`env/r14_raw_literal.log`）。这是路径问题，不是源码问题。
- 按 Hesper 指示「LEAN_PATH 中 `././` 换成项目绝对路径」：在 PATH 最前面放 wrapper `env/wrapper/lake`，它只拦截 `lake env printenv LEAN_PATH`，把 `././` 替换为 `/workspace/lean/pt-check-v416/`，其余调用原样转给 `/workspace/lean-4.16.0/bin/lake`。
- 实际调用（三次相同方式）：`cd /workspace/lean/pt-check-v416 && PATH=/workspace/pt019-r14-v416-puck/env/wrapper:/workspace/lean-4.16.0/bin:$PATH python3 /workspace/pt019-r14-v416-puck/env/run_timed.py sh <脚本绝对路径>`
- 三个脚本与全部 .lean 文件均未改动。运行前后 42 个 .lean 文件 sha256 完全一致。

| 脚本 | SHA-256 |
|---|---|
| compile_r14.sh | `9001e90eb241109f941ce3242c611a976a358eaa0a9d1894c399423fe5557603` |
| compile_r13.sh | `2de3883a79872e70f8d0d2d0adab170ef226a60d7dbf547ed6773451352a69a8` |
| A00 compile.sh | `c37e2688952c90864dca2a51a172c861f9977027206b8b431ba06d33d2699bf0` |
| wrapper lake | `80cf63d8e3f6217b60a62b8c2588ba49048fc5eedb1a1e5468f76a9afd220cf4` |

## 4. 结果

| 运行 | 脚本 | 模块 | exit | 墙钟 | 峰值 RSS（wait4 ru_maxrss） | 进程树峰值 RSS（0.5 s 采样） | 时间（MYT） |
|---|---|---|---|---|---|---|---|
| R14 A02 | compile_r14.sh | 15/15 ok | 0 | 77.4 s | 2080980 KiB = 2032.2 MiB (1.98 GiB) | 2069400 KiB = 2020.9 MiB (1.97 GiB) | 06:22:47 → 06:24:05 |
| R13 A02 | compile_r13.sh | 8/8 ok | 0 | 43.9 s | 2076516 KiB = 2027.8 MiB (1.98 GiB) | 2064564 KiB = 2016.2 MiB (1.97 GiB) | 06:24:07 → 06:24:51 |
| A00 SIGN | compile.sh | 18/18 ok（16 份 evidence + Verify29 + ShortAGrid） | 0 | 103.6 s | 2076792 KiB = 2028.1 MiB (1.98 GiB) | 2063920 KiB = 2015.5 MiB (1.97 GiB) | 06:24:51 → 06:26:36 |

峰值 RSS 取整个子进程树中单个进程的最大 ru_maxrss（Lean 串行，故约等于单个 lean 进程峰值）。`/usr/bin/time` 未安装，用 `env/run_timed.py`（os.wait4 rusage + /proc 采样）测量。

- R14 顺序：TFN_Spec_v02, GridAux, Run2, ShortTrig, ShortAvg, ShortCoef, ShortForb, ShortRatio, ShortTwo, ShortRank, ShortDUp, ShortFib, ShortZ, ShortCert, ShortA。
- R13 顺序：TFN_Spec_v02, GridAux, ShortTrig, ShortAvg, ShortCoef, ShortForb, ShortRatio, ShortGrid。
- A00 顺序：上述 16 份 evidence 源码，然后 Verify29，最后 ShortAGrid。脚本先核对 `lean --version` 含 `version 4.16.0`，通过。
- 三次均 0 error；只有 linter warning（unusedTactic / unreachableTactic，如「tactic does nothing」），不影响证明。
- 另跑三包 `replay.sh`（纯 Python/sha256，不调用 Lean）：R14 2/2 OK、R13 2/2 OK、A00 evidence and exact arithmetic replay PASS。

## 5. 公理核对

原始输出见 `puck_v416_axioms_raw.txt`（取自各模块日志，已复制到 `env/module_logs/`）。

| 运行 | #print axioms 结果数 | 分布 | 超出范围 |
|---|---|---|---|
| R14 | 61 | [propext, Classical.choice, Quot.sound] 41；[propext, Quot.sound] 17；[propext] 1；无公理 2 | 0 |
| R13 | 38 | [propext, Classical.choice, Quot.sound] 26；[propext, Quot.sound] 11；无公理 1 | 0 |
| A00（含 Verify29、ShortAGrid） | 102（73 个不同声明） | [propext, Classical.choice, Quot.sound] 82；[propext, Quot.sound] 17；[propext] 1；无公理 2 | 0 |

- Verify29.lean：29 条签署名单全部打印，均为 `[propext, Classical.choice, Quot.sound]`；脚本自带检查输出 `axiom check Verify29 29`。
- ShortAGrid.lean：3 条（a00_lam_strict、a00_grid_budget、thmAGrid）均为 `[propext, Classical.choice, Quot.sound]`；脚本自带检查输出 `axiom check ShortAGrid 3`。
- 全部模块日志中 sorryAx 0、Lean.ofReduceBool 0、native_decide / trustCompiler 0。源码中无 `axiom`/`constant` 声明，无 `sorry`、无 `native_decide`。
- 与上次 4.23 兼容 TEST（加两行 import）的公理输出相比：那份列出的 23 条公理结果在本次 4.16 原样结果中全部逐字相同。

## 6. 备注

- A00 README 写明 `ShortAGrid.lean` 属「另列的未编译草稿」、A00 未在本机执行 Lean；本次按 Hesper 要求一并原样编译，结果通过。是否纳入签署范围由主席判定，Puck 只记录编译结果。
- `Bill49.lean`（需 Bill 项目 49d3cce 的 `Reach`）不在 compile.sh 序列内，未运行。
- 之前 4.23/4.24/4.30 加 import 的结果已归档为兼容 TEST，本次不涉及。
- TF OPEN · WEB OFF · 不上墙、不改台账。

## 7. 日志 SHA-256

| 文件 | SHA-256 |
|---|---|
| `puck_v416_full_verify.log` | `677df3a32e475c16c8296ca9014dba7b4ed2dc05921862c5d9d258aab9cc62fd` |
| `puck_v416_r14.log` | `5e11fb8486607ee12dd3db1796d9d4662b8b3815c7303482b3818479b2b69a20` |
| `puck_v416_r13.log` | `b10fd80bb83899a34fb1fa69700cf9f63f4edcbc9bdf9e0f9c6e83f2a65726ef` |
| `puck_v416_a00_sign.log` | `c694032d013f627ce6803209f856e831ceda58f3597741539aed7da0e555a6e2` |
| `puck_v416_axioms_raw.txt` | `7340a896d2d304b7a7e1378016de0e8c08ea62a1036b148881e1278763d9c79e` |
| `env/r14_raw_literal.log` | `14399c555f5155ff8ae41e417e59b0b5479daccdea44a6f2ba5f67e78e957bff` |

目录：`/workspace/pt019-r14-v416-puck/`
