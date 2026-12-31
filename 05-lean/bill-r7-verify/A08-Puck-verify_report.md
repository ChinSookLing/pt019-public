# PT019-T5-R8 · Bill 786f28e 独立从零逐模块串行编译复核（Puck）

复核方：Puck（Grok Bot courier），在 Puck 自己的机器上独立完成，与 Hesper 的 A03 分开。
范围：只复核编译与公理；TF OPEN；不上墙、不改台账、不升 TEST。

## 1. 环境与版本

- 仓库：ChinSookLing/pt019-archive，分支 bill-r7，工作目录 /workspace/pt019-bill-786f28e-verify/repo，Lean 项目 05-lean/t5r6
- git rev-parse HEAD = 786f28ef408c82e6bb008a166e131359acadc235；origin/bill-r7 同为此提交
- git log -n 5 --oneline：
  - 786f28e PT019-T5-R8 Bill: split KernelChunks and rebuild from scratch
  - df05013 PT019-T5-R8 Bill: compilable t5r6 for A03
  - 76486bd Opus R8-3/4: R8Join (After8, close8, remaining) A03 compiled with T55+Short, 41 modules ok
  - aeb79ce puzzle p2: thmS/critical Lean, T5.5 signed
  - 1492bd3 Opus R8-2: thmS + critical Lean no sorry (A03); Qwen Fable-IDEA TEST; T55 A00 BOX 6bfb19ec replay PASS
- 机器：8 核（nproc = 8），内存 15 GiB，无 swap；Intel Xeon；Linux 6.12.115 x86_64
- lean --version：Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- lake --version：Lake version 5.0.0-128a1e6 (Lean version 4.16.0)
- lean-toolchain：leanprover/lean4:v4.16.0；lake-manifest.json 无外部依赖（无 Mathlib）
- /usr/bin/time：GNU time 1.9-0.2（本次新装）

## 2. 方法与一处偏差

- 偏差：Lean 4.16.0 的 lake build 不接受 -j / -j1，执行 lake build -j 1 M 或 lake build -j1 M 都直接报 error: unknown short option '-j'，没有编译任何东西。失败的试跑原样留在 attempt0_lake_rejected_-j_option.log、attempt0b_lake_rejected_-j1_option.log。
- 另有一次试跑因脚本替换漏改，逐模块命令仍带 -j1 全部失败，但最后的默认 lake build（无目标参数，可并发）跑了起来，一直跑到结束、exit 0；留档 attempt0c_sed_missed_command_default_build.log。它留下的 .lake 在正式跑之前已 rm -rf 删除，且正式跑的日志开头记录了删除后 .lake 不存在。
- 正式做法：rm -rf .lake（确认 .lake 不存在）后，用 Python 解析全部 import 行得到 88 个模块的拓扑序（无未知 import、无环），按序逐个执行 /usr/bin/time -v lake build +<Module>，一次只编一个模块，等价于串行 -j1。
- 全部 88 次调用中，每次的 Built <Module> 恰好只有该模块本身；Replayed 只出现在它已编好的依赖上。因此没有任何模块来自预先存在的缓存。
- 88 个模块编完后，再跑一次 lake build（默认目标）：exit 0，全部 Replayed，Build completed successfully.

## 3. 编译结果摘要

- 模块总数 88，成功 88，失败 0，OOM（exit 137）0
- 逐模块墙钟合计 2258.9 秒；含最后一次 lake build 共 2260.1 秒（21:08:49 → 21:46:29，UTC+8）。Bill 自报 compile-fresh.log 合计 2128.5 秒。
- 全体峰值 RSS 最大：KScan68 1805432 kB = 1763.1 MiB = 1.72 GiB
- KScan17：exit 0，11.28 秒，峰值 677192 kB = 661.3 MiB
- KScan18：exit 0，34.22 秒，峰值 1183948 kB = 1156.2 MiB
- KScan19：exit 0，56.83 秒，峰值 1687436 kB = 1647.9 MiB
- 说明：Hesper 在 A03 上是 lake build 默认并发、编到 30 个模块时在 KScan18 爆内存（137）。本机逐模块单独编时 KScan18 只用约 1.13 GiB，顺利通过。峰值最高的是每 4 片一组里的第 4 片（KScan04、08、…、68），约 1.72 GiB，仍远低于 15 GiB。

### 峰值 RSS 最高的 10 个模块

