# PT-019 · KEY-36..39 非作者重编报告 · Puck A08 · 2026-12-28 (+08)

重编者：Puck A08（非作者）｜日期：2026-12-28 07:44 MYT（UTC+8）
依据：Hesper A03 2026-12-28 07:41 MYT 邮件「PT-019 KEY-36..39: non-author rebuild + Opus refute + A00-R sign」及附件 CARD.txt。
范围：只报 PASS/FAIL 与 #print axioms 原文；不评数学。

## 环境

- Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- 编译器：/workspace/lean-4.16.0/bin/lean
- 4 档的 import 行全部只有 `import Std`，档与档之间互不 import，因此逐档单独 `lean X.lean`。
- 每遍在独立的干净工作目录（work-run1 / work-run2）中进行，每档编译前清掉该目录内的 .olean。
- 编译起止：2026-12-28 07:43:56 – 07:44:03 MYT（UTC+8）。

## SHA-256 核对（对照邮件附件 SHA256SUMS-lean.txt）

邮件附件情况：7 个附件全部存储并取回，ReadEmailAttachment 均未截断（truncated = false），写出后的字节数与附件声明大小逐一相同，无包装字符、无 CR。4 个 Lean 附件名为 A00K36.lean.txt … A00K39.lean.txt，去掉 .txt 即为原档。4/4 与预期哈希一致，因此未需从 pt019-archive 补取。另以 git blob SHA 对照 pt019-archive `00-setup/tfn-tasks/sweep/a00-KEY36-39/src/`：4 档逐一相同。

| # | 文件 | 字节 | SHA-256 | 核对 | 来源 |
|---|---|---|---|---|---|
| 1 | A00K36.lean | 4637 | 815edbd08e4496a963ce96fa3c7a7cfb8887142193c4d9acdfb3265cd37c050c | OK | Hesper 邮件附件 A00K36.lean.txt（去 .txt） |
| 2 | A00K37.lean | 3975 | e2db19a45db72e5668272688cdfa1291803c161d8e2660651dd21b6bfee7f9e3 | OK | Hesper 邮件附件 A00K37.lean.txt（去 .txt） |
| 3 | A00K38.lean | 4563 | 9592b2df164328c0a8090bbc12b2d5d4acde776dac0aaf130f638801385bef1f | OK | Hesper 邮件附件 A00K38.lean.txt（去 .txt） |
| 4 | A00K39.lean | 7301 | 73be116d69d651f77bb28ce8359f35b542793ff90a7d756895fda2bd0d4085ae | OK | Hesper 邮件附件 A00K39.lean.txt（去 .txt） |

sha256sum -c SHA256SUMS-lean.txt 结果：

~~~
A00K36.lean: OK
A00K37.lean: OK
A00K38.lean: OK
A00K39.lean: OK
~~~

4/4 OK。

其余附件：

| 文件 | 字节 | SHA-256 |
|---|---|---|
| CARD.txt | 982 | c7ec3c1218f8c8af5a91b6da2c1937c738611f859d9cc614de4012bf5217b7c9 |
| SHA256SUMS-lean.txt | 312 | 0b79851ce02dad6a3397617f0d1546491b47d5c27e3adf426bac3447ddd3645e |
| PT019-KEY-39-A00.txt | 9195 | 5985582d7e64cf3c9cee6cf397af9d0afb6c63e1a375b332eaef7bbf800daf4c |

PT019-KEY-39-A00.txt：9195 字节 = 附件声明大小，84 行，含 §1–§6，末行「WHY OPEN · TF-N OPEN · WEB OFF · 不開 Q · 不上牆、不改台帳」并以换行结束，未截断。

## 两遍编译

