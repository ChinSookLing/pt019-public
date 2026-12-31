# PT-019 · 奇偶分层试验（Parity）非作者 Lean 4.16.0 双编记录（A08 Puck）

- 时间：2026-12-28 14:26 MYT (UTC+8)
- 核验者：Puck（A08，非作者）
- 任务来源：Hesper A03 2026-12-28 14:23 MYT 邮件「PT-019 Parity test: rebuild + Opus + A00-R」，审核卡第 1 项「Bill/Puck：非作者重编 Parity.lean（两遍）」
- 工具链：Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)（/home/box/.elan/toolchains/leanprover--lean4---v4.16.0/bin/lean，二进制 SHA-256 c1156e9f4acc159b36e18edf02b9dd8b1b6babdef6461c9c81851378ac854929）
- 依赖：Parity.lean 只 import TFN_Spec_v02；TFN_Spec_v02.lean 无 import，只用 Lean 4 核心，不依赖 Std / Mathlib。编译方式照包内 replay.py：每个干净目录内先编 TFN_Spec_v02，再以 LEAN_PATH=. 编 Parity。

## 来源与输入

- 私库 ChinSookLing/pt019-archive main，路径 00-setup/tfn-tasks/sweep/parity/：该目录只有一个文件 PT019-PARITY-A00.zip（git blob a1ff106f87e88740867e87fcb6fc21591a00d5ac）。
- 加入该路径的提交：6ee84a76c0bf4c5ffb08e6b970d1ac1f20d0d590（Hesper，2026-12-28 14:21 MYT，「Parity test A00 (8b803685): SUMS, replay (JS x2, Py, Lean x2) OK; …」）。其后 main 的 d45c9aab、8e957e00 未再改动此路径。
- src/PT019-PARITY-A00.zip：65674 B，SHA-256 8b8036853f452830e36dbafab6afb3b079cab27043a545a2df7240272e8f0bdc（前 8 位 8b803685，与审核卡一致）
- 包内 SHA256SUMS：12/12 OK（rc=0）

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| PT019-PARITY-A00.md | 4905 | eb9661ed049b7b14f8dd7b27ecaaabafb2d00c40b45fc4c7f5308ba2d69d16cc |
| Parity.lean | 3138 | cf4d9ec32d6b1eed04d49cde81fcaf9d9cd19778d08805758d02c966fcdd5acb |
| SHA256SUMS | 942 | 96ac1c27e97bc90210073619ebb941038e871fa78789d485176f731e818f044b |
| TFN_Spec_v02.lean | 7066 | f975eac95dd52ac1f3ad844154c4ef5183aae5334b8c4ecb024268f41b828fee |
| check.js | 2267 | 90975b369097bfbc66a48f3ecf07c4c001f222a775e3fac9fe4bcd9064eb1e99 |
| cross.py | 1393 | 2fe90f87baa3206f46cb913d01ed89a42c594309c10cc1e95d0bd17c4e3b3991 |
| expected.json | 10893 | a4de971105df7254e31e2cc965c1187724157a6a65f560294195d8b5a1ffa284 |
| lean-toolchain | 25 | b3f7d43e005c36e7980721171c8809899ec3c0bc338f35568f54606beb7149a8 |
| lean.log | 626 | 867591c78b1d8555f75ac0a6052802e08da99f5637f3e999250cd11e2d0e6e2b |
| opus_all.txt | 410244 | e91751f33da34b8d034195d7398c1410524df22aed0d1672cbd126f479738bff |
| replay.py | 1077 | 07b1f53e8026541097f4ade9cd755f6bbd7ebb4c5796b22e1dfbe6476d6514ce |
| spec.log | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| tables.json | 1187 | eee0e1c06312a2af7b8c9924af396703674db893cd4aef763590c7ef92f56d00 |

邮件附件（ReadEmailAttachment 直接返回文本，无包装前缀；字节数与预期一致）：