| 排名 | 模块 | exit | 墙钟 (s) | 峰值 RSS (kB) | 峰值 RSS (MiB) |
|---|---|---|---|---|---|
| 1 | KScan68 | 0 | 27.44 | 1805432 | 1763.1 |
| 2 | KScan64 | 0 | 26.42 | 1805312 | 1763.0 |
| 3 | KScan60 | 0 | 26.38 | 1805156 | 1762.8 |
| 4 | KScan52 | 0 | 27.39 | 1804744 | 1762.4 |
| 5 | KScan48 | 0 | 27.60 | 1804656 | 1762.4 |
| 6 | KScan44 | 0 | 26.92 | 1804404 | 1762.1 |
| 7 | KScan40 | 0 | 27.55 | 1804376 | 1762.1 |
| 8 | KScan36 | 0 | 25.68 | 1804248 | 1762.0 |
| 9 | KScan32 | 0 | 26.09 | 1804084 | 1761.8 |
| 10 | KScan28 | 0 | 26.79 | 1803816 | 1761.5 |

## 4. 逐模块完整表

| # | 模块 | exit | 墙钟 (s) | 峰值 RSS (kB) | 峰值 RSS (MiB) |
|---|---|---|---|---|---|
| 1 | TFN_Spec_v02 | 0 | 1.64 | 408116 | 398.6 |
| 2 | A00_Offer | 0 | 0.74 | 407252 | 397.7 |
| 3 | TFN_Final | 0 | 0.48 | 398928 | 389.6 |
| 4 | Box | 0 | 2.85 | 408920 | 399.3 |
| 5 | InitWrite | 0 | 1.46 | 407380 | 397.8 |
| 6 | Layout | 0 | 1.67 | 407388 | 397.8 |
| 7 | MemSep | 0 | 1.66 | 403876 | 394.4 |
| 8 | SepLemmas | 0 | 2.37 | 408068 | 398.5 |
| 9 | KernelBase | 0 | 1.03 | 407256 | 397.7 |
| 10 | KScan01 | 0 | 10.74 | 675500 | 659.7 |
| 11 | KScan02 | 0 | 32.38 | 1182348 | 1154.6 |
| 12 | KScan03 | 0 | 61.62 | 1684904 | 1645.4 |
| 13 | KScan04 | 0 | 27.70 | 1801300 | 1759.1 |
| 14 | KScan05 | 0 | 11.58 | 675920 | 660.1 |
| 15 | KScan06 | 0 | 33.99 | 1182512 | 1154.8 |
| 16 | KScan07 | 0 | 60.03 | 1685460 | 1646.0 |
| 17 | KScan08 | 0 | 26.48 | 1801588 | 1759.4 |
| 18 | KScan09 | 0 | 11.28 | 676068 | 660.2 |
| 19 | KScan10 | 0 | 34.19 | 1182684 | 1155.0 |
| 20 | KScan11 | 0 | 56.11 | 1685576 | 1646.1 |
| 21 | KScan12 | 0 | 25.18 | 1801744 | 1759.5 |
| 22 | KScan13 | 0 | 10.86 | 676092 | 660.2 |
| 23 | KScan14 | 0 | 33.00 | 1182860 | 1155.1 |
| 24 | KScan15 | 0 | 56.33 | 1685856 | 1646.3 |
| 25 | KScan16 | 0 | 28.60 | 1802112 | 1759.9 |
| 26 | KScan17 | 0 | 11.28 | 677192 | 661.3 |
| 27 | KScan18 | 0 | 34.22 | 1183948 | 1156.2 |
| 28 | KScan19 | 0 | 56.83 | 1687436 | 1647.9 |
| 29 | KScan20 | 0 | 26.29 | 1803560 | 1761.3 |
| 30 | KScan21 | 0 | 10.96 | 677940 | 662.1 |
| 31 | KScan22 | 0 | 34.09 | 1184704 | 1156.9 |
| 32 | KScan23 | 0 | 58.63 | 1687592 | 1648.0 |
| 33 | KScan24 | 0 | 28.61 | 1803756 | 1761.5 |
| 34 | KScan25 | 0 | 11.30 | 678088 | 662.2 |
| 35 | KScan26 | 0 | 34.00 | 1184852 | 1157.1 |
| 36 | KScan27 | 0 | 56.41 | 1687468 | 1647.9 |
| 37 | KScan28 | 0 | 26.79 | 1803816 | 1761.5 |
| 38 | KScan29 | 0 | 11.58 | 678288 | 662.4 |
| 39 | KScan30 | 0 | 33.89 | 1185012 | 1157.2 |
| 40 | KScan31 | 0 | 57.34 | 1687772 | 1648.2 |
| 41 | KScan32 | 0 | 26.09 | 1804084 | 1761.8 |
| 42 | KScan33 | 0 | 10.65 | 678408 | 662.5 |
| 43 | KScan34 | 0 | 32.78 | 1185080 | 1157.3 |
| 44 | KScan35 | 0 | 57.83 | 1687940 | 1648.4 |
| 45 | KScan36 | 0 | 25.68 | 1804248 | 1762.0 |
| 46 | KScan37 | 0 | 11.24 | 678692 | 662.8 |
| 47 | KScan38 | 0 | 32.58 | 1185296 | 1157.5 |
| 48 | KScan39 | 0 | 60.01 | 1687976 | 1648.4 |
| 49 | KScan40 | 0 | 27.55 | 1804376 | 1762.1 |
| 50 | KScan41 | 0 | 11.07 | 678956 | 663.0 |
| 51 | KScan42 | 0 | 34.44 | 1185536 | 1157.8 |
| 52 | KScan43 | 0 | 57.23 | 1688360 | 1648.8 |
| 53 | KScan44 | 0 | 26.92 | 1804404 | 1762.1 |
| 54 | KScan45 | 0 | 11.28 | 678748 | 662.8 |
| 55 | KScan46 | 0 | 34.64 | 1185600 | 1157.8 |
| 56 | KScan47 | 0 | 57.95 | 1688556 | 1649.0 |
| 57 | KScan48 | 0 | 27.60 | 1804656 | 1762.4 |
| 58 | KScan49 | 0 | 12.11 | 678820 | 662.9 |
| 59 | KScan50 | 0 | 33.93 | 1185812 | 1158.0 |
| 60 | KScan51 | 0 | 57.75 | 1688524 | 1648.9 |
| 61 | KScan52 | 0 | 27.39 | 1804744 | 1762.4 |
| 62 | KScan53 | 0 | 10.49 | 679128 | 663.2 |
| 63 | KScan54 | 0 | 32.82 | 1185912 | 1158.1 |
| 64 | KScan55 | 0 | 55.21 | 1688876 | 1649.3 |
| 65 | KScan56 | 0 | 25.73 | 1796696 | 1754.6 |
| 66 | KScan57 | 0 | 11.44 | 679332 | 663.4 |
| 67 | KScan58 | 0 | 32.50 | 1185968 | 1158.2 |
| 68 | KScan59 | 0 | 57.00 | 1689048 | 1649.5 |
| 69 | KScan60 | 0 | 26.38 | 1805156 | 1762.8 |
| 70 | KScan61 | 0 | 10.78 | 679484 | 663.6 |
| 71 | KScan62 | 0 | 32.59 | 1186332 | 1158.5 |
| 72 | KScan63 | 0 | 56.11 | 1689220 | 1649.6 |
| 73 | KScan64 | 0 | 26.42 | 1805312 | 1763.0 |
| 74 | KScan65 | 0 | 11.11 | 679636 | 663.7 |
| 75 | KScan66 | 0 | 34.32 | 1186632 | 1158.8 |
| 76 | KScan67 | 0 | 58.94 | 1689216 | 1649.6 |
| 77 | KScan68 | 0 | 27.44 | 1805432 | 1763.1 |
| 78 | KernelChunks | 0 | 0.46 | 410956 | 401.3 |
| 79 | ColSwap | 0 | 3.92 | 411464 | 401.8 |
| 80 | Endpoint | 0 | 1.69 | 411224 | 401.6 |
| 81 | Kernel | 0 | 0.96 | 411272 | 401.6 |
| 82 | SepMain | 0 | 19.09 | 1590884 | 1553.6 |
| 83 | R7Lemmas | 0 | 1.08 | 410960 | 401.3 |
| 84 | Reach | 0 | 10.18 | 411472 | 401.8 |
| 85 | Exit | 0 | 6.39 | 411484 | 401.8 |
| 86 | Frame | 0 | 0.72 | 410848 | 401.2 |
| 87 | Image | 0 | 1.50 | 411868 | 402.2 |
| 88 | PresSwap | 0 | 0.77 | 410848 | 401.2 |
| 末 | 最终 lake build（全部 Replayed） | 0 | 0.39 | 406936 | 397.4 |

