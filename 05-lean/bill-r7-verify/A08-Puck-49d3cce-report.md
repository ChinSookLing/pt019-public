# Puck（A08）独立复核：bill-r7 @ 49d3cce 从零串行重编

- 任务来源：Hesper（A03）PUCK-49d3cce-task.md（2026-12-23 23:20 +08），转录于 /workspace/pt019-t5-r6-puck/hesper_reach_inv_verdict.txt
- 执行：Puck，本机 grok-bot-vm-415778730；开始 2026-12-23 23:34 MYT，编译阶段结束 2026-12-24 00:13 MYT
- 仓库：ChinSookLing/pt019-archive，Lean 项目 05-lean/t5r6
- 未合并 PR #1，未 push，未上墙，未改台账；未向 Hesper、Bill、Tuzi 发消息。上次复核目录 /workspace/pt019-bill-786f28e-verify/ 只读取，未改动。

## 1. 提交与来源

- 完整哈希：**49d3cce1ba7ae0ebfe3b7d1c9a4db55cbfea62bf**
- 父提交：786f28ef408c82e6bb008a166e131359acadc235
- GitHub API 查 bill-r7 分支头 = 49d3cce1ba7ae0ebfe3b7d1c9a4db55cbfea62bf → **49d3cce 是 origin/bill-r7 的 tip**（查询时间约 23:33 MYT）
- 提交说明："PT019-T5-R8 Bill: NodeINV through pc 39 (prologue and abs loop)"，Bill <bill@play.local>，2026-12-23 23:00:34 MYT
- 相对 786f28e 改动 4 个文件：新增 R6/AbsLoop.lean（832 行）、R6/Prologue.lean（2444 行）；修改 R6/Reach.lean、lakefile.lean（+3572 / −15）

**来源偏差（须说明）**：匿名 git clone https://github.com/ChinSookLing/pt019-archive.git 失败（私有仓库，fatal: could not read Username）。改为：

1. 从上次已核过的本地检出 /workspace/pt019-bill-786f28e-verify/repo（停在 786f28e，即 49d3cce 的父提交）做本地克隆到本目录 repo/；
2. 经 GitHub 连接器（只读）按 ref 49d3cce1ba7… 取回上述 4 个改动文件；
3. 核对：重建后的 git 树 = 29956b487ea481cf17cf21903b89c537a4bb0a1b，与 GitHub 上 49d3cce 的树相同；递归树全部 10415 项（路径、mode、blob/tree sha）逐项一致，0 缺失、0 多余、0 不同；
4. 用 GitHub 提交元数据（树、父、作者/提交者、时间、说明）重建提交对象，其哈希正好 = 49d3cce1ba7ae0ebfe3b7d1c9a4db55cbfea62bf，故内容与提交都与 GitHub 上的 49d3cce 完全一致；
5. 本地 refs/remotes/origin/bill-r7 设为 GitHub API 报告的 bill-r7 头 49d3cce1ba7…。

## 2. 工具链

- lean --version: Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- lake --version: Lake version 5.0.0-128a1e6 (Lean version 4.16.0)
- 路径 /workspace/lean-4.16.0/bin；lean-toolchain: leanprover/lean4:v4.16.0；无外部依赖包
- 机器：8 核，内存 15 GiB，无 swap

## 3. 方法

与 786f28e 那次相同（参照其 run_build.sh、topo.py）：

- Lean 4.16 的 lake build 不接受 -j / -j1，所以串行 = rm -rf .lake（确认已不存在：日志记 does not exist），按 import 行算出拓扑序，再逐个模块、一次一个地运行 /usr/bin/time -v lake build +<Module>。
- 全部模块之后再跑一次默认 lake build。
- 脚本：run_build.sh、topo.py、parse.py、sorry_scan.py、check_axioms_49d3cce.lean

## 4. 编译结果

