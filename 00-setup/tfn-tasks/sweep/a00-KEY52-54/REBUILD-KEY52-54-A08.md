# PT-019 · KEY-52..54 非作者 Lean 4.16.0 双编记录（A08 Puck）

- 时间：2026-12-28 14:17 MYT (UTC+8)
- 核验者：Puck（A08，非作者）
- 工具链：`Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)`（`/workspace/lean-4.16.0/bin/lean`）
- 环境：x86_64 Linux，16 GB RAM，无 swap；编译命令 `lean -R <dir> -o <mod>.olean <mod>.lean`，`LEAN_PATH=<dir>`，依各包 `order.txt` 顺序逐档编译
- 源码总包：`PT019-KEY-52-54-A00.zip`（274,821 B），SHA-256 `2623d5005afa7f5acafa14d7db9fca0c5826fcf4af32065f9dff86e9b176d006`，取自 pt019-archive `main` commit `5be0b6c2` 的 `00-setup/tfn-tasks/sweep/a00-KEY52-54/`
- 总包 `SHA256SUMS`：6/6 OK
  - `PT019-KEY-52-A00.zip` `3f99195ef4cd8f6566c9fba0bc238518c6c8ba4bd09edbdd6f9e0e2404257e93`，内层 `SHA256SUMS` 20/20 OK
  - `PT019-KEY-53-A00.zip` `586eac9584621c394f8cb5d0e65ad32f2933512d929b63a21b5aea656cd7adb2`，内层 `SHA256SUMS` 16/16 OK
  - `PT019-KEY-54-A00.zip` `6a4b38b7a02c3f699434c052e7db5bed1e57253c9cd082af07be0a6aedef9c35`，内层 `SHA256SUMS` 86/86 OK
- 邮件附件（已去除包装与 `> ` 引用前缀，字节数与预期一致，且与总包内同名 .md 逐字节相同）：
  - `CARD.txt` 1100 B（预期 1100 B）`6b02d251aa3f19da344a5013ad19ee3040da98e6818fdf2ae0fb78fca1ae7e17`
  - `PT019-KEY-52-A00.txt` 5877 B（预期 5877 B）`6915dd5d353128018338abca519b5171ed0f57dfce529e47b207353fbe5efe4d`
  - `PT019-KEY-53-A00.txt` 5593 B（预期 5593 B）`f6727fc814b4fe8988d1ed9a15ae18057c635dc28882f061fde28fcfdaf7ac76`
  - `PT019-KEY-54-A00.txt` 7908 B（预期 7908 B）`6c0cba8e72e759772b686da2151408ab148b9549c5658061a52911dba302c02a`
- 三包 `replay.py --check-only`：SHA256SUMS OK，check.js x2 = expected.json，rc=0
- 作者源码未被修改：两遍编译目录中的每个 .lean 与包内原档逐字节相同

## 总结果

| 包 | Lean 档数 | Run 1 | Run 2 | .olean 两遍逐字节一致 | .olean 与作者 author-olean.sha256 一致 | 合并日志 = 作者 lean.log | 警告 | 新增声明（new-declarations.txt） |
|---|---|---|---|---|---|---|---|---|
| KEY-52 | 3 | 3/3 rc=0 | 3/3 rc=0 | 3/3 | 3/3 | YES | 1（见下） | 12 |
| KEY-53 | 4 | 4/4 rc=0 | 4/4 rc=0 | 4/4 | 4/4 | YES | 1（见下） | 8 |
| KEY-54 | 74 | 74/74 rc=0 | 74/74 rc=0 | 74/74 | 74/74 | YES | 1（见下） | 28 |

**关于警告（如实记录）**：三个包各有 **1 则警告**，全部来自原封保留的旧档 `TFN_Engine.lean` 第 93 行：`TFN_Engine.lean:93:42: warning: unused variable `hD``（附 note: this linter can be disabled with `set_option linter.unusedVariables false`）。三包 README 均已事先写明此警告。它出现在 stdout（Lean 把警告写到 stdout），各档 stderr 均为 0 B。KEY-52、KEY-53、KEY-54 本轮新增档（A00K52、A00K53、A00K54Core、A00K54、A00K54Limit）及 KEY-54 其余依赖档均 **0 警告**。未修改任何作者源码。除此之外无 error、无 sorryAx、无 OOM、无被终止的进程。

**KEY-54 内存**：A03 在 sandbox 重放时 A37E 被终止（rc=-9，OOM）。本次在本机两遍均通过：A37E rc=0，峰值 RSS 约 6.9 GB（Run 1）/ 7.1 GB（Run 2）；B43E 峰值约 5.9 GB，B41E 约 5.1 GB。KEY-54 每遍总耗时约 5–5.5 分钟，依序逐档编译。

## 静态扫描（去除 `--` 行注释与 `/- -/` 块注释后）

- KEY-52（3 档）：`sorry` = 0，`admit` = 0，`native_decide` = 0，`axiom` = 0，`partial def` = 0，`implemented_by` = 0，`extern` = 0，`unsafe` = 0，`decide +native` = 0，`sorryAx` = 0，`ofReduceBool` = 0，`trustCompiler` = 0
- KEY-53（4 档）：`sorry` = 0，`admit` = 0，`native_decide` = 0，`axiom` = 0，`partial def` = 0，`implemented_by` = 0，`extern` = 0，`unsafe` = 0，`decide +native` = 0，`sorryAx` = 0，`ofReduceBool` = 0，`trustCompiler` = 0
- KEY-54（74 档）：`sorry` = 0，`admit` = 0，`native_decide` = 0，`axiom` = 0，`partial def` = 0，`implemented_by` = 0，`extern` = 0，`unsafe` = 0，`decide +native` = 0，`sorryAx` = 0，`ofReduceBool` = 0，`trustCompiler` = 0

## KEY-52

- 编译顺序（order.txt）：TFN_Spec_v02 → TFN_Engine → A00K52
- 新增声明：12 条，全部出现在编译输出的 `#print axioms` 中（12/12）
- 编译输出中的 `#print axioms` 行：17 条；非标准公理 0 条；sorryAx 0 条；两遍输出一致：YES
- 全环境公理审计（A08 辅助脚本，用 `Lean.collectAxioms` 列出本包各模块定义的全部非内部常数，含 def、theorem、inductive、ctor、rec）：171 个常数，类别 {'def': 70, 'theorem': 83, 'inductive': 3, 'ctor': 12, 'rec': 3}；超出 [propext, Classical.choice, Quot.sound] 的 0 个；两遍一致：YES

| # | 模块 | 源码 SHA-256 | Run1 rc | Run2 rc | 警告 R1/R2 | stderr B R1/R2 | .olean SHA-256（Run1） | 两遍一致 | =作者 | 峰值 RSS MB R1/R2 | 秒 R1/R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TFN_Spec_v02 | `f975eac95dd52ac1…` | 0 | 0 | 0/0 | 0/0 | `5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0` | YES | YES | 235.2/219.0 | 1.02/1.02 |
| 2 | TFN_Engine | `9eb2eb0bef717f7b…` | 0 | 0 | 1/1 | 0/0 | `22d925e3bc1849a4ff4b2a311bc0605c8d8e0eec163617b173cc06da95479ca3` | YES | YES | 258.6/248.5 | 1.83/1.83 |
| 3 | A00K52 | `bcc9c0019ddd9979…` | 0 | 0 | 0/0 | 0/0 | `2092325d9b469aa59b39f933ab0b6c053b788940b6ba1e58b31bf5d085dccf9e` | YES | YES | 284.3/288.4 | 0.41/0.41 |

### KEY-52 编译输出 `#print axioms`（Run 1，Run 2 相同）

~~~text
TFN_Engine	'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.pass' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.sound' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.member' depends on axioms: [propext]
A00K52	'A00K52.found' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.noSolution' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.residual_of_miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.first_credit' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.engine_local' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.with_engine' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.order' depends on axioms: [propext]
A00K52	'A00K52.stable' depends on axioms: [propext]
~~~

