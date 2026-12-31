# PT-019 Magic Cube Integration card — Neon (Gemini) reply

Source chat: https://gemini.google.com/app/258545186f021a2a ("PT-019 TF-N", model Neon, account [redacted])
Card sent: 2026-12-31 approx. 23:10 +08 (Asia/Kuala_Lumpur); Gemini shows no per-message timestamp in the UI.
Reply completed: approx. 23:11–23:12 +08. Copied verbatim with the chat's "Copy response" button (turn 14).
Prior state checked: the integration card was NOT present in the chat before this send (latest turn was turn 13).

## Verbatim reply (copied)

【分类 Classification】
经 $\gcd$ 约化与去重得到标准集 $U$ 后，按四维可计算特征将合法输入切分为正交格槽：
1. **模除与缺席特征（R1 / R3 域）**：检测 $[2, N]$ 内是否存在无任何倍数的分母 $q$，以及 $[1, N]$ 内缺席的小速度 $q$。
2. **大数尺度特征（R2 域）**：检测最小速度 $M > N$ 且表中存在特定倍频关系（如 $2NM$）的稀疏大数输入。
3. **素因子分组特征（R4 域）**：按 $p=2,3$（及后续扩展素数）的整除性，将 $U$ 拆为 $p$ 倍速组 $A$ 与非倍速组 $B$，提取 $A$ 的倍数缺口与 $B$ 的同余对齐特征。
4. **残余高密特征（R5 域）**：上述结构特征均未命中或候选失手后的高耦合密集速度集，交由精确开区间退出点链处理[cite: 3]。

【分流 Distribution】
按算力代价由低到高编排为 `R1 → R2 → R3 → R4 → [扩展插件层] → R5` 的漏斗链，接入统一 D3 验算器实现 `FirstValid` 早停：
* **R1 失手，R2 / R3 接住**：当输入覆盖了 $[2, N]$ 所有分母的倍数导致 R1 失手时，若速度整体偏大（$M>N$ 且含 $2NM$），R2 直接以 $(2N+1)/(4NM)$ 截胡；若存在缺席小速度 $q \le N$，R3 转用其专属闭段与镜侧点接住。
* **R3 失手，R4 接住**：R3 依赖单个缺席速度的局部闭段，当多条高速轨道在局部镜侧点发生拥堵（如第 343 场反例）时，R4 改从全局 $p=2,3$ 整除分组切入，通过降阶基准段避开局部重叠。
* **R1–R4 全失手，R5 兜底**：当代数特征均无法单点避让时，R5 放弃启发式猜测，直接从 $0$ 起沿半圈逐次跳至最远退出点，确保精确接住所有残余有理解[cite: 3]。

【全覆盖 Universal Coverage】
**不遗漏保证**：`TF_N(V)` 的全覆盖由末端 `R5` 与 Lean 4.16.0 已证的 `decision` / `complete` 共同锁死——前序格只做有限候选加速，绝不判 NO；任何合法输入若前序失手必落入 R5，因此不会遗漏任何存在 D3 有理解的输入[cite: 3]。
**全部失手的共同特征**：若连 R5 也返回 NO，该合法输入必同时满足：① $[2, N]$ 每个数在 $U$ 中均有倍数（逃过 R1）；② 逃过 R2–R4 的稀疏与整除对齐；③ **核心特征**：存在一条由 $U$ 中元素构成的有限开区间链 $(w_i, k_i)$，严格无缝覆盖 $[0, 1/2]$[cite: 3]。
**反证方向（IDEA）**：与 Astra A/B 逆向会合，将此“无缝覆盖链”转化为模约束与区间测度问题——合法输入仅含 $N-1$ 个速度，在半圈内维持无缝覆盖对速度密度与互素对齐要求极严，有望通过覆盖测度与重叠下界推出矛盾，整格关掉 NO 支。

【标签】IDEA / GAP

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
