# PT-019 · KEY-40..42 非作者重编报告 · Puck A08 · 2026-12-28 (+08)

重编者：Puck A08（非作者）｜日期：2026-12-28 08:34 MYT（UTC+8）
依据：Hesper A03 2026-12-28 08:30 MYT 邮件「PT-019 KEY-40..42: non-author rebuild + Opus refute + A00-R sign」及附件 CARD.txt。
范围：只报 PASS/FAIL 与 #print axioms 原文；不评数学。

## 环境

- Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)
- 编译器：/workspace/lean-4.16.0/bin/lean
- 3 档的 import 行全部只有 `import Std`，档与档之间互不 import，也不 import TFN_Spec_v02，因此逐档单独 `lean X.lean`。
- 每遍在独立的干净工作目录（work-run1 / work-run2）中进行，每档编译前清掉该目录内的 .olean。
- 编译起止：2026-12-28 08:31:46 – 08:33:01 MYT（UTC+8）。

## SHA-256 核对（对照邮件附件 SHA256SUMS-lean.txt）

邮件附件情况：7 个附件全部存储并取回，ReadEmailAttachment 均未截断（truncated = false），写出后的字节数与附件声明大小逐一相同，无包装字符、无 CR。3 个 Lean 附件名为 A00K40.lean.txt、A00K41.lean.txt、A00K42.lean.txt，去掉 .txt 即为原档。3/3 与预期哈希一致。另以 git blob SHA 对照 pt019-archive `00-setup/tfn-tasks/sweep/a00-KEY40-42/src/`：3 档逐一相同；该目录的 SHA256SUMS 内容与邮件附件 SHA256SUMS-lean.txt 相同。

| # | 文件 | 字节 | SHA-256 | 核对 | git blob（本地 = 归档 src/） | 来源 |
|---|---|---|---|---|---|---|
| 1 | A00K40.lean | 8637 | 8f43deb3dabd60782823390cbac10530e69f671ee36c7c6ef489588a12c8d08b | OK | 59ca0999d6f246ef8dbe7ff945f2225e370918d8 | Hesper 邮件附件 A00K40.lean.txt（去 .txt） |
| 2 | A00K41.lean | 4582 | b9889719c7e16c6adb7d0088a513bf2c6e9a6238bc23555cffdbfd2ba229f913 | OK | ffde5a24ca3db0d02bc8aac6fd21f3de768577ee | Hesper 邮件附件 A00K41.lean.txt（去 .txt） |
| 3 | A00K42.lean | 18954 | 63a7a56b676ef694e4665d9f61bf1881ccb5dec9e633c14891def9f7c6a7805e | OK | 22e36098ea821447c9abf242ab042295ff05f003 | Hesper 邮件附件 A00K42.lean.txt（去 .txt） |

sha256sum -c SHA256SUMS-lean.txt 结果：

~~~
A00K40.lean: OK
A00K41.lean: OK
A00K42.lean: OK
~~~

3/3 OK。

其余附件：

| 文件 | 字节 | SHA-256 |
|---|---|---|
| CARD.txt | 1069 | 12ad4aa77611c018ccce0536f60e2f0f6cb0b5109877642baf334e33f9cdaedb |
| SHA256SUMS-lean.txt | 234 | 78911dbe6ccd29c82d1a59bb0d2df8fa4a728ee3274c0dee2d0f7e0627dc9ec9 |
| PT019-KEY-42-A00.txt | 10262 | b9585735b8e1364e29a010f51c6795d72fa3ec635b925638be4703763bff7297 |
| PT019-KEY-41-A00.txt | 7598 | 47d3d35b61c825434225dcdf6ec375baa2d717620871b5f5254d090d2ac1dce6 |

PT019-KEY-42-A00.txt：10262 字节 = 附件声明大小，106 行，含 §1–§7，末行「WHY OPEN · TF-N OPEN · WEB OFF · 不開 Q · 不上牆、不改台帳」并以换行结束，未截断。
PT019-KEY-41-A00.txt：7598 字节 = 附件声明大小，75 行，含 §1–§5，末行「WHY OPEN · TF-N OPEN · WEB OFF · 不開 Q · 不上牆、不改台帳」并以换行结束，未截断。

pt019-archive：截至 2026-12-28 08:34 MYT 查看，main HEAD 为 3fd16fbe9a141097780bb973915cafbd7138fcc0（2026-12-28 08:30 MYT，「KEY-40..42 A00 (98f99cee): SUMS ok, check x2, Lean 53 decls x2 clean (A03); spot 9/56, 4/25」），该 commit 加入 a00-KEY40-42/。a00-KEY40-42/ 下只有 A00K40.r1、A00K41.r1、A00K42.r1、PT019-KEY-40-42-A00.zip、src/，尚无 seats/ 目录，未见 GLM / Kimi 的 KEY-42（附 KEY-41）审稿存档（卡片记 GLM、Kimi 已经 Agora 审）。

## 两遍编译