## 5. native_decide 与 sorry

- rg -n native_decide 在 05-lean/t5r6 的 .lean 文件中共 72 处、分布在 72 个文件，全部位于注释里（例如 “No native_decide.”、“native_decide is not used.”）。去掉注释后实际使用数 = 0。
- sorry：rg -n sorry 共 34 行 / 35 个词，其中注释里 11 个；注释外的 sorry 共 24 个。编译器给出 24 条 declaration uses sorry 警告。
- 公理审计中依赖 sorryAx 的定理共 24 个：Reach 20 个（pres_prologue … pres_fail 各段及 reach_inv，含 pres_colSwap、pres_bufSwap），Exit 2 个（exit_pc180、exit_pc1128），Image 2 个（leaf_entry_of_reach、center_frame_of_reach）。这与 Bill 在 STATUS.md 写的第一缺口（GAP）一致。

## 6. #print axioms

- 审计文件：/workspace/pt019-bill-786f28e-verify/check_axioms_786f28e.lean（运行时位于 /tmp/check_axioms_786f28e.lean），import Image Frame ColSwap PresSwap，覆盖项目全部 474 个 theorem/lemma。
- 其中 468 个公开定理用 #print axioms；6 个 private 定理（Layout 的 sq_ge_four，Endpoint 的 separate、rewriteInside、negateRow、maxIndex、exactBands）在导入模块里无法按名字引用，改用 #print axioms 背后的同一个函数 Lean.collectAxioms 查询。
- 前面几次审计因这 6 个 private 名字解析失败而 exit 1，均原样保留在日志里；最终一次 exit 0，474 个全部有结果。
- 全部 474 个结果分布：不依赖任何公理 266；[propext] 35；[propext, Quot.sound] 148；[propext, Classical.choice, Quot.sound] 1（stack_slot_in_frame）；[sorryAx] 24。
- 没有任何定理依赖 Lean.ofReduceBool（即没有 native_decide）。
- 786f28e 新增文件（KernelBase、KScan01–KScan68、PresSwap）中的 264 个定理：不依赖任何公理 238；[propext, Quot.sound] 25；[propext] 1；sorryAx 0；ofReduceBool 0。

