# PT019-T5-R6-A10 — Qwen reply (verbatim)

- Site: chat.qwen.ai (https://chat.qwen.ai/c/aacbeb01-b833-4bd8-b3de-5e63f2f9ece8)
- Model: Qwen4-Max · Mode: Thinking (ON) · Web search: OFF · New chat, 3 attachments uploaded
- Attachments: PT019-T5-R3-A00-BRIDGE.md.txt (9.4 KB), Box.lean.txt (24.7 KB), Handoff.lean.txt (1.8 KB)
- Note: Qwen returned a two-response comparison card. Response 1 completed in full; Response 2 never left its thinking phase (stopped, no answer text). Response 1 is transcribed below verbatim from the page (no Copy control is offered in the comparison view).

---

# PT019-T5-R6-A10｜FailureSound 独立审算回报

**证据边界（先声明，后判定）。** 附件只有三件：BRIDGE md、Handoff.lean、Box.lean（纯指令表）。§5.3 原文、冻结解释器语义（尤其 `.divmod` 对负数与除零的约定）、init/Input/Feasible/Accept/Box 定义均未附。Box.lean 内关于 P 的行为引理为 **0 条**（仅 P/Q/f/k/Target/closeIf，且附件 closeIf 段 ∀/∃/⟨ 已 mojibake，不可编译，以原包 96adfe25 的 SHA 为准）。因此：四点的数学骨架可纸面核，机器级判定一律不能凭附件给出通过。状态词约定：TEST=纸面核算通过（对应 PASS）；GAP=证据/证明缺口；COUNTEREXAMPLE=具体数字反例（下文均为"实现模式"的条件反例，非已确认机器 bug）；IDEA=建议。

---

## 1 §5.3 中心取整失手后的覆盖 —— 判定 GAP

一句理由：覆盖所需的数学引理纸面可证，但 divmod 负数语义与 §5.3 原文未附，无法把引理接到指令。

- **TEST（分裂覆盖）**：对任意 c∈ℤ，[lo,hi]∩ℤ = ([lo,c]∩ℤ) ∪ ([c+1,hi]∩ℤ)。证：整点 z 必满足 z≤c 或 z≥c+1，一行。推论：中心取整方向（floor/trunc/ceil/nearest）对覆盖无关；c=lo、c=hi−1、c=hi、lo=hi 取等全覆盖。丢点只可能来自：端点方向算反、取等多 ±1、或"中心失手即丢节点"。
- **TEST（端点取整）**：[α,β]∩ℤ = [⌈α⌉,⌊β⌋]∩ℤ，α 或 β 恰为整数时取等保留；向外松弛 [⌊α⌋,⌈β⌉] 也保覆盖（多留无害于本句）。b>0 时 trunc 修正：⌊a/b⌋=q−[r<0]，⌈a/b⌉=q+[r>0]，r=0 不得 ±1。
- **COUNTEREXAMPLE（条件，最小数字）**：
  - 取等 ±1：区间 [3,3]，ceil 无条件 q+1 → [4,3]=∅，丢整点 3；负数版 [−3,−3] 同型丢 −3。
  - 负数 trunc 冒充 floor/ceil：a=−7,b=2，trunc=−3（真 floor=−4），ceil 用 q+1=−2（真 −3）；区间 [−7/2,−3] 真整点 {−3}，错算 [−2,−3]=∅。判别向量：divmod(−7,2) floor-mod 应 (−4,1)，trunc-mod 给 (−3,−1)。
  - 中心失手即剪：x+2y=2，0≤x≤2，0≤y≤1。x 中心 1 → 2y=1 无整解，但 (0,1),(2,0) 是解。丢"中心点"（完整赋值已验失败）有据；丢"中心值"（部分赋值，其余坐标未定）无据——这是 §5.3 的审计要害。
- 模式定位（索引未逐条复核）：代码中可辨认夹取 max/min 段、宽度测试 2(hi−lo)<w ⇒ 回溯 段、中心候选 23±⌈/⌊24/2⌋ 越界⇒回溯段。后两处若语义是判空而非分裂，即命中第三组反例。优先索取 §5.3 对照此三处。

## 2 强制等式、幺模变换、gcd 判空 —— 判定 GAP

一句理由：数学方向正确且只需单向，但"右端同步更新、全约束同步搬运"两个实现前提附件不可判。

- **TEST（数学）**：U 幺模（det=±1，整数逆）⇒ ℤ^m 双射，前提是等式+不等式+盒界全部搬运；只变等式、界留旧坐标即破坏解集。g=gcd(a_i)（不全零）时 g∤b ⇒ 无整解（Bézout），判空正确。注意不对称性：FailureSound 只需"判空有据"，多留无害（多留是 InBudget/OutputBox 的风险）。
- **COUNTEREXAMPLE（条件）**：
  - 右端未更新：−2x+3y=1，分支 x=1 ⇒ 残式 3y=3，y=1 是解；若用残系数 g=3 测旧右端 1：3∤1 → 误判空，丢 (1,1)。
  - 界未搬运：x∈[0,1]，强制 x=1，y=x+1；旧界 y∈[0,1] 与 y=2 冲突 → 误判空，丢 x=1。
  - 全零行 g=0：0=b 需显式约定（b=0 保留、b≠0 判空）；除零约定未附。
- **TEST（模式级）**：可辨认的 Euclid 段操作数非负（22=2n·v_p，46=Σ|·|，守卫 0<除数），trunc/floor 在此段一致，对负数语义不敏感；但其后以 g 除右端/缩放的分段是否更新右端，GAP。

## 3 空节点删除 —— 判定 GAP

一句理由：缺 §5.3 与节点定义，无法从附件枚举全部丢弃点并逐一挂理由。

- 候选丢弃模式四类：空区间比较 hi<lo、宽度测试、gcd 余数≠0、回溯路径（13←−1 型）。每处需独立的"无整点"证明；中心候选失败本身不是理由（见 1）。
- 边界列：n=0 早退输出 (0,0) 的正当性取决于冻结 Feasible 对空输入的定义（未附）；零速行 v_p=0 ⇒ x_p≤−1 盒空，若冻结 Accept 对零速确为假则 sound，需原规格确认。
- **TEST**：负速预处理 abs 的数学不变性 ‖−x‖=‖x‖ 成立；取绝对值循环模式可见，正式机器不变量仍 GAP。
- **IDEA（转交 OutputBox 线）**：n=1 疑似走成功出口；尾部失败路径疑似有"只清 D 不清 a"的入口，若可达时 reg0≠0 会产生 (a,0)、a≠0 输出——不违反本句（前提只约束 (0,0)），但 outD=n·v_p>0 使 OutputBox 无法还原。索引未复核，请该线核对。

## 4 FailureSound 证明骨架 —— 判定 GAP

一句理由：骨架可列全，但机器级引理在 Box.lean 一条也没有。

| 引理 | 内容 | 现状 |
| --- | --- | --- |
| L0 | divmod 在 Int、负数、b=0 的显式规格；jlt/load/store 语义 | 缺（冻结档未附） |
| L1 | init/内存布局不变量：基址 2n,3n,4n,5n,5n+n²,5n+3n²,n³+3n²+9n 互不重叠且在预算内 | 缺（可由代码读出，需形式化） |
| L2 | v↦\|v\| 保 Feasible/Box | 数学 TEST，机器引理缺 |
| L3 | 节点覆盖：保留子节点整点并集 ⊇ 父节点整点集（分裂+外取整+搬运） | 数学 TEST，机器缺 |
| L4 | 每个丢弃点一条正当性引理；中心失手不得作判空依据 | 缺 |
| L5 | 输出 (0,0) ⇒ 全叶有据丢弃 ⇒ 根无整点（对搜索树归纳，用 L3+L4） | 缺 |
| L6 | 无盒解 ⇒ ¬Feasible，经 feasibleIff | md §1 报已证（Endpoint 源未附，暂记已有） |
| L7 | n=0、零速、n=1 输出与 Feasible 对齐 | 缺 |

Handoff.lean 的 close/iffCore 只是接线，与本审一致：FailureSound 本身 OPEN。

---

**IDEA（收尾）。** ① 用"中心方向无关"把审计面收窄到三件事：端点符号修正、取等不 ±1、丢弃点清单。② 先补 L0（floor-mod 或 trunc-mod 皆可，但必须显式），再逐点挂 L4。③ 纸面判别向量：divmod(±7,2)、divmod(±6,2)、divmod(±1,2)、divmod(x,0) 约定。④ 向 A00 索取：§5.3 原文、解释器语义档、Input/Feasible 定义——缺此三件，本句无法从 GAP 转 TEST。

TF OPEN · WEB OFF · 不上墙、不改台账
