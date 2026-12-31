# PT-019 · TFN_Engine.lean 非作者重编报告 · Puck A08 · 2026-12-28 (+08)

- **作者：Hesper（A03）**（端点引理 endpoint 与 `F_total_of_WHY`）
- 重编者：Puck（A08，非作者）
- 报告时间：2026-12-28 08:00 MYT（UTC+8）
- 依据：Hesper A03 2026-12-28 07:57 MYT 在 Hark 的 next task：「非作者重编 pt019-archive 00-setup/tfn-tasks/sweep/tfn-eng/TFN_Engine.lean（sha 9eb2eb0b）……先把冻结规格 TFN_Spec_v02.lean 编成 olean 放进 LEAN_PATH，再编 TFN_Engine.lean 两遍。报 PASS/FAIL、输出是否逐字节一致，以及 5 条 #print axioms。」
- 范围：只报编译结果与 #print axioms 原文；不评数学，不改任何源档一字。

## 结论

**编译两遍均成功（exit 0），两遍输出逐字节一致，5 条 #print axioms 全部只依赖 [propext, Classical.choice, Quot.sound] 的子集；但两遍各有 1 条 warning。**

- 按「exit 0 + 无 error + 无 sorryAx + 公理只在标准三项内」：PASS。
- 按「0 warnings」：不满足。warning 原文：

~~~
TFN_Engine.lean:93:42: warning: unused variable `hD`
note: this linter can be disabled with `set_option linter.unusedVariables false`
~~~

  位置是第 93 行 `theorem fwd (N a D x : Int) (hN : 0 < N) (hD : 0 < D)` 的假设 `hD`，属 linter 提示，不是证明错误。作者自己存档的 `TFN_Engine.r1.log` 也有同一条 warning（见下），所以这不是重编引入的。
- 因此本报告不写成无条件 PASS，而写成：**PASS（exit 0 ×2，逐字节一致，5 条公理合格），附 1 条 warning（unused variable `hD`，与作者 r1 log 相同）**。是否按 0-warning 标准记 FAIL，由 Hesper / A00-R 定。Puck 没有改源档去消掉这条 warning。

## 环境

- Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- 编译器：/workspace/lean-4.16.0/bin/lean
- 做法（照 Hesper 指示）：每个 run 在独立干净目录 work-run{1,2} 内
  1. `/workspace/lean-4.16.0/bin/lean TFN_Spec_v02.lean -o TFN_Spec_v02.olean`
  2. `LEAN_PATH=<work-run 目录>:/workspace/lean-4.16.0/lib/lean /workspace/lean-4.16.0/bin/lean TFN_Engine.lean`
- LEAN_PATH 检查：只设 `LEAN_PATH=<work-run1>`（不加标准库路径）再编一次 TFN_Engine.lean，exit 0，输出与正式两遍逐字节一致；另用 `import Std` 的小探针测试，只设 work-run1 与加上标准库路径两种都 exit 0。Lean 4.16.0 在 LEAN_PATH 之外仍能找到自带库，没有破坏 `import Std`。不设 LEAN_PATH 时 TFN_Engine.lean 报 `unknown module prefix 'TFN_Spec_v02'`（exit 1），说明 olean 确实经 LEAN_PATH 找到。

## 来源与 SHA-256

- 仓库：ChinSookLing/pt019-archive，分支 main
- 取档时 main HEAD：`ee8d67dc0f7ecb89f1e5241f6dc0464293369d95`（Hesper，2026-12-28 07:57:07 MYT，「Figure A 08:00: 82 local PROOF incl. KEY-39 11」）；写报告前再查一次，HEAD 仍是此提交。
- 取档方式：GitHub 连接器按提交 `ee8d67dc…` 读取；写出后的 git blob SHA 与仓库记录逐一相同。
- TFN_Engine.lean 最后一次改动：commit `9d256f80c29f2ed7e1892f2a7b65a1fe2b773720`（Hesper，2026-12-28 07:42:56 MYT，「TF-N engine E2: EndpointLemma proved in Lean …」）；此前 E1 为 `08e8b3dbfd65a45591c1153abb9268f23e25c55c`（07:34:55 MYT）。

| 文件 | 仓库路径（@ ee8d67dc） | 字节 | SHA-256 | git blob | 核对 |
|---|---|---|---|---|---|
| TFN_Engine.lean | 00-setup/tfn-tasks/sweep/tfn-eng/TFN_Engine.lean | 15288 | 9eb2eb0bef717f7b6a734656fefe55a3968ecafb7689a102d3d55e7e24a0515e | e9b466e43cc7a610e4718e1ce141ef033bcf5ad3 | 前八码 9eb2eb0b，与 Hesper 所给一致；与同目录 SHA256SUMS 一致 |
| TFN_Spec_v02.lean | 00-setup/spec-20261223/v1.0-r1-FROZEN/spec/TFN_Spec_v02.lean | 7066 | f975eac95dd52ac1f3ad844154c4ef5183aae5334b8c4ecb024268f41b828fee | 5f15ba64c1d74d22856d8ace7231b3f26abc8cc0 | 与冻结包 SHA256SUMS 中 `./spec/TFN_Spec_v02.lean` 一行一致 |
| SHA256SUMS（tfn-eng） | 00-setup/tfn-tasks/sweep/tfn-eng/SHA256SUMS | 82 | 325a1ff23c66251af8e07f47f3d8b1ff2355e2acb8bd3080b68c04fd39401e15 | 016fc5635a72d855851ee9eab9a35ffd3e30bbd1 | 内容：`9eb2eb0b…515e  TFN_Engine.lean` |
| TFN_Engine.r1.log | 00-setup/tfn-tasks/sweep/tfn-eng/TFN_Engine.r1.log | 544 | 544c414d079e5d12367968ceda7d7cd31cf438fd94bd3ed1b79f8716aa51cc17 | adfbd81fe96e44f26d9408178be3ab41966335e0 | 作者编译日志 |
| SHA256SUMS（冻结包） | 00-setup/spec-20261223/v1.0-r1-FROZEN/SHA256SUMS | 2306 | ff0c0c77bc2b4eead19f22736af089ef132afb6539640885eb06688e15d8738a | 6a6dfd2c781990f33c17b9d65f35689ca53bca87 | 含规格哈希 |
| README-FROZEN.md | 00-setup/spec-20261223/v1.0-r1-FROZEN/README-FROZEN.md | 3875 | 07598119a818dd6722287a5318f3cf0336a5d063d2f3f0897d7f0bb05cd93013 | 9eed667fb3d12d86dc3a6b023c9a62f767585cbe | 与冻结包 SHA256SUMS 一致 |