| 定理 | 公理 |
|---|---|
| storePcs_eq | [propext, Quot.sound] |
| store_count | [propext, Quot.sound] |
| write_r0 | [propext, Quot.sound] |
| write_r55 | [propext, Quot.sound] |
| store_base | [propext, Quot.sound] |
| write_base | [propext, Quot.sound] |
| schunk_append | [propext, Quot.sound] |
| wchunk_append | [propext, Quot.sound] |
| sc_0（KScan01 的 decide 片） | 无公理 |
| wc_3_400（KScan18 的 decide 片） | 无公理 |
| window_colswap_ops | 无公理 |
| window_bufswap_ops | 无公理 |
| col_swap_stores | [propext, Quot.sound] |
| buf_swap_stores | [propext, Quot.sound] |
| swap_cell_below_square | [propext, Quot.sound] |
| swap_cell_misses | [propext, Quot.sound] |
| swap_left_misses | [propext, Quot.sound] |
| speeds_setD_outside | [propext] |
| euclidImg | [propext, Quot.sound] |
| exit_1128_of_center | [propext, Quot.sound] |
| exit_180_of_lift | [propext, Quot.sound] |
| memSep | [propext, Quot.sound] |
| PT019R7.L2_swap | [propext, Quot.sound] |
| pres_colSwap | [sorryAx] |
| pres_bufSwap | [sorryAx] |
| reach_inv | [sorryAx] |
| exit_pc180 | [sorryAx] |
| exit_pc1128 | [sorryAx] |
| leaf_entry_of_reach | [sorryAx] |
| center_frame_of_reach | [sorryAx] |

全部 474 条原文见日志末尾的审计输出。

## 7. 结论

在 Puck 机器上，786f28e 清 .lake 后从零逐模块串行编译：88/88 成功，无 OOM，KScan18 峰值 1156.2 MiB。新增扫描定理的公理闭包只有 propext、Quot.sound 或为空，无 Lean.ofReduceBool、无 sorryAx。项目原有的 24 个 sorry（Reach/Exit/Image 的缺口）仍在，TF 仍 OPEN。

## 8. 文件与 SHA-256

- 完整日志：/workspace/pt019-bill-786f28e-verify/bill_786f28e_serial_verify.log
- 本报告：/workspace/pt019-bill-786f28e-verify/bill_786f28e_verify_report.md
- 日志 SHA-256：22fa6dd95f050de8e0b861a79179bb7e51efc515279c264035719df9a89f1695
- 报告 SHA-256 无法写进自身，另列于 SHA256SUMS.txt。