### KEY-52 新增声明逐条核对（作者 new-declarations.txt 对照 A08 重编输出）

- OK 'A00K52.pass' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.sound' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.member' depends on axioms: [propext]
- OK 'A00K52.found' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.miss' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.noSolution' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.residual_of_miss' depends on axioms: [propext, Quot.sound]
- OK 'A00K52.first_credit' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K52.engine_local' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K52.with_engine' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K52.order' depends on axioms: [propext]
- OK 'A00K52.stable' depends on axioms: [propext]

## KEY-53

- 编译顺序（order.txt）：TFN_Spec_v02 → TFN_Engine → A00K52 → A00K53
- 新增声明：8 条，全部出现在编译输出的 `#print axioms` 中（8/8）
- 编译输出中的 `#print axioms` 行：25 条；非标准公理 0 条；sorryAx 0 条；两遍输出一致：YES
- 全环境公理审计（A08 辅助脚本，用 `Lean.collectAxioms` 列出本包各模块定义的全部非内部常数，含 def、theorem、inductive、ctor、rec）：207 个常数，类别 {'def': 85, 'theorem': 101, 'inductive': 4, 'ctor': 13, 'rec': 4}；超出 [propext, Classical.choice, Quot.sound] 的 0 个；两遍一致：YES

| # | 模块 | 源码 SHA-256 | Run1 rc | Run2 rc | 警告 R1/R2 | stderr B R1/R2 | .olean SHA-256（Run1） | 两遍一致 | =作者 | 峰值 RSS MB R1/R2 | 秒 R1/R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TFN_Spec_v02 | `f975eac95dd52ac1…` | 0 | 0 | 0/0 | 0/0 | `5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0` | YES | YES | 219.0/234.3 | 0.81/1.02 |
| 2 | TFN_Engine | `9eb2eb0bef717f7b…` | 0 | 0 | 1/1 | 0/0 | `22d925e3bc1849a4ff4b2a311bc0605c8d8e0eec163617b173cc06da95479ca3` | YES | YES | 250.6/261.9 | 1.83/1.83 |
| 3 | A00K52 | `bcc9c0019ddd9979…` | 0 | 0 | 0/0 | 0/0 | `2092325d9b469aa59b39f933ab0b6c053b788940b6ba1e58b31bf5d085dccf9e` | YES | YES | 287.6/287.6 | 0.41/0.41 |
| 4 | A00K53 | `0bcd739acf91cd37…` | 0 | 0 | 0/0 | 0/0 | `981d5f8d034701ede9b8555be30d67cd595345da8bd7baa6a71f925c4e9f8603` | YES | YES | 327.5/327.5 | 1.83/1.83 |

### KEY-53 编译输出 `#print axioms`（Run 1，Run 2 相同）

~~~text
TFN_Engine	'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.pass' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.sound' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.member' depends on axioms: [propext]
A00K52	'A00K52.found' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.noSolution' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.residual_of_miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.first_credit' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.engine_local' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.with_engine' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.order' depends on axioms: [propext]
A00K52	'A00K52.stable' depends on axioms: [propext]
A00K53	'A00K53.charge' depends on axioms: [propext, Quot.sound]
A00K53	'A00K53.ticket' depends on axioms: [propext, Quot.sound]
A00K53	'A00K53.length_all' depends on axioms: [propext]
A00K53	'A00K53.hole' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.gap' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.pass_row' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.certified' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### KEY-53 新增声明逐条核对（作者 new-declarations.txt 对照 A08 重编输出）

- OK 'A00K53.charge' depends on axioms: [propext, Quot.sound]
- OK 'A00K53.ticket' depends on axioms: [propext, Quot.sound]
- OK 'A00K53.length_all' depends on axioms: [propext]
- OK 'A00K53.hole' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K53.survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K53.gap' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K53.pass_row' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K53.certified' depends on axioms: [propext, Classical.choice, Quot.sound]

## KEY-54

- 编译顺序（order.txt）：TFN_Spec_v02 → A00_Offer → TFN_Final → Chain → Z → FrozenLink → DistanceB → TiltC → BoxesB → SlotsC → QuotaC → Merge12 → SelectB → ReturnB → GateB → InductB → FiniteB → Capped11 → Tree11 → Table2 → Table3 → Table4 → FinishB → FifthC → MasksC → AlignC → PairC → HeightB → ReaderB → FiveAllC → BridgeC → DeckE → PackE → SpeedE → FastE → ScaleE → RotateE → PayE → SmallE → A25E → A31E → A37E → B29E → B31E → B37E → B41E → B43E → CheckE → CoreD → LiftD → SpacingD → OrbitD → QuarterD → DoubleD → CubeD → DialsD → SingleD → SixAllD → SevenAllE → RowsF → GateF → TightF → ExactF → WallG → GapG → WayG → MenuG → EndH → TFN_Engine → A00K52 → A00K53 → A00K54Core → A00K54 → A00K54Limit
- 新增声明：28 条，全部出现在编译输出的 `#print axioms` 中（28/28）
- 编译输出中的 `#print axioms` 行：403 条；非标准公理 0 条；sorryAx 0 条；两遍输出一致：YES
- 全环境公理审计（A08 辅助脚本，用 `Lean.collectAxioms` 列出本包各模块定义的全部非内部常数，含 def、theorem、inductive、ctor、rec）：1015 个常数，类别 {'def': 319, 'theorem': 622, 'inductive': 18, 'ctor': 38, 'rec': 18}；超出 [propext, Classical.choice, Quot.sound] 的 0 个；两遍一致：YES

