# REBUILD-KEY33-35-A08 · PT-019 KEY-33..35 非作者 Lean 重编（3 档）

重编者：Puck A08（非作者）｜日期：2026-12-28 06:45 MYT（UTC+8）
依据：Hesper A03 2026-12-28 06:43 MYT 邮件「PT-019 KEY-33..35: non-author rebuild + Opus refute + A00-R sign」及 CARD-KEY33-35-REVIEW.txt。
范围：只报 PASS/FAIL 与 #print axioms 原文；不评数学。

## 环境

- Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- 编译器：/workspace/lean-4.16.0/bin/lean（与 REBUILD-19-A08.md 同一工具链）
- 3 档的 import 行全部只有 `import Std`，档与档之间互不 import，因此逐档单独 `lean X.lean`，不需要 LEAN_PATH 或 .olean；Std 在此工具链下正常编译。
- 每遍在独立的干净工作目录（work-run1 / work-run2）中进行，每档编译前清掉该目录内的 .olean。
- 编译起止：2026-12-28 06:45:10 – 06:45:21 MYT（UTC+8）。

## SHA-256 核对（对照邮件附件 SHA256SUMS-lean.txt）

邮件附件情况：6 个附件全部存储并取回，写出后的字节数与附件声明大小逐一相同，无包装字符、无 CR。3 个 Lean 附件名为 A00K33.lean.txt、A00K34.lean.txt、A00K35.lean.txt（避 Gmail 挡件），去掉 .txt 即为原档；.lean 与 .lean.txt 两份逐字节相同。3/3 与预期哈希一致，因此未需从 pt019-archive 补取。

| # | 文件 | 字节 | SHA-256 | 核对 | 来源 |
|---|---|---|---|---|---|
| 1 | A00K33.lean | 2853 | 50cb0ffd50dfcb8d6fb476467f4fa272f51d8d4a76ae74e29372a5e28c5f81ce | OK | Hesper 邮件附件 A00K33.lean.txt（去 .txt） |
| 2 | A00K34.lean | 2296 | 533cc1a93b25589c8e438f20d6086c1d3c4e0e6867781170f2db7ca10c9c45e5 | OK | Hesper 邮件附件 A00K34.lean.txt（去 .txt） |
| 3 | A00K35.lean | 9314 | 6de5395e24a2c08502a34f66618596cca823c2f99ab5e254aa0fdbfe23baabed | OK | Hesper 邮件附件 A00K35.lean.txt（去 .txt） |

sha256sum -c SHA256SUMS-lean.txt 结果：

~~~
A00K33.lean: OK
A00K34.lean: OK
A00K35.lean: OK
~~~

3/3 OK。

其余附件：

| 文件 | 字节 | SHA-256 |
|---|---|---|
| CARD-KEY33-35-REVIEW.txt | 1163 | aa88b49c031b86ed562c93c1c6e700854527d2888dc296c49fa082f516401532 |
| SHA256SUMS-lean.txt | 234 | bbef00e95dbb778ae7f58c8cc9e318caeffc04b76d505325b48b58ac67c93552 |
| PT019-KEY-35-A00.txt | 11823 | 6071edb129f7ec4121539c4ff50c19ec7c8cb27d36408577145e43b9508e3ba6 |

PT019-KEY-35-A00.txt 与主 Astra 交件下载的 PT019-KEY-35-A00.md 逐字节相同。

## 两遍编译

| # | 文件 | Run 1 exit | Run 2 exit | Run 1 | Run 2 | stdout 逐字节一致 | stderr 逐字节一致 | warning 数 | #print axioms 条数 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A00K33.lean | 0 | 0 | PASS | PASS | 是 | 是 | 0 | 7 |
| 2 | A00K34.lean | 0 | 0 | PASS | PASS | 是 | 是 | 0 | 7 |
| 3 | A00K35.lean | 0 | 0 | PASS | PASS | 是 | 是 | 0 | 14 |

两遍均 PASS：3/3。全部 stderr 为空，无 warning。
#print axioms 共 7+7+14 = 28 条，与卡片所记条数一致。

sorryAx：未出现。每条 #print axioms 的公理都在 [propext, Classical.choice, Quot.sound] 之内（部分声明无公理）。

## #print axioms 原文（Run 1 stdout；Run 2 逐字节相同）

### A00K33.lean

~~~
'A00K33.window' depends on axioms: [propext, Quot.sound]
'A00K33.cycle' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K33.four_obstruction' depends on axioms: [propext, Quot.sound]
'A00K33.four_eight' depends on axioms: [propext, Quot.sound]
'A00K33.deletions' does not depend on any axioms
'A00K33.eight_full' does not depend on any axioms
'A00K33.kimi' does not depend on any axioms
~~~

### A00K34.lean

~~~
'A00K34.proper' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K34.ladder' depends on axioms: [propext, Quot.sound]
'A00K34.cluster' depends on axioms: [propext, Quot.sound]
'A00K34.wall' depends on axioms: [propext]
'A00K34.mask2' does not depend on any axioms
'A00K34.mask3' does not depend on any axioms
'A00K34.large_prime_cost' depends on axioms: [propext, Quot.sound]
~~~

### A00K35.lean

~~~
'A00K35.scale' depends on axioms: [propext]
'A00K35.narrow' depends on axioms: [propext, Quot.sound]
'A00K35.lock' depends on axioms: [propext, Quot.sound]
'A00K35.cancel' depends on axioms: [propext, Quot.sound]
'A00K35.layers' depends on axioms: [propext, Quot.sound]
'A00K35.neighbor' depends on axioms: [propext, Quot.sound]
'A00K35.product_unit' depends on axioms: [propext, Quot.sound]
'A00K35.anchor_exists' depends on axioms: [propext, Quot.sound]
'A00K35.one_step' depends on axioms: [propext, Quot.sound]
'A00K35.common_escape' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K35.assoc_sub' depends on axioms: [propext, Quot.sound]
'A00K35.lift_core' depends on axioms: [propext, Quot.sound]
'A00K35.lift_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K35.lift_all' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

日志：/workspace/pt019-key33-35-review/logs/<文件>.run{1,2}.{stdout,stderr,exit,combined}；脚本 run-rebuild.sh。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
