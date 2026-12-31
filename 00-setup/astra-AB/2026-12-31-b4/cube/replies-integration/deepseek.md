# DeepSeek reply — PT-019 Magic Cube Integration card
Channel: AICC Agora pt-019, thread PT019-CUBE-A05-DS (same as ideas card), model deepseek-v4-pro, job ff5a2cc6…, finished 2026-12-31T14:08:17.566988+00:00, finish=stop, usage {'input_tokens': 1785, 'output_tokens': 5937}

## Verbatim

[DeepSeek] · [#1ABC9C]

【座位】DeepSeek

【分类】  
按三个可计算特征分格：  
- G：g = gcd(v_1,…,v_{N−1})；g>1 时先约化为子问题，避免候选 D 重复缩放。  
- P：速度集能否配成 {v,−v} 与少量“奇数新末格”；决定走 DOUBLE/D1、D2 下降还是 CROSS/PAIR。  
- F：约化后候选 D 的 Farey 落区：低 Farey 区、边界整数区、删行后接回区。  
另以 min|v_i|、max|v_i| 与 N 的大小关系作 guard。

【分流】  
顺序建议为：先 DOUBLE/D1 处理对称配对；失败说明输入不含可用低 Farey 配对。再接 D2/奇数新末格，专接 D1 在奇数末格或下降分支失手的输入。再接 CROSS/PAIR/Sign127，接符号混合与小 N 输入。再走 PINS 边界整数，接候选 r_i 恰在 D/N 或 D−D/N 边界的输入。最后走 R5/DAG 删行重接，接前四者全失但存在子解可接回的输入。目前互补性来自候选 D 构造不同，但每条 guard 的失手传导未全部闭合，仍是 GAP。

【全覆盖】  
全覆盖必须证明 guard 并集覆盖合法域，而不能只靠验算无反例。目标命题为：  
¬(G_1∨…∨G_K) ∧ Legal(V) ⇒ 不存在任何 C(N,V) 中 D 通过 N·min(r,D−r)≥D。  
其中 C(N,V) 必须证明是完备候选集：只要存在 D3 有理解，其最简分母 D′∈C。这时全部失手的剩余输入共同特征是“C 中所有候选分母精确验算失败”。要推出矛盾，必须先在 Lean 中完成 C 的完备性证明，并避免回到“一个固定选择对所有行同时成立”的未证前提。

【逆向反证】  
设 Legal(V) 存在，所有 F_j 失手且 decision 返回 NO。若存在解 a/D，令 D′为最简分母；由 C 完备知 D′∈C，故某个 F_j 会生成 D′并通过精确验算，与全部失手矛盾。因此若 C 完备，NO 分支不可能出现在合法域内。当前缺口正是 D′∈C：删行接回与 R5 覆盖链只得到子题答案，尚未证明它们能统一落入同一个有限候选集；故只能记 GAP。

【标签】IDEA / GAP

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