| # | 模块 | 源码 SHA-256 | Run1 rc | Run2 rc | 警告 R1/R2 | stderr B R1/R2 | .olean SHA-256（Run1） | 两遍一致 | =作者 | 峰值 RSS MB R1/R2 | 秒 R1/R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TFN_Spec_v02 | `f975eac95dd52ac1…` | 0 | 0 | 0/0 | 0/0 | `5925bf839be6bb93074fbda975c17dd2a8313cefb6792dcf2c7a1ade543a9cf0` | YES | YES | 247.5/235.9 | 1.02/1.02 |
| 2 | A00_Offer | `ff408d3a9e35dc15…` | 0 | 0 | 0/0 | 0/0 | `cbf2be3db2cf6110084deb9becb8472f1a863b2565c7363e50ab486e52ba822e` | YES | YES | 210.2/211.9 | 0.61/0.41 |
| 3 | TFN_Final | `c0028689125c6a9c…` | 0 | 0 | 0/0 | 0/0 | `f1441270c44f5cb7f12d2b6f341b63318129688f91e0426dfae743d036c42e36` | YES | YES | 9.8/10.0 | 0.2/0.2 |
| 4 | Chain | `96da887ea557eda7…` | 0 | 0 | 0/0 | 0/0 | `a33e3330fef9e0019b908f3bfcd6d7a4e1e1a57a3665b2471c8b6147b4520b24` | YES | YES | 257.5/257.4 | 1.42/1.42 |
| 5 | Z | `552d19a31c787076…` | 0 | 0 | 0/0 | 0/0 | `e5b4b424c73bcaf9e97b387e4c5b86058f1ec80c0b6bc36cbea98764be322ab5` | YES | YES | 265.2/266.0 | 2.24/2.24 |
| 6 | FrozenLink | `d20c13ae444f628d…` | 0 | 0 | 0/0 | 0/0 | `25be7b5fef7c80651611a12e35a340c8b825fc5147bcbd5afdf6cbaf3b17ed9a` | YES | YES | 228.0/228.0 | 0.61/0.61 |
| 7 | DistanceB | `99715797561de67a…` | 0 | 0 | 0/0 | 0/0 | `7be468f1c7086cb7016aed215927eef2743a2166810487a7ab2a395bddf660d7` | YES | YES | 301.2/301.6 | 1.02/1.02 |
| 8 | TiltC | `dbb091893cac946f…` | 0 | 0 | 0/0 | 0/0 | `0f0ea159c52cfa6fbdd5f7114f1dc3d28e831f88d325034b2dfe6c1fca2fde0e` | YES | YES | 383.8/378.6 | 3.25/3.46 |
| 9 | BoxesB | `3a387cf3a7cfb9c8…` | 0 | 0 | 0/0 | 0/0 | `4f57410792f449c0d2e2876de236fb537984d372d3dad465f1f8c75f2cbf875b` | YES | YES | 301.4/301.9 | 0.81/0.81 |
| 10 | SlotsC | `594a79da82c8c22d…` | 0 | 0 | 0/0 | 0/0 | `b93a0241672f961eb4eaee802e296f1ee86d331628bc5e8880f5bd48025c99be` | YES | YES | 380.1/376.2 | 3.66/3.45 |
| 11 | QuotaC | `3238b29c60f37171…` | 0 | 0 | 0/0 | 0/0 | `7cf8c33b191478369a08ff891e97374f92e2d00df9768b46deb1131ca36a0a61` | YES | YES | 316.3/315.4 | 1.42/1.42 |
| 12 | Merge12 | `de57383af2aa68e9…` | 0 | 0 | 0/0 | 0/0 | `c7a95c082fce2e02cb4f57ae9c8ae92e842bc2679f70c628fd363e046890abe0` | YES | YES | 288.8/289.1 | 0.61/0.61 |
| 13 | SelectB | `abba18f1f78603e1…` | 0 | 0 | 0/0 | 0/0 | `6c400326f74e2d104530e89920d1f1a832834498f7d3bc81c26befa489998943` | YES | YES | 302.8/296.4 | 0.81/0.81 |
| 14 | ReturnB | `64c06ac036a4f6e6…` | 0 | 0 | 0/0 | 0/0 | `48f00aa0adea50bfdf1bf6f473350c713f4ca13437f0856e1c244b9096c4aa77` | YES | YES | 301.6/297.5 | 0.81/0.81 |
| 15 | GateB | `5e4b35081836e19b…` | 0 | 0 | 0/0 | 0/0 | `b968f6c9ac79e738c01850e1f476a434498d0998ca22138008a707e39d7e348a` | YES | YES | 295.6/294.2 | 0.81/0.81 |
| 16 | InductB | `27c689979062239e…` | 0 | 0 | 0/0 | 0/0 | `11c63a8a7d4331b917a2af088b4ab7f70133afd9d0a04ce7cbb57c33896cebf4` | YES | YES | 300.9/301.2 | 0.81/0.81 |
| 17 | FiniteB | `1d223e6726724c66…` | 0 | 0 | 0/0 | 0/0 | `1e704155442c3ff40586f9dd5c8db7f63373cbd43f6e267df208a36fa614ed66` | YES | YES | 301.7/301.7 | 0.81/0.81 |
| 18 | Capped11 | `3c58ea7e13cace70…` | 0 | 0 | 0/0 | 0/0 | `e4b4b404632060d131b99d7ebed7b0814558955a4ef99ee4c4ec7d8a70489b99` | YES | YES | 217.1/222.0 | 0.61/0.61 |
| 19 | Tree11 | `081f882964b9d97d…` | 0 | 0 | 0/0 | 0/0 | `c9e998cad179a100e9b86903c2bfb9deedb424f0ba56c13699473b3293c1f48f` | YES | YES | 222.1/222.3 | 0.41/0.41 |
| 20 | Table2 | `5d64743ce7c0b98f…` | 0 | 0 | 0/0 | 0/0 | `99b27efdcf47cc9fd591355bd2eaae741551cd47d916c9ad08670a2bb172e111` | YES | YES | 10.4/9.9 | 0.2/0.2 |
| 21 | Table3 | `4030984e852bd021…` | 0 | 0 | 0/0 | 0/0 | `76c19a1c9a8082c5cab321547d94899ca5e56d0a8c554329793265b8258a9f45` | YES | YES | 10.9/10.0 | 0.2/0.2 |
| 22 | Table4 | `71e693faf9a7dd79…` | 0 | 0 | 0/0 | 0/0 | `a55299ee0bf60cef272b3f141844bef2581136abce2424b5e23e3b8c02c19c9b` | YES | YES | 530.3/530.4 | 3.05/3.05 |
| 23 | FinishB | `3c65d102e8f3df47…` | 0 | 0 | 0/0 | 0/0 | `7f7dc32a56da5fb903907a4617bc843fa740f8396b8494f29655144e85dafa90` | YES | YES | 295.7/295.7 | 0.81/0.82 |
| 24 | FifthC | `168e6c284eb19422…` | 0 | 0 | 0/0 | 0/0 | `6617ab6917b78f9e34d43e92a3df0428fb1b53f9c4da329420dadeed33987436` | YES | YES | 308.5/308.5 | 0.81/0.81 |
| 25 | MasksC | `5d21a89068ea1369…` | 0 | 0 | 0/0 | 0/0 | `41fcc6b852aed4a46eac96865081e952ea6cd476fcf7da375b2db3662ab2f0f6` | YES | YES | 365.0/362.7 | 2.44/2.64 |
| 26 | AlignC | `ab05c0dc60cf9cb8…` | 0 | 0 | 0/0 | 0/0 | `ad6e3f221d89cbabd1fad1115a4424ff9604f008108ba394d834af94de60f042` | YES | YES | 333.4/333.4 | 1.62/1.63 |
| 27 | PairC | `f15e3faca0234e3c…` | 0 | 0 | 0/0 | 0/0 | `e7f8a1537c01dd066cda40ad22e96a6708f764e2442f269c711a6325f425922c` | YES | YES | 353.2/353.3 | 2.23/2.23 |
| 28 | HeightB | `5415d278a63bcbc2…` | 0 | 0 | 0/0 | 0/0 | `2f7eda02cdf8e93a56760828d621592346ecda51916a05a434c9c97268a670e8` | YES | YES | 301.5/301.5 | 0.81/0.81 |
| 29 | ReaderB | `34369c426821bb11…` | 0 | 0 | 0/0 | 0/0 | `19aacdc2b86c09e45d5617128e9688b276ab28912cc8a262bf89f5151a3b782e` | YES | YES | 295.8/295.7 | 0.61/0.61 |
| 30 | FiveAllC | `ad19e0bc02b127de…` | 0 | 0 | 0/0 | 0/0 | `cfa82a98e356d26f91edaedb83710bd391cc8088be6df4d710e5383df2a1a358` | YES | YES | 364.3/364.6 | 3.45/3.46 |
| 31 | BridgeC | `46107c06f8890266…` | 0 | 0 | 0/0 | 0/0 | `1bd3b7db33b74369cc3208f83a8a73a2793ccdc7a55b0076b2f68d47e418bd5d` | YES | YES | 310.3/309.5 | 0.81/0.81 |
| 32 | DeckE | `f291a101eac3f057…` | 0 | 0 | 0/0 | 0/0 | `0b70a670082a8d0c45c3bded587abdf3f0bae5a9a877bc883216871103dcbc55` | YES | YES | 284.2/284.2 | 0.41/0.41 |
| 33 | PackE | `1275421cd74c3c2f…` | 0 | 0 | 0/0 | 0/0 | `8b8fb699c495026af554d82b41101222938047717adbd730df0fe702fdefcc02` | YES | YES | 297.7/297.6 | 0.61/0.61 |
| 34 | SpeedE | `c9cdbdca7b2dc223…` | 0 | 0 | 0/0 | 0/0 | `6b0cfbf12c630ba14915219a591c8cd27b3953f4c97cd6b51c77142b5439ca4e` | YES | YES | 9.3/10.8 | 0.2/0.2 |
| 35 | FastE | `1a926c152ef04576…` | 0 | 0 | 0/0 | 0/0 | `5143a99cba0994f2273927ac5078e27e10c376589ec8bf51e6777f14591e09d3` | YES | YES | 289.4/289.3 | 0.61/0.61 |
| 36 | ScaleE | `a9823dd3ae719643…` | 0 | 0 | 0/0 | 0/0 | `dcc8e042d8b62c1d978bcb12eb258c25f0ceccbb31aebee2ef7833fe7afe260e` | YES | YES | 347.6/354.3 | 1.83/2.04 |
| 37 | RotateE | `22a05a4e9cb2d9a2…` | 0 | 0 | 0/0 | 0/0 | `5d7a158f07fec5e74156e35bc039782f0aea52213c2a7b400a32584b19b045be` | YES | YES | 320.8/320.7 | 1.02/1.02 |
| 38 | PayE | `455cd5518f6904d0…` | 0 | 0 | 0/0 | 0/0 | `762e88b651f2927d758446fa038aedaaa0ba06637331e8a09616ffa1b4c6daea` | YES | YES | 302.6/302.5 | 0.61/0.61 |
| 39 | SmallE | `4a83b4a1da8868de…` | 0 | 0 | 0/0 | 0/0 | `b18c8ebcf4cf1bff348329aa32dd1e240f2e41ca2ebb91441c1a5a3e3689c4e6` | YES | YES | 807.1/806.9 | 12.8/13.22 |
| 40 | A25E | `e795f09d875fd622…` | 0 | 0 | 0/0 | 0/0 | `95444913abe82d1a22083d8dad1b696076311369f5a432c23bc12526e44be0e3` | YES | YES | 1510.4/1511.8 | 7.31/7.11 |
| 41 | A31E | `0b0074bf816afbed…` | 0 | 0 | 0/0 | 0/0 | `41500128805490bb537993465f1532492ed109c7028ff42f0e4189bf7cc47c0d` | YES | YES | 3231.5/3224.1 | 17.27/11.39 |
| 42 | A37E | `c9069cc43b0cb24f…` | 0 | 0 | 0/0 | 0/0 | `fa68c50ef7acaf83076ab4d5144369ec187fdebcab50006770be69e9932e3ad9` | YES | YES | 6902.9/7079.3 | 33.94/19.11 |
| 43 | B29E | `1933eb598e38a9e9…` | 0 | 0 | 0/0 | 0/0 | `35f8a1887f10f769e26bf5da82883d8a8949c2b4495b6acb5abd2b2e831ba83a` | YES | YES | 1950.3/1951.7 | 8.13/7.72 |
| 44 | B31E | `b2fc7154f65934d5…` | 0 | 0 | 0/0 | 0/0 | `a5a635210e70456371ace1ecef194892957c86a958f7ef854973135ebbc7e256` | YES | YES | 2551.7/2592.5 | 9.15/9.14 |
| 45 | B37E | `29a9f81513f8e571…` | 0 | 0 | 0/0 | 0/0 | `6a12e6d438a0fd9e48e2c93a9fc76107d9f736a31d5fe6e6fd17cebdbb223f07` | YES | YES | 3328.9/3366.6 | 29.27/28.87 |
| 46 | B41E | `455f83ec8e11df5f…` | 0 | 0 | 0/0 | 0/0 | `94c78e3026b830c8f3cb920cd8be30fe74f251c395813a60b642c6eb6a60f7bd` | YES | YES | 5076.2/5075.4 | 40.3/38.21 |
| 47 | B43E | `4dbc769043ab38ac…` | 0 | 0 | 0/0 | 0/0 | `b46bd69bef6654de3d7ea8dca33ed2827f5e34bce6ea1ca06298915f89c03d5c` | YES | YES | 5868.8/5867.5 | 41.69/40.66 |
| 48 | CheckE | `a41e5f44d93944bf…` | 0 | 0 | 0/0 | 0/0 | `7690ca4407e2c464dbfb1078534b95e9b3e8bff8789f4b727fe777b2c1281f9a` | YES | YES | 290.1/290.9 | 0.41/0.41 |
| 49 | CoreD | `a2b9510cf857990b…` | 0 | 0 | 0/0 | 0/0 | `0b97b48b47bc612db681b900216685b4a6facab35a6ab21946f34754c3595fcc` | YES | YES | 340.2/341.1 | 1.42/1.42 |
| 50 | LiftD | `4250eef9cebcf1ae…` | 0 | 0 | 0/0 | 0/0 | `85cc30ac75f8c73800492515ab585067a3d139f305e5b4219492b67ae03d45e3` | YES | YES | 405.5/401.4 | 3.25/3.05 |
| 51 | SpacingD | `28e6424efb5d711c…` | 0 | 0 | 0/0 | 0/0 | `32118f1fdf7847ca7bf2b4e5320dbcd3a239ff5a6bd9d6957207f47aae2d82a1` | YES | YES | 359.2/368.9 | 2.44/2.44 |
| 52 | OrbitD | `24d0037504308a36…` | 0 | 0 | 0/0 | 0/0 | `99792ee307bcb7530fe2d64f921320e247082c6610962e4e7a683ce9763ae032` | YES | YES | 393.3/398.1 | 4.07/4.07 |
| 53 | QuarterD | `1004b2c7f7ba02dc…` | 0 | 0 | 0/0 | 0/0 | `a046f51004b89a3e76e73b57bb8df12af26ca93333092f6cea5b9548c077f478` | YES | YES | 406.0/406.5 | 3.86/3.66 |
| 54 | DoubleD | `29e61fd63610a0e3…` | 0 | 0 | 0/0 | 0/0 | `556ed9bfe6b5b88efa139e9aa3f0e89c92dab611e78ab062a3eeec5f69298413` | YES | YES | 336.3/336.7 | 1.63/1.63 |
| 55 | CubeD | `0bf4cb8230c6037c…` | 0 | 0 | 0/0 | 0/0 | `70b79ac1a14568783347774894638175e888a1d3ace8e64090ea46a7b41f13e0` | YES | YES | 685.5/658.0 | 2.03/2.03 |
| 56 | DialsD | `0aaf8bf3920c5c69…` | 0 | 0 | 0/0 | 0/0 | `499417d640e5ac4e33cf0c84ad9bfded46a05612762d1a370c898299fa7b07e7` | YES | YES | 3009.9/3010.1 | 25.61/25.59 |
| 57 | SingleD | `a91ad65bf0479888…` | 0 | 0 | 0/0 | 0/0 | `36d725e0cb8d6dd50001fe16da03f23c28ac23e61d20a478068079032ef07859` | YES | YES | 353.4/353.8 | 1.42/1.42 |
| 58 | SixAllD | `9931e60b4fec0956…` | 0 | 0 | 0/0 | 0/0 | `2b62fab9458150d9b079d89a8304fdf3d6586ec38fc386242f2de1ad9fef96e4` | YES | YES | 337.8/338.3 | 1.83/1.83 |
| 59 | SevenAllE | `84ed913d4955ec5c…` | 0 | 0 | 0/0 | 0/0 | `50183c87cac0873cf4fbd3fcfa19c6b74cbc221aabd0169bdfbf0894c07e92c7` | YES | YES | 333.9/329.9 | 1.63/1.63 |
| 60 | RowsF | `8acfafabf26000c9…` | 0 | 0 | 0/0 | 0/0 | `6d5b50c688a77e4773a8119685f1841456cd2f311b5902dcb1a2c45c601838ea` | YES | YES | 306.5/324.8 | 0.61/0.61 |
| 61 | GateF | `c3c39136c0429a77…` | 0 | 0 | 0/0 | 0/0 | `442f5b12450a4c060f7435534933bd66ba821db12e47a108b7ee5511fcf8e84e` | YES | YES | 305.7/305.5 | 0.41/0.41 |
| 62 | TightF | `4bb7f5002ffb79ca…` | 0 | 0 | 0/0 | 0/0 | `5014a490fd23cb41a29701f4a1444b8d6cce2c36afe97f4eb6651beec9f58bed` | YES | YES | 1222.0/1222.1 | 8.14/8.13 |
| 63 | ExactF | `bb3b5dd4ee052b15…` | 0 | 0 | 0/0 | 0/0 | `82189480201766c2dc33ef1d2e495f1f7a87302946172d1bbfc4ddaca70e50c9` | YES | YES | 310.2/310.3 | 0.61/0.61 |
| 64 | WallG | `6b2131cf98a4d94c…` | 0 | 0 | 0/0 | 0/0 | `78ca4fef6b2086d0ba86347cee8032a988aaf4868a70ffab7efa7282b4c0f9e9` | YES | YES | 331.1/331.5 | 1.02/1.02 |
| 65 | GapG | `efa086a4c2a4a10a…` | 0 | 0 | 0/0 | 0/0 | `111c949be0970cdfe68a81c514b90b64a89cd6c4a9edcdfe9c4f7d302d0e9478` | YES | YES | 361.7/357.8 | 1.63/1.42 |
| 66 | WayG | `1723a3300bf1c155…` | 0 | 0 | 0/0 | 0/0 | `b3464224b2ea9695c5416969be841bfd44dd277b61ebd309d1393d55576cd6a6` | YES | YES | 341.4/341.6 | 1.22/1.22 |
| 67 | MenuG | `98c32c234b10097e…` | 0 | 0 | 0/0 | 0/0 | `bc1656c50070628f6b6cfaddcb49165add7dd48862ed8214c21c2ced750e1624` | YES | YES | 305.7/305.9 | 0.61/0.41 |
| 68 | EndH | `35d7c5c8d71ab225…` | 0 | 0 | 0/0 | 0/0 | `8a821d6f09d4f332bb10c773e23040fabb9b14bac4ad315335976adac45e2608` | YES | YES | 326.7/322.6 | 1.22/1.02 |
| 69 | TFN_Engine | `9eb2eb0bef717f7b…` | 0 | 0 | 1/1 | 0/0 | `22d925e3bc1849a4ff4b2a311bc0605c8d8e0eec163617b173cc06da95479ca3` | YES | YES | 251.5/261.5 | 1.84/1.83 |
| 70 | A00K52 | `bcc9c0019ddd9979…` | 0 | 0 | 0/0 | 0/0 | `2092325d9b469aa59b39f933ab0b6c053b788940b6ba1e58b31bf5d085dccf9e` | YES | YES | 287.2/292.0 | 0.41/0.41 |
| 71 | A00K53 | `0bcd739acf91cd37…` | 0 | 0 | 0/0 | 0/0 | `981d5f8d034701ede9b8555be30d67cd595345da8bd7baa6a71f925c4e9f8603` | YES | YES | 326.9/327.7 | 1.83/1.83 |
| 72 | A00K54Core | `be6b0513024eb2f8…` | 0 | 0 | 0/0 | 0/0 | `84a45c4f1058acbe8f01fba97e3297c56192d6500e5a4b40b89d9ff9dceb70a5` | YES | YES | 303.7/303.9 | 1.02/1.02 |
| 73 | A00K54 | `12812f33426aa8a9…` | 0 | 0 | 0/0 | 0/0 | `a010292ebf79337cd627c3bf639e777df243e8a45ca0644edeac0c423e69220b` | YES | YES | 813.9/814.0 | 10.17/9.75 |
| 74 | A00K54Limit | `69201a898d6f59d5…` | 0 | 0 | 0/0 | 0/0 | `b111a200bfda105beb1f78c7945cbdc4e31df82e1a62810d9f6884841cd06f94` | YES | YES | 757.9/758.0 | 4.27/4.48 |

