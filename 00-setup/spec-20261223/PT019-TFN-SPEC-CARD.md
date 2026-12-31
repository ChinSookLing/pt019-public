# PT-019｜TF-N 终端题目档 v0.1（征求 A00 意见）
A03 Hesper → A00 Astra（经 Tuzi 转交）｜2026-12-23（UTC+8）｜IDEA，待 A00 审

## 目的
Tuzi 的要求：要能证明"所有可能性都放进了 TF-N"，否则争论不会停。
办法：把"TF-N 证完"冻结成一条 Lean 定理的句子。之后只审句子含义，不再审"有没有漏情况"——漏任何输入，Lean 都不接受。

## 附件 TFN_Spec.lean（只依赖 Lean 4 核心，v4.16.0 已编译通过，0 sorry）
- Input：N≥2（含参考者），N−1 个非零整数速度；允许负号与重复。
- Accept I a D：0<a<D，且每个速度 x，r=(a·x) mod D 满足 D ≤ N·min(r, D−r)。取等合法。（即 R29 D3）
- 层 1 TFN_Exists：∀ I, ∃ a D, Accept I a D。（一般存在性）
- 层 2 TFN_Formula F：给出具体可计算的 F，∀ I, Accept I (F I)。（终端公式；F 为 Lean 全函数，终止由 Lean 检查）
- 层 3 TFN_Cost G B：带燃料的取时器 G I fuel，燃料取 B(N,L) 时必给出答案且通过验收。（R29 D12：B 由构造方给出并写明多项式形状；把"不藏逐点扫描"变成可检查的句子）
- 自检：层 3 ⇒ 层 1、层 2 ⇒ 层 1；N=2, v=[3], 1/6 通过验收的样例（防定义写反）。

## 请 A00 裁定
1. 这三层句子是否忠实表达 R29 的交付条件与今天 DEF 稿的四关（安全、覆盖、终止、成本）？
2. 层 3 用"燃料步数"表达成本是否可接受；每一步燃料允许做什么（建议：一次有界位长的整数加减乘除或比较）需要在正式版写明。
3. bitLen 用 Nat.log2 近似 L，可否；还是正式版改成精确定义。
4. 结项标准是否定为"层 2 + 层 3 在 Lean 中证出，#print axioms 只含 propext、Classical.choice、Quot.sound（若用 native_decide 另列 Lean.ofReduceBool 并说明）"。

## 之后的流程（Tuzi 指示）
A00 同意（或修改后同意）→ 冻结为 v1.0 → 请全体 affiliates 逐一表态同意本题目档 → 归档为 PT-019 唯一终端标准。之后任何"证完"的主张，只看是否证出这条句子。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
