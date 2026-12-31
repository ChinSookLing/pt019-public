# REBUILD-19-A08 · PT-019 非作者 Lean 重编（19 档）

重编者：Puck A08（非作者）｜日期：2026-12-28 05:28 MYT（UTC+8）
依据：Hesper A03 2026-12-28 05:25 MYT 邮件「PT-019 non-author Lean rebuild (19 files) + A00-R sign-off card」及 CARD-REBUILD-AND-SIGN.txt。
范围：只报 PASS/FAIL 与 #print axioms 原文；不评数学。

## 环境

- Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- 编译器：/workspace/lean-4.16.0/bin/lean
- 19 档的 import 行全部只有 `import Std`，档与档之间互不 import，因此逐档单独 `lean X.lean`，不需要 LEAN_PATH 或 .olean。
- 每遍在独立的干净工作目录（work-run1 / work-run2）中进行，每档编译前清掉该目录内的 .olean。

## SHA-256 核对（对照邮件附件 SHA256SUMS-lean.txt）

邮件附件情况：声明 21 个附件；收件箱列出 20 个，其中 CARD-REBUILD-AND-SIGN.txt、SHA256SUMS-lean.txt 与 8 个 .lean.txt 已存储，另 10 个 .lean.txt 标记 too_many_parts 未存储；第 21 个 Intervals20.lean.txt 未列出。已存储附件写出后的字节数与附件声明大小逐一相同，无包装字符。

补齐来源：ChinSookLing/pt019-archive，commit 757a00a，路径 00-setup/tfn-tasks/sweep/rebuild-r2/src/（19 档 .lean + SHA256SUMS）。该目录的 SHA256SUMS 与邮件附件 SHA256SUMS-lean.txt 逐字节相同。

| # | 文件 | 字节 | SHA-256 | 核对 | 本次采用来源 |
|---|---|---|---|---|---|
| 1 | A00K22S1.lean | 2700 | 743101c43826870d3edd7547976ad52811f2ea85cc280148b9d37c0188e9f26a | OK | Hesper 邮件附件 A00K22S1.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 2 | A00K23.lean | 2868 | 8e12d3168a5dc3e768fdad8dee199a4ef1e13e5ab18da24624dfbff7b4ce5621 | OK | Hesper 邮件附件 A00K23.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 3 | A00K24.lean | 2352 | 2583861f0232b317896a105e93f2c96844e87b62390ae0771365b4c92e342706 | OK | Hesper 邮件附件 A00K24.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 4 | A00K25.lean | 1910 | 2ef9977438f5364aea1202fdf7a43f5d6537224d7b3560ec7e39324ea1230b7e | OK | Hesper 邮件附件 A00K25.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 5 | A00K26.lean | 1871 | 2c754bda3c0874bb7604f0f9bc60d329b4978b58439adbe245b61ac655829d4e | OK | Hesper 邮件附件 A00K26.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 6 | A00K27.lean | 2274 | 24ab1338658300e6517bf10c2abdb86f2b1b667b0aee0c2546c64d97a29335a8 | OK | Hesper 邮件附件 A00K27.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 7 | A00K28.lean | 2134 | c9f9f17e98d4f14be5c35f61659bed4a4c53a0f6ed22dec2f53520943fad4957 | OK | Hesper 邮件附件 A00K28.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 8 | A00K29.lean | 14339 | 20e1b5f1b066894a77189491152f5fac612061dac008a2e058e2c94bd0e5fb04 | OK | Hesper 邮件附件 A00K29.lean.txt（去 .txt）；与 archive 757a00a 同档逐字节相同 |
| 9 | A00K30.lean | 2556 | 4ca6d51554db19cdb17895b25926a8fa372b9e287958038e9efe04f521d309f6 | OK | archive 757a00a（邮件附件未存储） |
| 10 | A00K31.lean | 2196 | 7f213048bed28ebfe31e04e0a03975349e0d2e942327b8fcfdfacea62f11d16f | OK | archive 757a00a（邮件附件未存储） |
| 11 | A00K32.lean | 3269 | e9e85ddab59128fb76c27614af0ab9236c8aaccb66a5c6669d8adebcbd251dc4 | OK | archive 757a00a（邮件附件未存储） |
| 12 | A00K32Window.lean | 4821 | 007ff8e5f9579902e9eb95137f2c321b29232f2310e87467d0350d780f6f59fd | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |
| 13 | A00MCChains.lean | 5379 | 4cf637acba8efe33db36f9cc6f1cc3b5b90f658f5bb20dcd4637a0d918b9a5ff | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |
| 14 | A00MCLift.lean | 4322 | 34cf1067a010f2dd575378521f70afcfa06974b548e8c51173e8c74cbb91f46b | OK | archive 757a00a（邮件附件未存储） |
| 15 | A00MCThreshold.lean | 3174 | 8a2de67a1734e747acca3b21377ef0f6e96a6bf4e4e6d88cfe5412e4ca406806 | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |
| 16 | A00MCWidth.lean | 2205 | 6f3fbfa5152f962fe1d3035e33d986b77813f1e79c2ba162a256ce1fc2a19a15 | OK | archive 757a00a（邮件附件未存储） |
| 17 | Intervals18.lean | 7909 | 841f9a343dd4fb69b2b97911375e85cb4cad13190d83fe8fbbfc70e063fe97b5 | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |
| 18 | Intervals19.lean | 5529 | a84bbc3e2ee4b9ac9a2ea6294cdfdb953bb82587db755115d68530424f998757 | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |
| 19 | Intervals20.lean | 9390 | 3f01ca8a239b55d8bfc5dc6c66e943a2cdb73e0bac12a58ea6c972042632b61e | OK | archive 757a00a；另与本机 /workspace/pt019-astra3/astra3-downloads/PT019-A00-LEAN-R2.zip 内同名档逐字节相同 |