### KEY-54 编译输出 `#print axioms`（Run 1，Run 2 相同）

~~~text
A00_Offer	'PT019Spec.A00V02.noFuel' depends on axioms: [propext]
A00_Offer	'PT019Spec.A00V02.charge_positive' depends on axioms: [propext, Quot.sound]
A00_Offer	'PT019Spec.A00V02.final_of_named' depends on axioms: [propext]
A00_Offer	'PT019Spec.A00V02.named_correct' depends on axioms: [propext]
TFN_Final	'PT019Spec.final_of_final_named' depends on axioms: [propext]
TFN_Final	'PT019Spec.exists_of_final_named' depends on axioms: [propext]
Chain	'Chain.upper' depends on axioms: [propext, Quot.sound]
Chain	'Chain.greatest_solution' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.alternative' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.lower' depends on axioms: [propext, Quot.sound]
Chain	'Chain.least_solution' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.all_tight' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.prefix_dies' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.meeting' depends on axioms: [propext, Quot.sound]
Chain	'Chain.cut' depends on axioms: [propext, Classical.choice, Quot.sound]
Chain	'Chain.rigid' depends on axioms: [propext, Quot.sound]
Chain	'Chain.farey' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.ok_iff_outside' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.mirror' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.half' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.endpoint' depends on axioms: [propext, Quot.sound]
Z	'ZBridge.sol_no_win' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.end_win' depends on axioms: [propext, Quot.sound]
Z	'ZBridge.endpoints_or_word' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.realized_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.endpoint_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.coefficients' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.exact_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.assemble' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.fixed_word' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.all_iff_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.why_iff_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
Z	'ZBridge.signed_iff_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
FrozenLink	'WhyFinal.signed_line' depends on axioms: [propext, Classical.choice, Quot.sound]
FrozenLink	'WhyFinal.frozen_iff_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
FrozenLink	'WhyFinal.named_to_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
DistanceB	'GateB.nearest_lower' depends on axioms: [propext, Quot.sound]
DistanceB	'GateB.signed_lower' depends on axioms: [propext, Quot.sound]
DistanceB	'GateB.nearest_upper' depends on axioms: [propext, Quot.sound]
DistanceB	'GateB.residue_lt' depends on axioms: [propext, Quot.sound]
DistanceB	'GateB.read_nearest' depends on axioms: [propext, Quot.sound]
DistanceB	'GateB.rnd_error' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.tie' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.phase' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.check_band' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.tilt_row' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.tilt' depends on axioms: [propext, Quot.sound]
TiltC	'GateC.barrier' depends on axioms: [propext, Quot.sound]
BoxesB	'GateB.charge' depends on axioms: [propext, Classical.choice, Quot.sound]
BoxesB	'GateB.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
BoxesB	'GateB.digit_lt' depends on axioms: [propext]
BoxesB	'GateB.encode_lt' depends on axioms: [propext, Quot.sound]
BoxesB	'GateB.same' depends on axioms: [propext, Quot.sound]
BoxesB	'GateB.tiny' depends on axioms: [propext, Quot.sound]
BoxesB	'GateB.repr' depends on axioms: [propext, Quot.sound]
BoxesB	'GateB.zero_forces' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.Pick.hit' does not depend on any axioms
SlotsC	'GateC.cancel' depends on axioms: [propext]
SlotsC	'GateC.sep' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.opp' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.flip' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.unit' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.fold_sep' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.primary' depends on axioms: [propext, Classical.choice, Quot.sound]
SlotsC	'GateC.secondary' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.fold_unit' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.orient' depends on axioms: [propext, Quot.sound]
SlotsC	'GateC.single' depends on axioms: [propext, Classical.choice, Quot.sound]
SlotsC	'GateC.pay' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.count' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.select_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.good' depends on axioms: [propext, Quot.sound]
QuotaC	'GateC.no_risk' depends on axioms: [propext, Quot.sound]
QuotaC	'GateC.quota' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.every_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.prime_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
QuotaC	'GateC.twice' depends on axioms: [propext, Classical.choice, Quot.sound]
Merge12	'Rank12.trans_rat' depends on axioms: [propext, Quot.sound]
Merge12	'Rank12.min_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
Merge12	'Rank12.nonzero' depends on axioms: [propext, Quot.sound]
Merge12	'Rank12.merge' depends on axioms: [propext, Classical.choice, Quot.sound]
SelectB	'GateB.find_direction' depends on axioms: [propext, Classical.choice, Quot.sound]
SelectB	'GateB.make_step' depends on axioms: [propext, Classical.choice, Quot.sound]
SelectB	'GateB.select' depends on axioms: [propext, Classical.choice, Quot.sound]
ReturnB	'GateB.error_id' depends on axioms: [propext, Quot.sound]
ReturnB	'GateB.deviation' depends on axioms: [propext, Quot.sound]
ReturnB	'GateB.transfer' depends on axioms: [propext]
ReturnB	'GateB.strict' depends on axioms: [propext, Quot.sound]
ReturnB	'GateB.fullMargin' depends on axioms: [propext, Quot.sound]
GateB	'GateB.estimate' depends on axioms: [propext, Quot.sound]
GateB	'GateB.return_any' depends on axioms: [propext, Quot.sound]
GateB	'GateB.uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
GateB	'GateB.height_gate' depends on axioms: [propext, Classical.choice, Quot.sound]
GateB	'GateB.small_gate' depends on axioms: [propext, Classical.choice, Quot.sound]
GateB	'GateB.numbers' does not depend on any axioms
InductB	'GateB.common' depends on axioms: [propext, Quot.sound]
InductB	'GateB.content_pos' depends on axioms: [propext, Quot.sound]
InductB	'GateB.reduced' depends on axioms: [propext, Quot.sound]
InductB	'GateB.unscale' depends on axioms: [propext, Quot.sound]
InductB	'GateB.extend' depends on axioms: [propext, Classical.choice, Quot.sound]
InductB	'GateB.empty' depends on axioms: [propext, Quot.sound]
InductB	'GateB.via_boxes' depends on axioms: [propext, Classical.choice, Quot.sound]
InductB	'GateB.all_iff_small' depends on axioms: [propext, Classical.choice, Quot.sound]
InductB	'GateB.minimal_height' depends on axioms: [propext, Classical.choice, Quot.sound]
FiniteB	'GateB.bounded_ends' depends on axioms: [propext, Classical.choice, Quot.sound]
FiniteB	'GateB.in_tables' depends on axioms: [propext, Classical.choice, Quot.sound]
FiniteB	'GateB.primitive_iff' depends on axioms: [propext, Quot.sound]
FiniteB	'GateB.box_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
FiniteB	'GateB.through_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
FiniteB	'GateB.finite_reduction' depends on axioms: [propext, Classical.choice, Quot.sound]
Capped11	'Capped11.fork' depends on axioms: [propext, Quot.sound]
Capped11	'Capped11.pack' depends on axioms: [propext, Quot.sound]
Capped11	'Capped11.done' depends on axioms: [propext, Classical.choice, Quot.sound]
Capped11	'Capped11.empty' does not depend on any axioms
Tree11	'K11.ready' depends on axioms: [propext, Quot.sound]
Tree11	'K11.checked' depends on axioms: [propext, Classical.choice, Quot.sound]
Tree11	'K11.boundRoot' depends on axioms: [propext, Classical.choice, Quot.sound]
Table2	'BaseB.root2' depends on axioms: [propext, Classical.choice, Quot.sound]
Table3	'BaseB.root3' depends on axioms: [propext, Classical.choice, Quot.sound]
Table4	'BaseB.root4' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.of_root' depends on axioms: [propext, Quot.sound]
FinishB	'GateB.two' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.three' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.four' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.first_boxes' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.signed_iff' depends on axioms: [propext, Quot.sound]
FinishB	'GateB.signed_finite_reduction' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.already_checked' depends on axioms: [propext, Classical.choice, Quot.sound]
FinishB	'GateB.remaining' depends on axioms: [propext, Classical.choice, Quot.sound]
FifthC	'FiveC.norm' depends on axioms: [propext, Quot.sound]
FifthC	'FiveC.pass' depends on axioms: [propext, Quot.sound]
FifthC	'FiveC.steady' depends on axioms: [propext, Quot.sound]
FifthC	'FiveC.band' depends on axioms: [propext, Quot.sound]
FifthC	'FiveC.trim' depends on axioms: [propext, Quot.sound]
FifthC	'FiveC.cmp_tag' depends on axioms: [propext, Quot.sound]
MasksC	'FiveC.maskTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
MasksC	'FiveC.maskNear' depends on axioms: [propext, Classical.choice, Quot.sound]
MasksC	'FiveC.maskMix' depends on axioms: [propext, Classical.choice, Quot.sound]
MasksC	'FiveC.maskClose' depends on axioms: [propext, Classical.choice, Quot.sound]
MasksC	'FiveC.maskMid' depends on axioms: [propext, Classical.choice, Quot.sound]
MasksC	'FiveC.maskEdge' depends on axioms: [propext, Classical.choice, Quot.sound]
AlignC	'FiveC.two_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
AlignC	'FiveC.meet' depends on axioms: [propext, Quot.sound]
AlignC	'FiveC.window' depends on axioms: [propext, Quot.sound]
AlignC	'FiveC.at_mult' depends on axioms: [propext, Quot.sound]
AlignC	'FiveC.opposite' depends on axioms: [propext, Classical.choice, Quot.sound]
AlignC	'FiveC.equal' depends on axioms: [propext, Classical.choice, Quot.sound]
PairC	'FiveC.subtract' depends on axioms: [propext, Quot.sound]
PairC	'FiveC.small' depends on axioms: [propext, Classical.choice, Quot.sound]
PairC	'FiveC.draw' depends on axioms: [propext, Classical.choice, Quot.sound]
HeightB	'GateB.factor' depends on axioms: [propext, Quot.sound]
HeightB	'GateB.height' depends on axioms: [propext, Classical.choice, Quot.sound]
HeightB	'GateB.trimmed' depends on axioms: [propext, Classical.choice, Quot.sound]
HeightB	'GateB.lift_trim' depends on axioms: [propext, Quot.sound]
HeightB	'GateB.descent' depends on axioms: [propext, Classical.choice, Quot.sound]
ReaderB	'GateB.scale_residue' depends on axioms: [propext, Quot.sound]
ReaderB	'GateB.scaled_answer' depends on axioms: [propext, Quot.sound]
ReaderB	'GateB.fold_scale' depends on axioms: [propext]
ReaderB	'GateB.read_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
ReaderB	'GateB.descend_and_read' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.aligned' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.choose_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.pair' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.one_mult' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.two_mult' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.three_mult' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.arrange' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.primitive_five' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.five' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.fifth_box' depends on axioms: [propext, Classical.choice, Quot.sound]
FiveAllC	'FiveC.signed_five' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.danger_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.exact_fee' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.eligible' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.enough_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.pay_box' depends on axioms: [propext, Classical.choice, Quot.sound]
BridgeC	'GateC.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
PackE	'Deck.bound' depends on axioms: [propext, Quot.sound]
PackE	'Deck.code' depends on axioms: [propext, Classical.choice, Quot.sound]
PackE	'Deck.unpack' depends on axioms: [propext, Quot.sound]
PackE	'Deck.verified' depends on axioms: [propext, Classical.choice, Quot.sound]
PackE	'Deck.fifth' depends on axioms: [propext, Classical.choice, Quot.sound]
FastE	'Deck.build' depends on axioms: [propext, Quot.sound]
FastE	'Deck.full_eq' depends on axioms: [propext, Quot.sound]
FastE	'Deck.pick_bit' depends on axioms: [propext, Quot.sound]
FastE	'Deck.from_fast' depends on axioms: [propext, Quot.sound]
ScaleE	'Deck.mirror' depends on axioms: [propext, Quot.sound]
ScaleE	'Deck.slot_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
ScaleE	'Deck.inverse' depends on axioms: [propext, Quot.sound]
ScaleE	'Deck.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
ScaleE	'Deck.anchor' depends on axioms: [propext, Quot.sound]
ScaleE	'Deck.partner' depends on axioms: [propext, Quot.sound]
ScaleE	'Deck.finish' depends on axioms: [propext, Quot.sound]
RotateE	'Deck.narrow' depends on axioms: [propext, Classical.choice, Quot.sound]
RotateE	'Deck.digits' depends on axioms: [propext, Quot.sound]
RotateE	'Deck.rotate' depends on axioms: [propext, Classical.choice, Quot.sound]
RotateE	'Deck.attach' depends on axioms: [propext, Classical.choice, Quot.sound]
PayE	'Deck.pay_one' depends on axioms: [propext, Classical.choice, Quot.sound]
PayE	'Deck.pay_two' depends on axioms: [propext, Classical.choice, Quot.sound]
PayE	'Deck.pair_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
SmallE	'Deck.inv5' depends on axioms: [propext]
SmallE	'Deck.inv13' depends on axioms: [propext]
SmallE	'Deck.inv17' depends on axioms: [propext]
SmallE	'Deck.inv19' depends on axioms: [propext]
SmallE	'Deck.inv25' depends on axioms: [propext]
SmallE	'Deck.inv29' depends on axioms: [propext]
SmallE	'Deck.inv31' depends on axioms: [propext]
SmallE	'Deck.inv37' depends on axioms: [propext]
SmallE	'Deck.inv41' depends on axioms: [propext]
SmallE	'Deck.inv43' depends on axioms: [propext]
SmallE	'Deck.a13' depends on axioms: [propext]
SmallE	'Deck.a19' depends on axioms: [propext]
SmallE	'Deck.b5' depends on axioms: [propext]
SmallE	'Deck.b13' depends on axioms: [propext]
SmallE	'Deck.b17' depends on axioms: [propext]
SmallE	'Deck.b19' depends on axioms: [propext]
A25E	'Deck.a25' depends on axioms: [propext]
A31E	'Deck.a31' depends on axioms: [propext]
A37E	'Deck.a37' depends on axioms: [propext]
B29E	'Deck.b29' depends on axioms: [propext]
B31E	'Deck.b31' depends on axioms: [propext]
B37E	'Deck.b37x' depends on axioms: [propext]
B37E	'Deck.b37y' depends on axioms: [propext]
B41E	'Deck.b41x' depends on axioms: [propext]
B41E	'Deck.b41y' depends on axioms: [propext]
B43E	'Deck.b43x' depends on axioms: [propext]
B43E	'Deck.b43y' depends on axioms: [propext]
CheckE	'Deck.single' depends on axioms: [propext, Classical.choice, Quot.sound]
CheckE	'Deck.double' depends on axioms: [propext, Classical.choice, Quot.sound]
CoreD	'SixD.close' depends on axioms: [propext, Quot.sound]
CoreD	'SixD.norm' depends on axioms: [propext, Classical.choice, Quot.sound]
CoreD	'SixD.ok_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
CoreD	'SixD.shift' depends on axioms: [propext]
CoreD	'SixD.stay' depends on axioms: [propext, Classical.choice, Quot.sound]
CoreD	'SixD.inside' depends on axioms: [propext, Quot.sound]
CoreD	'SixD.byBand' depends on axioms: [propext, Quot.sound]
LiftD	'SixD.perm' depends on axioms: [propext]
LiftD	'SixD.child' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.weak' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.parity' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.one_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.shift_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.many' depends on axioms: [propext, Classical.choice, Quot.sound]
LiftD	'SixD.convertFree' depends on axioms: [propext, Quot.sound]
LiftD	'SixD.half' depends on axioms: [propext, Classical.choice, Quot.sound]
SpacingD	'SixD.separated' depends on axioms: [propext, Quot.sound]
SpacingD	'SixD.cushion' depends on axioms: [propext, Quot.sound]
SpacingD	'SixD.fastest' depends on axioms: [propext, Classical.choice, Quot.sound]
SpacingD	'SixD.short_step' depends on axioms: [propext, Classical.choice, Quot.sound]
SpacingD	'SixD.smallBoth' depends on axioms: [propext, Classical.choice, Quot.sound]
SpacingD	'SixD.multBoth' depends on axioms: [propext, Classical.choice, Quot.sound]
SpacingD	'SixD.near' depends on axioms: [propext, Classical.choice, Quot.sound]
OrbitD	'SixD.symmLock' does not depend on any axioms
OrbitD	'SixD.disjoint' depends on axioms: [propext, Quot.sound]
OrbitD	'SixD.flip' depends on axioms: [propext, Quot.sound]
OrbitD	'SixD.two_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
OrbitD	'SixD.least' depends on axioms: [propext, Classical.choice, Quot.sound]
OrbitD	'SixD.turn' depends on axioms: [propext, Quot.sound]
OrbitD	'SixD.small_order' depends on axioms: [propext, Classical.choice, Quot.sound]
OrbitD	'SixD.hasSep' depends on axioms: [propext, Classical.choice, Quot.sound]
QuarterD	'SixD.odd_pass' depends on axioms: [propext, Quot.sound]
QuarterD	'SixD.one_good' depends on axioms: [propext, Classical.choice, Quot.sound]
QuarterD	'SixD.quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
QuarterD	'SixD.large' depends on axioms: [propext, Classical.choice, Quot.sound]
DoubleD	'SixD.double' depends on axioms: [propext, Classical.choice, Quot.sound]
DoubleD	'SixD.choose_top' depends on axioms: [propext, Classical.choice, Quot.sound]
DoubleD	'SixD.pair_or' depends on axioms: [propext, Classical.choice, Quot.sound]
CubeD	'SixD.verified' depends on axioms: [propext]
CubeD	'SixD.position' depends on axioms: [propext, Quot.sound]
CubeD	'SixD.extract' depends on axioms: [propext, Quot.sound]
CubeD	'SixD.cube' depends on axioms: [propext, Classical.choice, Quot.sound]
DialsD	'SixD.rowmap' depends on axioms: [propext]
DialsD	'SixD.lookup' depends on axioms: [propext, Quot.sound]
DialsD	'SixD.tags' depends on axioms: [propext, Classical.choice, Quot.sound]
SingleD	'SixD.thirty' depends on axioms: [propext, Classical.choice, Quot.sound]
SingleD	'SixD.choose30' depends on axioms: [propext, Classical.choice, Quot.sound]
SingleD	'SixD.valid30' depends on axioms: [propext, Quot.sound]
SingleD	'SixD.guard30' depends on axioms: [propext, Quot.sound]
SingleD	'SixD.tight30' does not depend on any axioms
SingleD	'SixD.old_guard' depends on axioms: [propext, Quot.sound]
SingleD	'SixD.classify' depends on axioms: [propext, Quot.sound]
SingleD	'SixD.realize' depends on axioms: [propext, Classical.choice, Quot.sound]
SingleD	'SixD.single' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.peel' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.split_case' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.primitive_six' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.six' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.sixth_box' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.signed_six' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.through_six' depends on axioms: [propext, Classical.choice, Quot.sound]
SixAllD	'SixD.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.unit7' depends on axioms: [propext, Quot.sound]
SevenAllE	'Deck.core' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.box7' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.seven' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.seventh_box' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.signed_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.through_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
SevenAllE	'Deck.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
RowsF	'Rows.splits_mem' depends on axioms: [propext, Quot.sound]
RowsF	'Rows.split_debts' depends on axioms: [propext, Quot.sound]
RowsF	'Rows.join_iff' depends on axioms: [propext, Quot.sound]
RowsF	'Rows.join_pos' depends on axioms: [propext]
RowsF	'Rows.must_place' depends on axioms: [propext, Quot.sound]
RowsF	'Rows.places_iff' depends on axioms: [propext, Quot.sound]
RowsF	'Rows.clear' depends on axioms: [propext, Classical.choice, Quot.sound]
GateF	'Rows.grid_iff' depends on axioms: [propext, Quot.sound]
GateF	'Rows.reduced' depends on axioms: [propext, Classical.choice, Quot.sound]
GateF	'Rows.check_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
GateF	'Rows.force' depends on axioms: [propext, Classical.choice, Quot.sound]
TightF	'Rows.finish_grid' depends on axioms: [propext, Quot.sound]
TightF	'Rows.both' depends on axioms: [propext, Classical.choice, Quot.sound]
TightF	'Rows.approve' depends on axioms: [propext, Classical.choice, Quot.sound]
TightF	'Rows.licences' depends on axioms: [propext, Classical.choice, Quot.sound]
TightF	'Rows.shut' depends on axioms: [propext]
TightF	'Rows.edge' depends on axioms: [propext]
TightF	'Rows.product_not_enough' does not depend on any axioms
TightF	'Rows.wider' depends on axioms: [propext, Classical.choice, Quot.sound]
ExactF	'Rows.blocked' depends on axioms: [propext, Quot.sound]
ExactF	'Rows.complete_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
ExactF	'Rows.seven_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
ExactF	'Rows.cutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
ExactF	'Rows.edge_blocked' depends on axioms: [propext, Quot.sound]
ExactF	'Rows.edge_safe' depends on axioms: [propext]
WallG	'Wall.shape' depends on axioms: [propext, Quot.sound]
WallG	'Wall.deny' depends on axioms: [propext, Quot.sound]
WallG	'Wall.distinct' depends on axioms: [propext, Quot.sound]
WallG	'Wall.odd' depends on axioms: [propext, Quot.sound]
GapG	'Wall.wall' depends on axioms: [propext, Classical.choice, Quot.sound]
GapG	'Wall.no_licence' depends on axioms: [propext, Classical.choice, Quot.sound]
WayG	'Wall.inv' depends on axioms: [propext, Classical.choice, Quot.sound]
WayG	'Wall.select' depends on axioms: [propext, Classical.choice, Quot.sound]
WayG	'Wall.rescue' depends on axioms: [propext, Classical.choice, Quot.sound]
WayG	'Wall.contrast' depends on axioms: [propext, Classical.choice, Quot.sound]
MenuG	'Wall.coprime_join' depends on axioms: [propext]
MenuG	'Wall.embed' depends on axioms: [propext, Quot.sound]
MenuG	'Wall.cap' depends on axioms: [propext, Quot.sound]
MenuG	'Wall.all_at_once' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.data' depends on axioms: [propext, Quot.sound]
EndH	'Terminal.bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.iff_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.seven' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.project' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.test_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.output' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.size' depends on axioms: [propext]
EndH	'Terminal.box' depends on axioms: [propext, Quot.sound]
EndH	'Terminal.succeeds' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.failure' depends on axioms: [propext, Classical.choice, Quot.sound]
EndH	'Terminal.total_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_sound' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.rowCands_length' depends on axioms: [propext, Quot.sound]
TFN_Engine	'PT019Spec.Engine.endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
TFN_Engine	'PT019Spec.Engine.F_total_of_WHY' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.pass' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.sound' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.member' depends on axioms: [propext]
A00K52	'A00K52.found' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.noSolution' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.residual_of_miss' depends on axioms: [propext, Quot.sound]
A00K52	'A00K52.first_credit' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.engine_local' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.with_engine' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K52	'A00K52.order' depends on axioms: [propext]
A00K52	'A00K52.stable' depends on axioms: [propext]
A00K53	'A00K53.charge' depends on axioms: [propext, Quot.sound]
A00K53	'A00K53.ticket' depends on axioms: [propext, Quot.sound]
A00K53	'A00K53.length_all' depends on axioms: [propext]
A00K53	'A00K53.hole' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.gap' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.pass_row' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K53	'A00K53.certified' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54Core	'A00K54.locate' depends on axioms: [propext, Quot.sound]
A00K54Core	'A00K54.to_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54Core	'A00K54.activated' depends on axioms: [propext, Quot.sound]
A00K54Core	'A00K54.each' depends on axioms: [propext, Quot.sound]
A00K54Core	'A00K54.bill' depends on axioms: [propext, Quot.sound]
A00K54Core	'A00K54.saturation' depends on axioms: [propext, Quot.sound]
A00K54Core	'A00K54.saturated_no_ray' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.liftRay' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.final_reduction' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.complete_if' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.hiNo' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.hiRemains' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.hiSafe' does not depend on any axioms
A00K54	'A00K54.loOld' depends on axioms: [propext]
A00K54	'A00K54.loRay' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.loHit' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.inMask' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.covered_bad' depends on axioms: [propext, Quot.sound]
A00K54	'A00K54.two_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.two_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.reduced' depends on axioms: [propext, Classical.choice, Quot.sound]
A00K54	'A00K54.hiTwo' depends on axioms: [propext, Quot.sound]
A00K54Limit	'A00K54.tooFast' depends on axioms: [propext, Quot.sound]
A00K54Limit	'A00K54.thirdNo' depends on axioms: [propext, Quot.sound]
A00K54Limit	'A00K54.thirdRemains' depends on axioms: [propext, Quot.sound]
A00K54Limit	'A00K54.thirdSafe' does not depend on any axioms
A00K54Limit	'A00K54.thirdLimit' depends on axioms: [propext, Quot.sound]
A00K54Limit	'A00K54.nonempty' depends on axioms: [propext, Quot.sound]
~~~