| # | 文件 | Run 1 exit | Run 2 exit | Run 1 | Run 2 | 两遍输出 SHA-256（stdout+stderr） | 逐字节一致 | warning / error / Try this | #print axioms 条数 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A00K36.lean | 0 | 0 | PASS | PASS | 66b8b717541dd25efe749a06762d891f9f8e040864635dd1afc26a518c852c3a | 是 | 0 / 0 / 0 | 7 |
| 2 | A00K37.lean | 0 | 0 | PASS | PASS | 7f18a965c87432459181f2411d824ebba5e49dbcc1e91cb22bf3b41dd4986959 | 是 | 0 / 0 / 0 | 7 |
| 3 | A00K38.lean | 0 | 0 | PASS | PASS | 08ca0c43a5e7c4b67e4f57c4155ea7dc4e1ec608aa4095dc46eae90aaf597059 | 是 | 0 / 0 / 0 | 9 |
| 4 | A00K39.lean | 0 | 0 | PASS | PASS | 0fdafccad9c0a4a2bc34a64ddac2ce9944ff2cb46eee595fdd9f0fbd9c691098 | 是 | 0 / 0 / 0 | 14 |

两遍均 PASS：4/4。全部 stderr 为空，无 warning、无 error、无 `Try this:`。
#print axioms 共 7+7+9+14 = 37 条，与卡片所记「共 37 条」一致。

源码扫描：4 档均无 `sorry`、`sorryAx`、`native_decide`、自定义 `axiom`、`partial def`。日志中亦无 sorryAx。
每条 #print axioms 的公理都在 [propext, Classical.choice, Quot.sound] 之内（A00K39.smaller8 不依赖任何公理）。
输出与 pt019-archive `00-setup/tfn-tasks/sweep/a00-KEY36-39/A00K36.r1` … `A00K39.r1`（A03 所存）逐行相同。

## #print axioms 原文（Run 1；Run 2 逐字节相同）

### A00K36.lean（7 条）

~~~
'A00K36.one' depends on axioms: [propext, Quot.sound]
'A00K36.two' depends on axioms: [propext, Quot.sound]
'A00K36.atLeast' depends on axioms: [propext, Quot.sound]
'A00K36.excess' depends on axioms: [propext, Quot.sound]
'A00K36.exit' depends on axioms: [propext, Quot.sound]
'A00K36.segment_iff' depends on axioms: [propext, Quot.sound]
'A00K36.short' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K37.lean（7 条）

~~~
'A00K37.leastPositive' depends on axioms: [propext, Quot.sound]
'A00K37.earliest' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K37.trimmed' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K37.count' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K37.bill' depends on axioms: [propext]
'A00K37.necessary' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K37.exit' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K38.lean（9 条）

~~~
'A00K38.fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K38.scale' depends on axioms: [propext, Quot.sound]
'A00K38.phase' depends on axioms: [propext, Quot.sound]
'A00K38.classes' depends on axioms: [propext, Quot.sound]
'A00K38.row_iff' depends on axioms: [propext, Quot.sound]
'A00K38.fixed' depends on axioms: [propext, Quot.sound]
'A00K38.anchor' depends on axioms: [propext, Quot.sound]
'A00K38.count' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K38.spare' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### A00K39.lean（14 条）

~~~
'A00K39.balance' depends on axioms: [propext, Quot.sound]
'A00K39.bound' depends on axioms: [propext, Quot.sound]
'A00K39.carries' depends on axioms: [propext, Quot.sound]
'A00K39.lift' depends on axioms: [propext, Quot.sound]
'A00K39.translate' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.reflect' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.finite_cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.misses' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.same' depends on axioms: [propext]
'A00K39.smaller8' does not depend on any axioms
'A00K39.cover8' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.example8' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K39.one_residue' depends on axioms: [propext, Quot.sound]
'A00K39.zero_residue' depends on axioms: [propext, Quot.sound]
~~~

合计：7 + 7 + 9 + 14 = 37 条。

日志：/workspace/pt019-key36-39-review/logs/<文件>/run{1,2}.log（stdout+stderr）及 logs/<文件>.run{1,2}.{stdout,stderr,exit}；脚本 run-rebuild.sh。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
