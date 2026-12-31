# PT-019 R29 共用定义草稿（A03 Hesper，待 A00 定稿）· 2026-12-17

D1 Ω_N：N≥2 人（含参考者），N−1 个非零整数相对速度 V=(v_1..v_{N−1})，允许重复与正负；可按 |v| 归一但保留原 N。
D2 Safe_N(V,t)：t∈(0,1)∩Q，∀i ‖v_i t‖ ≥ 1/N（取等通过）。整数验收：t=a/D，0<a<D，r_i=a·v_i mod D，N·min(r_i,D−r_i) ≥ D。
D3 规则 F：输入 V∈Ω_N，输出 a/D 或 MISS；须附 Soundness（输出必 Safe）与适用域 Dom(F)。
D4 MISS：规则在其输入上未给出时间（非「无解」证书）。
D5 FirstValid_N(V;F_1..F_K)：依序第一个非 MISS 的输出；全部 MISS 则 MISS。
D6 操作类型：Direct（交安全性）、Reduce（交尺度严格下降＋可接回）、Transform（交保持 Safe 的双向对应＋终止）。
D7 良基尺度 μ：Ω→(ℕ^k, 字典序)；每次 Reduce/Transform 后 μ 严格下降，或 Transform 次数有显式上界。
D8 存在性剩余帐条目：{族描述, 排除依据（轮次§）, 状态 PROOF/TEST/OPEN, 排除了哪一类可能反例}。
D9 魔方剩余帐条目：{规则 F_i, 失手必要条件 P_i, 依据, 状态, 消除了哪一类 MISS}。
D10 成本：以 (N, log max|v_i|) 表示的运算次数上界；禁止逐圈或逐分子全扫描。