### KEY-54 新增声明逐条核对（作者 new-declarations.txt 对照 A08 重编输出）

- OK 'A00K54.locate' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.to_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.activated' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.each' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.bill' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.saturation' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.saturated_no_ray' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.liftRay' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.final_reduction' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.complete_if' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.hiNo' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.hiRemains' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.hiSafe' does not depend on any axioms
- OK 'A00K54.loOld' depends on axioms: [propext]
- OK 'A00K54.loRay' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.loHit' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.inMask' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.covered_bad' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.two_accept' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.two_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.reduced' depends on axioms: [propext, Classical.choice, Quot.sound]
- OK 'A00K54.hiTwo' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.tooFast' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.thirdNo' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.thirdRemains' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.thirdSafe' does not depend on any axioms
- OK 'A00K54.thirdLimit' depends on axioms: [propext, Quot.sound]
- OK 'A00K54.nonempty' depends on axioms: [propext, Quot.sound]

## 附注：私有常数

另查私有（private）常数：KEY-52/53 各 197 个、KEY-54 371 个。私有定义本身（如 A00K54.band、blocks、rowsHi、scale、sizeHi）公理均在标准范围内。仅有编译器代码生成阶段常数 `_cstage1/_cstage2` 出现 `lcProof` 或编译器内部 repr 常数：KEY-52/53 各 2 个（TFN_Spec_v02 的 reprState、decEqInstr），KEY-54 3 个（另加 A00K54.band._cstage1）。这些是 Lean 编译器生成的辅助常数，不是证明所依赖的公理；所有定理与公开声明的公理审计均干净。

## 结论

- KEY-52：3/3 档 PASS ×2；KEY-53：4/4 档 PASS ×2；KEY-54：74/74 档 PASS ×2（含 A37E）。
- 全部 .olean 两遍逐字节一致，且与作者 `author-olean.sha256` 一致；合并日志与作者 `lean.log` 逐字节一致。
- 新增声明 KEY-52 12 条、KEY-53 8 条、KEY-54 28 条，共 48 条，`#print axioms` 全部只依赖 [propext, Classical.choice, Quot.sound] 或其子集，或无公理。
- 唯一警告是旧档 TFN_Engine.lean:93 的 unused variable `hD`（README 已声明），每包每遍 1 则。
- 本记录只说明机器重编结果，不作数学签核；签核由 A00-R 负责。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