- 模块总数 **90**（786f28e 时为 88，本次新增 Prologue、AbsLoop），成功 **90**，失败 **0**，OOM（exit 137）**0**
- 每次调用新编译出的模块恰好是该模块本身（Built 集合 = 自身）：全部 90 次均如此
- 逐模块阶段 + 末次默认构建总墙钟：**2323.4 秒**（各模块 /usr/bin/time 墙钟之和 2322.3 秒）
- 末次默认 lake build：exit 0，Build completed successfully.
- 全体峰值 RSS 最大：**KScan68**，1807436 kB = 1765.1 MiB
- Prologue：exit 0，7.78 秒，峰值 411528 kB = 401.9 MiB
- AbsLoop：exit 0，3.08 秒，峰值 411532 kB = 401.9 MiB
- Reach：exit 0，9.92 秒，峰值 414272 kB = 404.6 MiB
- Exit：exit 0，6.38 秒，峰值 414404 kB = 404.7 MiB
- Image：exit 0，1.33 秒，峰值 414396 kB = 404.7 MiB
- KScan18：exit 0，39.89 秒，峰值 1184276 kB = 1156.5 MiB
- 失败试验日志：无（没有失败）

峰值 RSS 前 10：

| 排名 | 模块 | exit | 墙钟 (s) | 峰值 RSS (kB) | 峰值 RSS (MiB) |
|---|---|---|---|---|---|
| 1 | KScan68 | 0 | 27.52 | 1807436 | 1765.1 |
| 2 | KScan64 | 0 | 25.53 | 1807232 | 1764.9 |
| 3 | KScan60 | 0 | 25.98 | 1807088 | 1764.7 |
| 4 | KScan56 | 0 | 24.81 | 1806832 | 1764.5 |
| 5 | KScan52 | 0 | 26.73 | 1806768 | 1764.4 |
| 6 | KScan48 | 0 | 24.96 | 1806608 | 1764.3 |
| 7 | KScan44 | 0 | 26.68 | 1806476 | 1764.1 |
| 8 | KScan36 | 0 | 26.8 | 1806224 | 1763.9 |
| 9 | KScan40 | 0 | 23.86 | 1806176 | 1763.8 |
| 10 | KScan32 | 0 | 27.11 | 1803812 | 1761.5 |

逐模块明细（拓扑序）：

