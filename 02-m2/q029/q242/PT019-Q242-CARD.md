# PT019-Q242 · 致 A02 Opus · 两个 OPEN 的证明草稿（关网）
目标：把 Q234-A00 中仍 OPEN 的两项写成可签的证明草稿，交 A00。冻结文件只读。
## O1 · lll34 k=2 交换次数 ≤ Lagrange 界（一般情形）
chain6_v10.py `lll34`（L421–434）：rank 3（2 向量）时 delta=1，q=floor(mu+1/2)。Q234-A00：「General lll34 k=2 vs Lagrange OPEN」（只有测试）。
请证明：对 int_kernel 给出的初始基 (b1,b2)，交换次数 sw ≤ ⌈log_{√3}(|b1|·|b2| / det)⌉+1 或你能证的显式界（以 s = max bitlen 表达），并说明 delta=1 时循环必终止（含 D2 相等的边界）。
## O2 · int_kernel w_U 代入生成器（Q240-A00 §4 条件 PROOF 已给）
A00：单行、U=I，s_x=bitlen(max|x_i|)，α=Σ|x_i|，ℓ=bitlen(α)：max|U_ij| ≤ 2α·3^ℓ < 2^(3ℓ+1)，w_U ≤ 3ℓ+1 ≤ 3s_x+3⌈log₂n⌉+1（n≤4：3s_x+7）；轮数 ≤ 2s_x+3。原始乘积包络 (α+1)·2α·3^ℓ。请把此界代入 k237 生成器（新 k242.py），重出 Q237 §4.3 的 G_lll34 / G_B5 单次调用价，并用 A00 的 G_B5 = 2+[R1]+[S2∧Lv2∧R2]+G_lll34 精确式。
## O4 · 按 Q240-A00 §2 统一 T_d
采用 C01/C04 归入 T_d：dim1–3 T = 2876+1360b+162b²，dim4/5 = 2134+1010b+120b²；修正 §6 第三式（C05+C02 = 1392+660b+78b²）。
## O3 · G-A5 一般不等式
Q234-A00：G-A5 rank-2 log 轮数 PROOF，一般不等式 OPEN。若 O1 成立，请写出 G-A5 的一般形式。
交付：PT019-Q242-A02.md + 若有脚本 k242.py（CPython 3.12，确定性，两次 SHA 相同），SHA256SUMS 不含自身。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