- CARD.txt：722 B（预期 722 B），SHA-256 bad1258dab73871c4f10d34787bfe097a22e6618c68470aac178ffd57f6f6f09
- PT019-PARITY-A00.txt：4905 B（预期 4905 B），SHA-256 eb9661ed049b7b14f8dd7b27ecaaabafb2d00c40b45fc4c7f5308ba2d69d16cc，与包内 PT019-PARITY-A00.md 逐字节相同（cmp 一致）

作者源码未改动：两遍编译目录中的 TFN_Spec_v02.lean、Parity.lean 与包内原档 SHA-256 相同。

## 双编结果

| Run | 目录 | 模块 | 命令 | rc | 耗时 (s) | stdout B | stderr B | 警告 | Try this: | stdout = 作者日志 | .olean B | .olean SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| 1 | build/run1 | TFN_Spec_v02 | LEAN_PATH=. lean -o TFN_Spec_v02.olean TFN_Spec_v02.lean | 0 | 0.81 | 0 | 0 | 0 | 0 | YES（spec.log） | 972072 | 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0 |
| 1 | build/run1 | Parity | LEAN_PATH=. lean -o Parity.olean Parity.lean | 0 | 0.824 | 626 | 0 | 0 | 0 | YES（lean.log） | 454536 | 4126709c27a612f263b3329dda00b13d45d6bfb30b49a918e9e21ca702293644 |
| 2 | build/run2 | TFN_Spec_v02 | LEAN_PATH=. lean -o TFN_Spec_v02.olean TFN_Spec_v02.lean | 0 | 0.8 | 0 | 0 | 0 | 0 | YES（spec.log） | 972072 | 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0 |
| 2 | build/run2 | Parity | LEAN_PATH=. lean -o Parity.olean Parity.lean | 0 | 0.801 | 626 | 0 | 0 | 0 | YES（lean.log） | 454536 | 4126709c27a612f263b3329dda00b13d45d6bfb30b49a918e9e21ca702293644 |

- Parity.olean：Run 1 4126709c27a612f263b3329dda00b13d45d6bfb30b49a918e9e21ca702293644，Run 2 4126709c27a612f263b3329dda00b13d45d6bfb30b49a918e9e21ca702293644 → 逐字节一致
- TFN_Spec_v02.olean：Run 1 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0，Run 2 5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0 → 逐字节一致
- 包内没有附带 .olean，故无作者 .olean 可比；作者 lean.log（11 行 #print axioms）与两遍 Parity stdout 逐字节相同，作者 spec.log 为空，与两遍 TFN_Spec_v02 stdout 相同。
- 警告：0；Try this:：0；error：0；sorryAx：0。

**结论：PASS**（两遍 rc=0，0 警告，.olean 两遍逐字节一致）。

## 禁用词静态扫描

对 Parity.lean 与依赖档 TFN_Spec_v02.lean 扫描；「原文」为逐行子串匹配，「代码」为去掉嵌套块注释、行注释与字符串字面量后的匹配。

| 文件 | 词 | 原文命中 | 代码命中 |
|---|---|---:|---:|
| Parity.lean | sorry | 0 | 0 |
| Parity.lean | admit | 0 | 0 |
| Parity.lean | native_decide | 0 | 0 |
| Parity.lean | axiom | 0 | 0 |
| Parity.lean | partial def | 0 | 0 |
| Parity.lean | unsafe | 0 | 0 |
| Parity.lean | implemented_by | 0 | 0 |
| Parity.lean | extern | 0 | 0 |
| TFN_Spec_v02.lean | sorry | 0 | 0 |
| TFN_Spec_v02.lean | admit | 0 | 0 |
| TFN_Spec_v02.lean | native_decide | 0 | 0 |
| TFN_Spec_v02.lean | axiom | 0 | 0 |
| TFN_Spec_v02.lean | partial def | 0 | 0 |
| TFN_Spec_v02.lean | unsafe | 0 | 0 |
| TFN_Spec_v02.lean | implemented_by | 0 | 0 |
| TFN_Spec_v02.lean | extern | 0 | 0 |

全部为 0。

## #print axioms（独立检查档）