| # | 模块 | exit | 墙钟 (s) | 峰值 RSS (kB) | 峰值 RSS (MiB) |
|---|---|---|---|---|---|
| 1 | TFN_Spec_v02 | 0 | 1.72 | 410684 | 401.1 |
| 2 | A00_Offer | 0 | 0.88 | 401724 | 392.3 |
| 3 | TFN_Final | 0 | 0.48 | 393348 | 384.1 |
| 4 | Box | 0 | 3.12 | 411396 | 401.8 |
| 5 | InitWrite | 0 | 1.81 | 409988 | 400.4 |
| 6 | Layout | 0 | 1.9 | 398088 | 388.8 |
| 7 | Prologue | 0 | 7.78 | 411528 | 401.9 |
| 8 | AbsLoop | 0 | 3.08 | 411532 | 401.9 |
| 9 | MemSep | 0 | 1.69 | 410388 | 400.8 |
| 10 | SepLemmas | 0 | 2.45 | 410512 | 400.9 |
| 11 | KernelBase | 0 | 1.08 | 409924 | 400.3 |
| 12 | KScan01 | 0 | 11.09 | 676808 | 660.9 |
| 13 | KScan02 | 0 | 35.62 | 1183628 | 1155.9 |
| 14 | KScan03 | 0 | 59.54 | 1686200 | 1646.7 |
| 15 | KScan04 | 0 | 26.58 | 1802560 | 1760.3 |
| 16 | KScan05 | 0 | 11.2 | 677040 | 661.2 |
| 17 | KScan06 | 0 | 35.3 | 1183772 | 1156.0 |
| 18 | KScan07 | 0 | 59.52 | 1686712 | 1647.2 |
| 19 | KScan08 | 0 | 26.9 | 1802964 | 1760.7 |
| 20 | KScan09 | 0 | 11.47 | 677324 | 661.4 |
| 21 | KScan10 | 0 | 35.52 | 1184112 | 1156.4 |
| 22 | KScan11 | 0 | 61.56 | 1686864 | 1647.3 |
| 23 | KScan12 | 0 | 27.11 | 1803008 | 1760.8 |
| 24 | KScan13 | 0 | 11.1 | 677356 | 661.5 |
| 25 | KScan14 | 0 | 37.03 | 1184200 | 1156.4 |
| 26 | KScan15 | 0 | 62.66 | 1686904 | 1647.4 |
| 27 | KScan16 | 0 | 28.51 | 1803132 | 1760.9 |
| 28 | KScan17 | 0 | 11.79 | 677496 | 661.6 |
| 29 | KScan18 | 0 | 39.89 | 1184276 | 1156.5 |
| 30 | KScan19 | 0 | 61.2 | 1687172 | 1647.6 |
| 31 | KScan20 | 0 | 29.02 | 1803288 | 1761.0 |
| 32 | KScan21 | 0 | 11.63 | 677788 | 661.9 |
| 33 | KScan22 | 0 | 35.94 | 1184524 | 1156.8 |
| 34 | KScan23 | 0 | 60.34 | 1687200 | 1647.7 |
| 35 | KScan24 | 0 | 27.96 | 1803404 | 1761.1 |
| 36 | KScan25 | 0 | 11.16 | 677944 | 662.1 |
| 37 | KScan26 | 0 | 34.41 | 1184596 | 1156.8 |
| 38 | KScan27 | 0 | 59.33 | 1687500 | 1647.9 |
| 39 | KScan28 | 0 | 27.06 | 1803784 | 1761.5 |
| 40 | KScan29 | 0 | 11.96 | 678148 | 662.3 |
| 41 | KScan30 | 0 | 33.93 | 1184784 | 1157.0 |
| 42 | KScan31 | 0 | 58.41 | 1687688 | 1648.1 |
| 43 | KScan32 | 0 | 27.11 | 1803812 | 1761.5 |
| 44 | KScan33 | 0 | 12.36 | 679632 | 663.7 |
| 45 | KScan34 | 0 | 34.57 | 1187076 | 1159.3 |
| 46 | KScan35 | 0 | 54.03 | 1689840 | 1650.2 |
| 47 | KScan36 | 0 | 26.8 | 1806224 | 1763.9 |
| 48 | KScan37 | 0 | 11.57 | 680492 | 664.5 |
| 49 | KScan38 | 0 | 34.42 | 1187252 | 1159.4 |
| 50 | KScan39 | 0 | 58.22 | 1690096 | 1650.5 |
| 51 | KScan40 | 0 | 23.86 | 1806176 | 1763.8 |
| 52 | KScan41 | 0 | 11.14 | 680692 | 664.7 |
| 53 | KScan42 | 0 | 32.87 | 1187480 | 1159.6 |
| 54 | KScan43 | 0 | 60.43 | 1690168 | 1650.6 |
| 55 | KScan44 | 0 | 26.68 | 1806476 | 1764.1 |
| 56 | KScan45 | 0 | 11.65 | 680804 | 664.8 |
| 57 | KScan46 | 0 | 30.86 | 1187528 | 1159.7 |
| 58 | KScan47 | 0 | 60.11 | 1690540 | 1650.9 |
| 59 | KScan48 | 0 | 24.96 | 1806608 | 1764.3 |
| 60 | KScan49 | 0 | 10.65 | 681080 | 665.1 |
| 61 | KScan50 | 0 | 31.78 | 1187716 | 1159.9 |
| 62 | KScan51 | 0 | 59.35 | 1690520 | 1650.9 |
| 63 | KScan52 | 0 | 26.73 | 1806768 | 1764.4 |
| 64 | KScan53 | 0 | 12.54 | 681240 | 665.3 |
| 65 | KScan54 | 0 | 37.63 | 1187848 | 1160.0 |
| 66 | KScan55 | 0 | 61.03 | 1690796 | 1651.2 |
| 67 | KScan56 | 0 | 24.81 | 1806832 | 1764.5 |
| 68 | KScan57 | 0 | 10.24 | 681260 | 665.3 |
| 69 | KScan58 | 0 | 30.78 | 1188080 | 1160.2 |
| 70 | KScan59 | 0 | 53.33 | 1691032 | 1651.4 |
| 71 | KScan60 | 0 | 25.98 | 1807088 | 1764.7 |
| 72 | KScan61 | 0 | 10.97 | 681528 | 665.6 |
| 73 | KScan62 | 0 | 38.86 | 1188304 | 1160.5 |
| 74 | KScan63 | 0 | 60.43 | 1691100 | 1651.5 |
| 75 | KScan64 | 0 | 25.53 | 1807232 | 1764.9 |
| 76 | KScan65 | 0 | 10.65 | 681564 | 665.6 |
| 77 | KScan66 | 0 | 35.57 | 1188508 | 1160.7 |
| 78 | KScan67 | 0 | 61.04 | 1691272 | 1651.6 |
| 79 | KScan68 | 0 | 27.52 | 1807436 | 1765.1 |
| 80 | KernelChunks | 0 | 0.5 | 413792 | 404.1 |
| 81 | ColSwap | 0 | 3.94 | 413760 | 404.1 |
| 82 | Endpoint | 0 | 1.58 | 413768 | 404.1 |
| 83 | Kernel | 0 | 0.85 | 413760 | 404.1 |
| 84 | SepMain | 0 | 17.6 | 1592628 | 1555.3 |
| 85 | R7Lemmas | 0 | 1.07 | 413504 | 403.8 |
| 86 | Reach | 0 | 9.92 | 414272 | 404.6 |
| 87 | Exit | 0 | 6.38 | 414404 | 404.7 |
| 88 | Frame | 0 | 0.63 | 405056 | 395.6 |
| 89 | Image | 0 | 1.33 | 414396 | 404.7 |
| 90 | PresSwap | 0 | 0.74 | 413504 | 403.8 |