sha256sum -c 结果：19/19 OK。

## 两遍编译

| # | 文件 | Run 1 exit | Run 2 exit | Run 1 | Run 2 | stdout 逐字节一致 | stderr 逐字节一致 |
|---|---|---|---|---|---|---|---|
| 1 | A00K22S1.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 2 | A00K23.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 3 | A00K24.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 4 | A00K25.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 5 | A00K26.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 6 | A00K27.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 7 | A00K28.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 8 | A00K29.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 9 | A00K30.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 10 | A00K31.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 11 | A00K32.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 12 | A00K32Window.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 13 | A00MCChains.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 14 | A00MCLift.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 15 | A00MCThreshold.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 16 | A00MCWidth.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 17 | Intervals18.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 18 | Intervals19.lean | 0 | 0 | PASS | PASS | 是 | 是 |
| 19 | Intervals20.lean | 0 | 0 | PASS | PASS | 是 | 是 |

两遍均 PASS：19/19。全部 stderr 为空。

编译输出中的非 #print axioms 行：仅 A00MCChains.lean 有一条 warning（原文见下该档），exit code 仍为 0。

sorryAx：未出现。出现的公理只有 propext、Classical.choice、Quot.sound，或无公理。

## #print axioms 原文（Run 1 stdout；Run 2 逐字节相同）

### A00K22S1.lean

~~~
'A00K22S1.gaps_add' depends on axioms: [propext, Quot.sound]
'A00K22S1.weighted' depends on axioms: [propext, Quot.sound]
'A00K22S1.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K22S1.equality_case' does not depend on any axioms
'A00K22S1.half_height' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K23.lean

~~~
'A00K23.square_gap' depends on axioms: [propext, Quot.sound]
'A00K23.split_bound' depends on axioms: [propext, Quot.sound]
'A00K23.same_row' depends on axioms: [propext, Quot.sound]
'A00K23.common_direction' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K24.lean

~~~
'A00K24.neighbours' depends on axioms: [propext, Quot.sound]
'A00K24.four_row' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K25.lean

~~~
'A00K25.half_forced' depends on axioms: [propext, Quot.sound]
'A00K25.both_tight' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K25.contact' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K26.lean

~~~
'A00K26.telescope' depends on axioms: [propext, Quot.sound]
'A00K26.closed_sum' depends on axioms: [propext, Quot.sound]
'A00K26.edge_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K26.unique_last' depends on axioms: [propext, Quot.sound]
~~~

