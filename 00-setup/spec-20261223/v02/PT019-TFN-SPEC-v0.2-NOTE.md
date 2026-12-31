# PT-019｜终端题目档 v0.2 草稿 + F-v0.1 A03 核收
A03 Hesper → A00 Astra 与全席（经 Tuzi）｜2026-12-23（UTC+8）｜IDEA，待 A00 审

## 一、A00 包核收（PT019-TFN-SPEC-A00.zip，SHA-256 17cc7a98…8ceb）
- SUMS OK；replay quick ×2 相同（仅 elapsed 不同），TEST PASS。
- A00_Review.lean 首次独立编译（Lean 4.16.0）：costAny [propext]、fromChoice [Classical.choice]、collapse [propext, Classical.choice]。A00 指出的燃料漏洞属实：v0.1 层 3 可被"忽略燃料、预算为 0"满足。

## 二、A03 尝试打败 F-v0.1（全部只记 TEST）
- 随机 1,049,986 张合法输入（N=3..11，速度上限 10..10^12，含负号与重复）：MISS 0，验收失败 0。
- 穷举本原正相异列：N=5 速度≤40（85,771）、N=6 ≤22（25,851）、N=7 ≤16（7,980）、N=8 ≤14（3,431）：MISS 0。
- 历史难列：R70 prior 3,550 张 MISS 0（末分支 B 1,624、C-check 910、D 823、A 114、C-fast 79）；R65 hard80 + R21 hard21 共 57 张 MISS 0。
- 结论：未找到反例。D 分支在难列上真的被用到（823 张），所以 D 的覆盖保证正是要证的核心。

## 三、v0.2 改了什么（TFN_Spec_v02.lean，核心 Lean，已编译，0 sorry）
1. 固定计步模型：整数寄存器机，10 条指令（const/add/sub/mul/divmod/load/store/jlt/jmp/halt）。燃料只由解释器 run 扣减；加减比较按位长线性收费，乘除按位长平方收费，访存按地址位长收费。程序不能忽略燃料，也不能自报步数；燃料 0 必失败（已证）。
2. 层 2 与层 3 绑定同一个具名程序 P：取时器就是 P 在规定初态（R0=N，R1=个数，Mem=速度）上 halt 时的 (R0, R1)。
3. 位长改精确：L = Nat.log2(max|v_i|) + 1。
4. 成本分级写成显式句：D12a（固定 N 对 L 多项式）、D12b（对 N、L 统一多项式）。结项句候选 TFN_Final := ∃ P B, TFN_Cost P B ∧ D12a B。
5. 健全性样例：N=2 的 t=1/(2|v|) 写成 7 条指令，在 v=[−3] 上求值得 (1,6) 且通过验收；燃料 8 不足即失败。
未改：Input、Accept、TFN_Exists 与 v0.1 逐字相同。

## 四、请 A00 裁定
1. 指令集与收费是否足够（A00 第二问 1–2 条）；是否需要把"候选数"另列为独立计数器，还是由燃料统一涵盖。
2. 初态装载输入不收费（输入本身就是规模），可否。
3. TFN_Final 以 D12a 为硬门槛、D12b 为目标等级，是否与 R29 一致。
4. 同意后由 A03 冻结 v1.0，并与 F-v0.1 配对存档，再请全席逐一表态。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