另建干净目录 build/axrun1、build/axrun2，放入 Run 1 的两个 .olean 与源档，编译独立检查档 AxiomCheck.lean（import Parity，对 Parity.lean 中声明的全部 10 个 def 与 11 个 theorem 逐一 #print axioms）。两次 rc=0，输出逐字节一致：

~~~
'PT019.Parity.dist' does not depend on any axioms
'PT019.Parity.good' does not depend on any axioms
'PT019.Parity.shift' depends on axioms: [propext, Quot.sound]
'PT019.Parity.oneOdd' depends on axioms: [propext, Quot.sound]
'PT019.Parity.shortDen' depends on axioms: [propext, Quot.sound]
'PT019.Parity.lo' does not depend on any axioms
'PT019.Parity.hit_lo' does not depend on any axioms
'PT019.Parity.hi' does not depend on any axioms
'PT019.Parity.hit_hi' does not depend on any axioms
'PT019.Parity.third' does not depend on any axioms
'PT019.Parity.hit_third' does not depend on any axioms
'PT019.Parity.OEO_A' does not depend on any axioms
'PT019.Parity.hit_OEO_A' does not depend on any axioms
'PT019.Parity.OEO_B' does not depend on any axioms
'PT019.Parity.hit_OEO_B' does not depend on any axioms
'PT019.Parity.standard6' does not depend on any axioms
'PT019.Parity.hit_standard6' does not depend on any axioms
'PT019.Parity.Kimi' does not depend on any axioms
'PT019.Parity.hit_Kimi' does not depend on any axioms
'PT019.Parity.Neon' does not depend on any axioms
'PT019.Parity.hit_Neon' does not depend on any axioms
~~~

Parity.lean 自带的 11 行 #print axioms（编译 stdout）与上表对应 11 个 theorem 一致，并与作者 lean.log 逐字节相同：

~~~
'PT019.Parity.shift' depends on axioms: [propext, Quot.sound]
'PT019.Parity.oneOdd' depends on axioms: [propext, Quot.sound]
'PT019.Parity.shortDen' depends on axioms: [propext, Quot.sound]
'PT019.Parity.hit_lo' does not depend on any axioms
'PT019.Parity.hit_hi' does not depend on any axioms
'PT019.Parity.hit_third' does not depend on any axioms
'PT019.Parity.hit_OEO_A' does not depend on any axioms
'PT019.Parity.hit_OEO_B' does not depend on any axioms
'PT019.Parity.hit_standard6' does not depend on any axioms
'PT019.Parity.hit_Kimi' does not depend on any axioms
'PT019.Parity.hit_Neon' does not depend on any axioms
~~~

## 全环境公理审计

用审计辅助档 Audit.lean（A08 自写，非作者代码，Lean.collectAxioms）列出 Parity 与 TFN_Spec_v02 两个模块中全部非内部常量。两次运行 rc=0，输出逐字节一致。

- Parity：37 个常量（def 10、theorem 27，含 8 个输入 def 自动生成的 proof_1/proof_2）；34 个无公理，3 个依赖 [propext, Quot.sound]；非标准公理 0；自定义 axiom 声明 0。
- TFN_Spec_v02：103 个常量；非标准公理 0；自定义 axiom 声明 0。

完整审计输出：