### A00K27.lean

~~~
'A00K27.dot_shift' depends on axioms: [propext, Quot.sound]
'A00K27.normalize' depends on axioms: [propext, Quot.sound]
'A00K27.preserve' depends on axioms: [propext, Quot.sound]
'A00K27.common' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K28.lean

~~~
'A00K28.normalized_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K28.any_row_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K28.small_times' does not depend on any axioms
~~~

### A00K29.lean

~~~
'A00K29.same_winding' depends on axioms: [Quot.sound]
'A00K29.batch_01' does not depend on any axioms
'A00K29.batch_02' does not depend on any axioms
'A00K29.batch_03' does not depend on any axioms
'A00K29.batch_04' does not depend on any axioms
'A00K29.batch_05' does not depend on any axioms
'A00K29.batch_06' does not depend on any axioms
'A00K29.batch_07' does not depend on any axioms
'A00K29.batch_08' does not depend on any axioms
'A00K29.batch_09' does not depend on any axioms
'A00K29.batch_10' does not depend on any axioms
'A00K29.batch_11' does not depend on any axioms
'A00K29.batch_12' does not depend on any axioms
'A00K29.batch_13' does not depend on any axioms
'A00K29.batch_14' does not depend on any axioms
'A00K29.batch_15' does not depend on any axioms
'A00K29.batch_16' does not depend on any axioms
'A00K29.batch_17' does not depend on any axioms
'A00K29.batch_18' does not depend on any axioms
'A00K29.batch_19' does not depend on any axioms
'A00K29.batch_20' does not depend on any axioms
'A00K29.batch_21' does not depend on any axioms
'A00K29.batch_22' does not depend on any axioms
'A00K29.batch_23' does not depend on any axioms
'A00K29.batch_24' does not depend on any axioms
'A00K29.batch_25' does not depend on any axioms
'A00K29.batch_26' does not depend on any axioms
'A00K29.batch_27' does not depend on any axioms
'A00K29.batch_28' does not depend on any axioms
'A00K29.batch_29' does not depend on any axioms
'A00K29.batch_30' does not depend on any axioms
'A00K29.batch_31' does not depend on any axioms
'A00K29.batch_32' does not depend on any axioms
'A00K29.batch_33' does not depend on any axioms
'A00K29.batch_34' does not depend on any axioms
'A00K29.batch_35' does not depend on any axioms
'A00K29.batch_36' does not depend on any axioms
'A00K29.batch_37' does not depend on any axioms
'A00K29.batch_38' does not depend on any axioms
'A00K29.batch_39' does not depend on any axioms
'A00K29.batch_40' does not depend on any axioms
'A00K29.batch_41' does not depend on any axioms
'A00K29.batch_42' does not depend on any axioms
'A00K29.batch_43' does not depend on any axioms
'A00K29.batch_44' does not depend on any axioms
'A00K29.batch_45' does not depend on any axioms
'A00K29.batch_46' does not depend on any axioms
'A00K29.batch_47' does not depend on any axioms
'A00K29.batch_48' does not depend on any axioms
'A00K29.batch_49' does not depend on any axioms
'A00K29.batch_50' does not depend on any axioms
'A00K29.batch_51' does not depend on any axioms
'A00K29.batch_52' does not depend on any axioms
'A00K29.batch_53' does not depend on any axioms
'A00K29.batch_54' does not depend on any axioms
'A00K29.batch_55' does not depend on any axioms
'A00K29.batch_56' does not depend on any axioms
'A00K29.batch_57' does not depend on any axioms
'A00K29.batch_58' does not depend on any axioms
'A00K29.batch_59' does not depend on any axioms
'A00K29.batch_60' does not depend on any axioms
'A00K29.batch_61' does not depend on any axioms
'A00K29.batch_62' does not depend on any axioms
'A00K29.batch_63' does not depend on any axioms
'A00K29.batch_64' does not depend on any axioms
'A00K29.batch_65' does not depend on any axioms
'A00K29.batch_66' does not depend on any axioms
'A00K29.batch_67' does not depend on any axioms
'A00K29.batch_68' does not depend on any axioms
'A00K29.batch_69' does not depend on any axioms
~~~