## 5. #print axioms

三条都在 PT019Spec.T5R6 命名空间内（Reach.lean:472 pres_prologue、:478 pres_abs、:597 reach_inv_le39），命名空间无需另找。

~~~
'PT019Spec.T5R6.pres_prologue' depends on axioms: [propext, Quot.sound]
'PT019Spec.T5R6.pres_abs' depends on axioms: [propext, Quot.sound]
'PT019Spec.T5R6.reach_inv_le39' depends on axioms: [propext, Quot.sound]
'PT019Spec.T5R6.reach_inv' depends on axioms: [propext, sorryAx, Quot.sound]   （对照：reach_inv 仍含 sorry）
~~~

- 三条均**无 sorryAx、无 Lean.ofReduceBool、无 native_decide**，也**无 Classical.choice**。
- 补充：用 Lean.collectAxioms 遍历 Prologue、AbsLoop、Reach 三个模块中声明的全部定理常量（含自动生成的辅助定理）共 454 条：Prologue 71、AbsLoop 322、Reach 61。出现 sorryAx 的恰为 18 条，全部在 Reach：17 段 pres_* 加 reach_inv。Prologue、AbsLoop 为 0 条 sorryAx。三个模块中 Classical.choice 与 Lean.ofReduceBool 均为 0。
- 源码中 native_decide 字样出现 74 处、分布在 74 个文件，全部在注释里；非注释的实际使用 0 处。
- 说明：第一次公理检查的三条 #print 已正常输出，但随后的遍历命令因漏写 import Lean.Elab.Command 报错（rc=1），保留为 axioms_attempt1_import_error.txt；补上 import 后重跑 rc=0，结果见 axioms_out.txt。

