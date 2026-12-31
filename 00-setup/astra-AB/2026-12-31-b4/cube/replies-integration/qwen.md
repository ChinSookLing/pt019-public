### Qwen reply to PT-019 Magic Cube Integration card (verbatim, copied with the Copy button)

Chat: https://chat.qwen.ai/c/5af295cb-de9c-436d-b1bf-f6ecadd44134 (existing chat "魔方公式编排与分发", signed in as [redacted], model Qwen3.7-Plus, Thinking on, Web search off, card text sent inline + .txt attached, sent once at ~22:08)
On-page timestamp of answer: 12-31 22:08 · "Thinking completed"

【分类】分类应基于速度集合的代数与算术特征，构建三层特征树。第一层：全局不变量，如所有速度的最大公约数 $g$ 及约化后的互素结构（决定周期与标准化）。第二层：局部算术特征，如速度集合中是否存在"缺席速度" $q \le N$（不在输入中但与某些速度互素），以及速度模特定小素数的剩余类分布。第三层：组合特征，如速度集合的倍数排斥性。据此，将 R1（无倍数分母）、R2（最小速度特征）、R3（缺席速度闭段）、R4（整除分组）与 R5（终端跳步）映射为五个正交特征格。新公式按此三层特征注册，确保每个输入特征向量唯一落入一个主格，次格作为备用路由。

【分流】分流遵循"从强代数结构到纯数值兜底"的递减复杂度原则。R1 专攻强互素结构，若速度间存在密集倍数关系则失手，此时 R4 的整除分组能接住，通过模约束剥离倍数干扰。R2 依赖极值速度，若速度分布均匀无显著极值则失手，交由 R3 处理；R3 利用缺席速度构造闭段，若缺席速度被完全覆盖，则落入 R4 的细分格。R1-R4 均依赖特定的算术巧合或局部空隙，一旦这些"捷径"失效，输入呈现高度伪随机或均匀分布，所有局部构造失手。此时 R5 作为纯数值终端接住所有剩余输入，通过逐次跳步穷举退出点，确保不漏。

【全覆盖】目前全覆盖仍是一个 GAP，因为合法域内排除"NO"的严格证明尚未完成。若 R1-R4 全部失手且 R5 报 NO，剩余输入的共同特征是：速度集合在模意义下呈现"伪均匀分布"，导致所有局部代数捷径失效，且 R5 的退出点区间在 $[0, 1/2]$ 内实现了无缝拼接（完美覆盖）。要推出矛盾，必须攻击 R5 的覆盖链。IDEA：利用测度论或组合数论证明，对于合法整数速度，其退出点区间的长度总和严格小于 $1/2$，或者在模约束下必然存在一个"强制空隙"。只要证明这种"完美覆盖"在合法整数域内违背离散性，即可从 R5 报 NO 的假设中导出矛盾。

【标签】IDEA

Notes: Qwen labels the whole answer IDEA and marks universal coverage as GAP (no coverage claim as proven). Concrete "X fails → Y catches" pairs given: R1 fails (dense multiple relations) → R4 catches (divisibility grouping / modular stripping); R2 fails (no extreme speed) → R3; R3 fails (absent speed fully covered) → R4 sub-cell; R1–R4 all fail → R5 numeric terminal.