~~~
AUDIT_ROWS	140
AUDIT	Parity	PT019.Parity.Kimi	def	[]
AUDIT	Parity	PT019.Parity.Kimi.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.Kimi.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.Neon	def	[]
AUDIT	Parity	PT019.Parity.Neon.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.Neon.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.OEO_A	def	[]
AUDIT	Parity	PT019.Parity.OEO_A.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.OEO_A.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.OEO_B	def	[]
AUDIT	Parity	PT019.Parity.OEO_B.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.OEO_B.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.dist	def	[]
AUDIT	Parity	PT019.Parity.good	def	[]
AUDIT	Parity	PT019.Parity.hi	def	[]
AUDIT	Parity	PT019.Parity.hi.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.hi.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.hit_Kimi	theorem	[]
AUDIT	Parity	PT019.Parity.hit_Neon	theorem	[]
AUDIT	Parity	PT019.Parity.hit_OEO_A	theorem	[]
AUDIT	Parity	PT019.Parity.hit_OEO_B	theorem	[]
AUDIT	Parity	PT019.Parity.hit_hi	theorem	[]
AUDIT	Parity	PT019.Parity.hit_lo	theorem	[]
AUDIT	Parity	PT019.Parity.hit_standard6	theorem	[]
AUDIT	Parity	PT019.Parity.hit_third	theorem	[]
AUDIT	Parity	PT019.Parity.lo	def	[]
AUDIT	Parity	PT019.Parity.lo.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.lo.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.oneOdd	theorem	[propext, Quot.sound]
AUDIT	Parity	PT019.Parity.shift	theorem	[propext, Quot.sound]
AUDIT	Parity	PT019.Parity.shortDen	theorem	[propext, Quot.sound]
AUDIT	Parity	PT019.Parity.standard6	def	[]
AUDIT	Parity	PT019.Parity.standard6.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.standard6.proof_2	theorem	[]
AUDIT	Parity	PT019.Parity.third	def	[]
AUDIT	Parity	PT019.Parity.third.proof_1	theorem	[]
AUDIT	Parity	PT019.Parity.third.proof_2	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Accept	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.D12a	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.D12b	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.I2	def	[propext, Quot.sound]
AUDIT	TFN_Spec_v02	PT019Spec.I2.proof_1	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.I2.proof_2	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.I2.proof_3	theorem	[propext, Quot.sound]
AUDIT	TFN_Spec_v02	PT019Spec.Input	inductive	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.N	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.casesOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.hN	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.hlen	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.hnz	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.mk	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.mk.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.mk.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Input.mk.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.noConfusion	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.noConfusionType	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.rec	rec	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.recOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Input.v	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr	inductive	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.add	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.add.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.add.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.add.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.casesOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.const	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.const.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.const.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.const.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.divmod	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.divmod.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.divmod.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.divmod.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.halt	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.halt.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jlt	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jlt.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jlt.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jlt.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jmp	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jmp.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jmp.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.jmp.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.load	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.load.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.load.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.load.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.mul	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.mul.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.mul.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.mul.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.noConfusion	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.noConfusionType	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.rec	rec	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.recOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.store	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.store.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.store.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.store.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.sub	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.sub.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.sub.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.Instr.sub.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.P2	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.Prog	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State	inductive	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.casesOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.mem	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.mk	ctor	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.mk.inj	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.mk.injEq	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.State.mk.sizeOf_spec	theorem	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.noConfusion	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.noConfusionType	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.pc	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.rec	rec	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.recOn	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.State.reg	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.TFN_Cost	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.TFN_Exists	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.TFN_Final	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.bitLen	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.cost	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.cost.match_1	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.exists_of_cost	theorem	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.getD	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.ibits	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.init	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.instDecidableEqInstr	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.instReprInstr	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.instReprState	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.run	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.runAux	def	[propext]
AUDIT	TFN_Spec_v02	PT019Spec.runAux.match_1	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.runAux.match_2	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.runAux.match_3	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.setD	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.setD.match_1	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.step	def	[]
AUDIT	TFN_Spec_v02	PT019Spec.step.match_1	def	[]
~~~

## 范围说明

- 本记录只证明 Parity.lean 在 Lean 4.16.0 下可由非作者干净重编两遍且公理干净。按作者 §5 自述，Parity.lean 核验的是半圈折距恒等式、单奇行的数值二选一、短分母非零余数下界，以及 8 张具体证书；整个分层生成器、样本统计及「活跃类 ≤⌊N/4⌋ 必有安全奇分子」的计数推导未全数形式化。§2 两条纸面证明的正确性不在本次重编结论之内，留给 Opus 反驳与 A00-R 审阅。
- 未运行包内 replay.py 的 JS / Python 部分（不属第 1 项）；只核了 SHA256SUMS。
- 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