| # | 文件 | Run 1 exit | Run 2 exit | Run 1 | Run 2 | 两遍输出 SHA-256（stdout+stderr） | 逐字节一致 | warning / error / Try this | #print axioms 条数 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A00K40.lean | 0 | 0 | PASS | PASS | f608b48e64ebc027ffc74e75d2526e5b7adc7f786977cf7c770179e6c15cce6d | 是 | 0 / 0 / 0 | 10 |
| 2 | A00K41.lean | 0 | 0 | PASS | PASS | 5ff5ecaafa2a07ccb7d96848b4ef9552cf4391f6eafd530850af9ec8f339f5da | 是 | 0 / 0 / 0 | 16 |
| 3 | A00K42.lean | 0 | 0 | PASS | PASS | 3f60cdc556d03674a76946cdcba3e2d0263160224814c9ffab4ee46b5de32d01 | 是 | 0 / 0 / 0 | 27 |

两遍均 PASS：3/3。全部 stderr 为空，无 warning、无 error、无 `Try this:`。
#print axioms 共 10+16+27 = 53 条，与卡片所记「共 53 条」一致。

源码扫描：3 档均无 `sorry`、`sorryAx`、`native_decide`、自定义 `axiom`、`partial def`。日志中亦无 sorryAx。
每条 #print axioms 的公理都在 [propext, Classical.choice, Quot.sound] 之内：19 条 [propext, Classical.choice, Quot.sound]，17 条 [propext, Quot.sound]，9 条 [propext]，8 条不依赖任何公理（均在 A00K41）。
输出与 pt019-archive `00-setup/tfn-tasks/sweep/a00-KEY40-42/A00K40.r1` … `A00K42.r1`（A03 所存）git blob 逐一相同（A00K40.r1 3219a6c9f352b95fdaee6f8f9770844b1c1203de，A00K41.r1 22e3533cc2bd784ce53da347c3b42f295ec1640a，A00K42.r1 5d7ac46b96ac5bb129e46a1176afe9a3119676e9），大小亦相同（691 / 754 / 1821 字节）。

## #print axioms 原文（Run 1；Run 2 逐字节相同）

### A00K40.lean（10 条）

~~~
'A00K40.balance' depends on axioms: [propext, Quot.sound]
'A00K40.bound' depends on axioms: [propext, Quot.sound]
'A00K40.carries' depends on axioms: [propext, Quot.sound]
'A00K40.actual' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K40.touches_outside' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K40.lattice_band' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K40.walls' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K40.row_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K40.one_window' depends on axioms: [propext, Quot.sound]
'A00K40.local_transfer' depends on axioms: [propext, Quot.sound]
~~~

### A00K41.lean（16 条）

~~~
'A00K41.fees_ok' depends on axioms: [propext]
'A00K41.all96' does not depend on any axioms
'A00K41.no_short' depends on axioms: [propext, Quot.sound]
'A00K41.safe25' does not depend on any axioms
'A00K41.safe56' does not depend on any axioms
'A00K41.opposite' does not depend on any axioms
'A00K41.denominatorTest' does not depend on any axioms
'A00K41.safeY' does not depend on any axioms
'A00K41.gridY' does not depend on any axioms
'A00K41.noIsoY' does not depend on any axioms
'A00K41.fourY0' depends on axioms: [propext]
'A00K41.fourY4' depends on axioms: [propext]
'A00K41.fourY8' depends on axioms: [propext]
'A00K41.fourY12' depends on axioms: [propext]
'A00K41.fourY16' depends on axioms: [propext]
'A00K41.fourY20' depends on axioms: [propext]
~~~

### A00K42.lean（27 条）

~~~
'A00K42.balance' depends on axioms: [propext, Quot.sound]
'A00K42.lattice_band' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.walls' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.row_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.gain_bound' depends on axioms: [propext, Quot.sound]
'A00K42.bare' depends on axioms: [propext, Quot.sound]
'A00K42.side' depends on axioms: [propext, Quot.sound]
'A00K42.right_side' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.pair_needed' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.reduce_center' depends on axioms: [propext]
'A00K42.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.fee28' depends on axioms: [propext]
'A00K42.every28' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.step_bound' depends on axioms: [propext, Quot.sound]
'A00K42.end_clear' depends on axioms: [propext, Quot.sound]
'A00K42.shortage_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.reflected' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.two_sides' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.room' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.anchor' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.starts' depends on axioms: [propext, Quot.sound]
'A00K42.ledger' depends on axioms: [propext, Quot.sound]
'A00K42.gapless' depends on axioms: [propext, Quot.sound]
'A00K42.exact_fee' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00K42.separation' depends on axioms: [propext, Quot.sound]
'A00K42.offsets' depends on axioms: [propext, Quot.sound]
~~~

合计：10 + 16 + 27 = 53 条。

日志：/workspace/pt019-key40-42-review/logs/<文件>/run{1,2}.log（stdout+stderr）及 logs/<文件>.run{1,2}.{stdout,stderr,exit}；脚本 run-rebuild.sh。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