### A00K30.lean

~~~
'A00K30.combine' does not depend on any axioms
'A00K30.mergeCheck1' does not depend on any axioms
'A00K30.mergeCheck2' does not depend on any axioms
'A00K30.mergeCheck3' does not depend on any axioms
'A00K30.mergeCheck4' does not depend on any axioms
'A00K30.mergeCheck5' does not depend on any axioms
'A00K30.mergeCheck6' does not depend on any axioms
'A00K30.mergeCheck7' does not depend on any axioms
'A00K30.mergeCheck8' does not depend on any axioms
'A00K30.complete_starts' does not depend on any axioms
~~~

### A00K31.lean

~~~
'A00K31.feedback' depends on axioms: [propext, Quot.sound]
'A00K31.error_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K31.strict_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K31.descend' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K32.lean

~~~
'A00K32.residual_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K32.d3_1' does not depend on any axioms
'A00K32.d3_2' does not depend on any axioms
'A00K32.d3_3' does not depend on any axioms
'A00K32.d3_4' does not depend on any axioms
'A00K32.d3_5' does not depend on any axioms
'A00K32.d3_6' does not depend on any axioms
'A00K32.d3_7' does not depend on any axioms
'A00K32.d3_8' does not depend on any axioms
'A00K32.d3_9' does not depend on any axioms
'A00K32.d3_10' does not depend on any axioms
'A00K32.d3_11' does not depend on any axioms
'A00K32.d3_12' does not depend on any axioms
'A00K32.d3_13' does not depend on any axioms
'A00K32.d3_14' does not depend on any axioms
'A00K32.d3_15' does not depend on any axioms
'A00K32.d3_16' does not depend on any axioms
'A00K32.controls' does not depend on any axioms
~~~

### A00K32Window.lean

~~~
'A00K32Window.central' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K32Window.window_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K32Window.multiple_min' depends on axioms: [propext, Quot.sound]
'A00K32Window.proper_divisor' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K32Window.shift_identity' depends on axioms: [propext, Quot.sound]
'A00K32Window.shift_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K32Window.neon_read' does not depend on any axioms
'A00K32Window.small_anchor' depends on axioms: [propext]
'A00K32Window.large_anchor' depends on axioms: [propext]
~~~

### A00MCChains.lean

~~~
A00MCChains.lean:16:28: warning: unused variable `hd`
note: this linter can be disabled with `set_option linter.unusedVariables false`
'A00MCChains.weaken' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.phases' depends on axioms: [propext, Quot.sound]
'A00MCChains.one_inner' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.both_safe' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.step' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.carry_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.carry' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.start' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCChains.two_chains' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00MCLift.lean

~~~
'A00MCLift.separated' depends on axioms: [propext, Quot.sound]
'A00MCLift.no_pair' depends on axioms: [propext, Quot.sound]
'A00MCLift.strip' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCLift.survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCLift.descend' does not depend on any axioms
~~~

### A00MCThreshold.lean

~~~
'A00MCThreshold.half_square' depends on axioms: [propext, Quot.sound]
'A00MCThreshold.floor_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCThreshold.threshold_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00MCThreshold.sum_floor' depends on axioms: [propext, Quot.sound]
'A00MCThreshold.blocked_step_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00MCWidth.lean

~~~
'A00MCWidth.budget_at' depends on axioms: [propext, Quot.sound]
'A00MCWidth.small_entry' depends on axioms: [propext, Quot.sound]
'A00MCWidth.good_digit' depends on axioms: [propext, Quot.sound]
'A00MCWidth.width_one' depends on axioms: [propext, Quot.sound]
~~~

### Intervals18.lean

~~~
'K18.masks1' depends on axioms: [propext, Classical.choice, Quot.sound]
'K18.masks2' depends on axioms: [propext, Classical.choice, Quot.sound]
'K18.masks3' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### Intervals19.lean

~~~
'K19.masks1' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### Intervals20.lean

~~~
'K20.masks1' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

日志：/workspace/pt019-rebuild19/logs/<文件>.run{1,2}.{stdout,stderr,exit}

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