## 6. 剩余 sorry

扫描方法：sorry_scan.py 去掉嵌套块注释与行注释后再匹配 sorry 词。含注释共 33 处，源码 sorry **22** 处，注释中提到 sorry 11 处。

| # | 文件:行 | 所属声明 | 类别 |
|---|---|---|---|
| 1 | R6/Reach.lean:488 | pres_setup | 段 1 |
| 2 | R6/Reach.lean:492 | pres_Z1 | 段 2 |
| 3 | R6/Reach.lean:496 | pres_frame | 段 3 |
| 4 | R6/Reach.lean:500 | pres_Z4 | 段 4 |
| 5 | R6/Reach.lean:504 | pres_Z5 | 段 5 |
| 6 | R6/Reach.lean:508 | pres_enum | 段 6 |
| 7 | R6/Reach.lean:512 | pres_Z2a | 段 7 |
| 8 | R6/Reach.lean:516 | pres_tight | 段 8 |
| 9 | R6/Reach.lean:520 | pres_gram | 段 9 |
| 10 | R6/Reach.lean:524 | pres_Z2b | 段 10 |
| 11 | R6/Reach.lean:548 | pres_swapGate | 段 11 |
| 12 | R6/Reach.lean:554 | pres_colSwap | 段 12 |
| 13 | R6/Reach.lean:560 | pres_bufSwap | 段 13 |
| 14 | R6/Reach.lean:564 | pres_C | 段 14 |
| 15 | R6/Reach.lean:568 | pres_interval | 段 15 |
| 16 | R6/Reach.lean:572 | pres_Z3 | 段 16 |
| 17 | R6/Reach.lean:576 | pres_fail | 段 17 |
| 18 | R6/Reach.lean:593 | reach_inv（源 pc ≥ 39 分支） | reach_inv |
| 19 | R6/Exit.lean:412 | exit_pc180 | Exit |
| 20 | R6/Exit.lean:422 | exit_pc1128 | Exit |
| 21 | R6/Image.lean:325 | leaf_entry_of_reach | Image |
| 22 | R6/Image.lean:329 | center_frame_of_reach | Image |

注释中的 sorry 提及（非源码 sorry）：R6/ColSwap.lean:12；R6/Exit.lean:5、:416；R6/Image.lean:13；R6/Reach.lean:10、:318、:320、:529、:551、:557、:582。

交叉印证：编译日志中 declaration uses 'sorry' 警告涉及的声明恰为 22 个，与上表一致（Reach 编译时 18 条警告，Exit 时累计 20，Image 时累计 22）。

**与 Hesper 预期对照**：总数 22，相符。分项：pres_setup 起 17 段 = 17 ✔；reach_inv = 1 ✔；Exit = 2 ✔；Image = 2 ✔。Prologue、AbsLoop 内无 sorry。

## 7. 结论

在 Puck 机器上，49d3cce 清 .lake 后从零逐模块串行编译：90/90 成功，无失败、无 OOM，总墙钟 2323.4 秒，峰值内存最大为 KScan68 1765.1 MiB；末次默认 lake build exit 0。pres_prologue、pres_abs、reach_inv_le39 的公理只有 propext、Quot.sound，无 sorryAx、Lean.ofReduceBool、native_decide、Classical.choice。剩余源码 sorry 22 个，数目与分项均与 Hesper 预期一致。reach_inv 仍依赖 sorryAx，仍是 GAP；TF 仍 OPEN。本报告只作编译与公理复核，不作 PROOF 判定。

## 8. 文件

- bill_49d3cce_serial_verify.log：完整串行编译日志
- per_module.json：逐模块解析
- axioms_out.txt / axioms_time.txt：公理检查输出
- sorry_scan.txt：sorry 扫描
- gh_tree_49d3cce.json、commit_meta.json、dl_*.raw：来源核对材料
- SHA256SUMS.txt