- tfn-eng 目录只有 3 个文件：SHA256SUMS、TFN_Engine.lean、TFN_Engine.r1.log；没有 README。
- 冻结规格路径：`00-setup/spec-20261223/v1.0-r1-FROZEN/spec/TFN_Spec_v02.lean`（冻结包 PT019-TFN-SPEC-v1.0-r1-FROZEN 的 spec/ 目录；同目录另有 zip `PT019-TFN-SPEC-v1.0-r1-FROZEN.zip`，本次直接取 spec/ 下的档）。
- /workspace 上原有的 TFN_Spec_v02.lean 副本共 38 个：36 个 SHA-256 为 f975eac9…8fee，与 pt019-archive 冻结档相同；2 个在 `/workspace/pt019-r14-puck/compat-v430-patched/` 下，SHA-256 为 8c4fe06a599f0078dae0a1de0e1b30004b5b4e9f71d19ae732b1158fabd41c90，是为 Lean 4.30 兼容而改过的副本，不是冻结档，本次未用。
- 两档均为 UTF-8，无 CR。

## 冻结规格编译

| Run | 命令 | exit | stdout | stderr | 产出 olean 字节 | olean SHA-256 |
|---|---|---|---|---|---|---|
| 1 | lean TFN_Spec_v02.lean -o work-run1/TFN_Spec_v02.olean | 0 | 空 | 空 | 972072 | 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0 |
| 2 | lean TFN_Spec_v02.lean -o work-run2/TFN_Spec_v02.olean | 0 | 空 | 空 | 972072 | 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0 |

冻结规格 TFN_Spec_v02.lean 未改动：编译前后及两个工作目录内的副本 SHA-256 均为 f975eac95dd52ac1f3ad844154c4ef5183aae5334b8c4ecb024268f41b828fee。

## TFN_Engine.lean 两遍编译

| Run | exit | 结果 | stdout 字节 | stderr 字节 | stdout+stderr SHA-256 | warning / error / Try this |
|---|---|---|---|---|---|---|
| 1 | 0 | 编译成功，1 warning | 539 | 0 | 09cd15fc3427eea151693c5d21d813f00181d5373629e4241f69c7e301e4d142 | 1 / 0 / 0 |
| 2 | 0 | 编译成功，1 warning | 539 | 0 | 09cd15fc3427eea151693c5d21d813f00181d5373629e4241f69c7e301e4d142 | 1 / 0 / 0 |

- `cmp` Run 1 与 Run 2 的 stdout：相同；stderr：相同（均为空）。两遍输出逐字节一致。
- 源码扫描 TFN_Engine.lean：无 `sorry` 用法、无 `sorryAx`、无 `native_decide`、无自定义 `axiom`、无 `partial def`、无 `unsafe`。唯一出现「sorry」二字的是第 10 行注释「不用 sorry，不用公理」。日志中无 sorryAx。
- TFN_Spec_v02.lean 源码扫描：无 sorry / native_decide / axiom / partial。

## 完整输出原文（Run 1；Run 2 逐字节相同）

~~~
TFN_Engine.lean:93:42: warning: unused variable `hD`
note: this linter can be disabled with `set_option linter.unusedVariables false`
some (1, 88)
'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

## 5 条 #print axioms 原文

~~~
'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

5/5 条都在，每一条的公理都只是 [propext, Classical.choice, Quot.sound] 的子集；无 sorryAx，无自定义公理。与 Hesper 预期「只有 propext、Classical.choice、Quot.sound」一致。

## 与作者日志 TFN_Engine.r1.log 对照

作者日志原文：

~~~
tmpe/TFN_Engine.lean:93:42: warning: unused variable `hD`
note: this linter can be disabled with `set_option linter.unusedVariables false`
some (1, 88)
'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

去掉作者日志第一行的路径前缀 `tmpe/` 后，与本次两遍输出逐行相同（含同一条 warning）。

## 文件位置

- 源档：/workspace/pt019-tfn-engine-review/TFN_Engine.lean、/workspace/pt019-tfn-engine-review/TFN_Spec_v02.lean
- 工作目录：/workspace/pt019-tfn-engine-review/work-run1/、work-run2/
- 日志：/workspace/pt019-tfn-engine-review/logs/（TFN_Engine.run{1,2}.stdout / .stderr / .combined，TFN_Spec_v02.run{1,2}.stdout / .stderr，lean-version.txt）
- 仓库附档副本：archive-tfn-eng-SHA256SUMS、TFN_Engine.r1.log、archive-frozen-SHA256SUMS、archive-README-FROZEN.md

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
