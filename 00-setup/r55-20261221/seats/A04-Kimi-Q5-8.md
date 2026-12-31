# PT-019 R55-E — A04 Kimi review card reply

Chat: https://www.kimi.ai/chat/1a29c8-REDACTED (see links.md for exact URL)
Model: K3.1 Pro, Thinking effort Standard. 7 attachments accepted (R55-E.md 14.69 KB, CHECK.md 4.15 KB, direct55.py 2.97 KB, sign55.py 1.74 KB, project55.py 5.76 KB, lattice55.py 3.56 KB, compare55.py 952 Bytes). Reply complete (no "Thinking" indicator; input box back to "Ask anything...").

Kimi opening line (after 2nd thinking stage): 我先逐行核对主稿、算术说明与五个程序，再按第⑤–⑧题分别给出状态和具体步骤；全程只做静态审读，不联网、不新增测试。

## Full reply text (verbatim, as the page renders it; display math appears flattened)

Static review numeric enclosures for K256 and K

⑤ TEST
direct55.py 的区间、量化、整数打包与中心系数回读均正确。
三角区间：project55.py 第 52–107 行用 Machin 公式包住 π，再以四分之一周期化简、交错 Taylor 余项和向外除法包住正弦及 Fourier 系数。第 99–107 行按分子正负选择分母端点，方向正确。
系数量化：direct55.py 第 25–34 行在真值与 0 之间选取 z：
lo> 0 时向下取 z= ⌊los⌋；
hi< 0 时 int(hi*s) 向零截断；
区间跨零时取 z= 0。
因而确有 ∣z/s∣≤ ∣γ∣，第 33 行逐项断言误差严格小于 2/s。
总量化误差：单行量化系数的绝对值和不超过 9s。固定其余各行指标后，整关系至多决定被替换行的一个频率，所以每替换一行、一个删位的误差至多 2⋅ 9^(q−1)/s；总计 2q²·9^(q−1)/s = 6561/2000000，不需要再乘频率数或 2H+ 1。
多项式递推：第 60–69 行的 T← TA_v + PB_v, P← PA_v 恰好把每个删位计入一次；总次数为 H∑v+ c⋅ V，故第 k= H∑v 次系数正是全部整关系的量化带号和。
Kronecker 回读：第 22 行保证全系数绝对值之和小于 X/2，所以低次部分除以 X^k 的绝对值严格小于 1/2。第 73–75 行先加半个低位单位、向下取整，再模 X 并取带号代表，能正确处理负低位借位；不能直接截断的说明也正确。
sign55.py 的合并顺序正确。 第 37–43 行穷举高度 3 的非零关系并保留正反两向；第 44 行先对同一 c 的全部删位区间求和，第 45–48 行才分别估计正、负质量。没有把各删位分别判号后再相加，也没有额外乘 2。

⑥ TEST
式（8）–（9）及 project55.py 的共同时间、误差常数和频率因子均正确。
分组 A= (1,4,9)、B= (3,5) 只是把同一被积函数写成 F_i G_i。marginal() 虽分别构造两组窗口，但所有窗口都使用同一个 u∈ [0,1)；式（8）的配频仍要求两组时间频率相等，没有独立化时间。
式（9）由正交分解及 F_i² = F_i、G_i² = G_i 直接成立，因此 I− L_K = (1/2)∑_i ∥Q_K(F_i+ G_i)∥²₂，U_K − I = (1/2)∑_i ∥Q_K(F_i− G_i)∥²₂。
平移误差可补足为：若 E_A, E_B 分别表示两组发生变化的事件，则 ∣ΔD∣≤ 1_EA + 1_EB，∣ΔD∣² ≤ 2(1_EA + 1_EB)。
又 μ(E_A)≤ 2t∑_(j∈A) v_j，对 B 同理，故全周期积分不超过 4St。在 0≤ t≤ 1/(K+ 1) 平均后得到 2S/(K+ 1)，再结合高频因子 2(1− sinx/x)≥ 1 及式（9）的 1/2，两侧误差均不超过 qS/(K+ 1)。
正因取 K* = ⌊2qS/η⌋，有 K*+ 1> 2qS/η，所以误差严格小于 η/2。
正负频率的因子 2 与式（9）的 1/2 正好抵消。代码第 154–159 行因而直接累加 (a+ b)² 和 (a− b)²；第 160–162 行用 2ab 计算 C_n，也与 (L_K+ U_K)/2= Z′ + ∑_(n≤K) C_n 一致。零频率另算，没有漏乘或重乘。

⑦ TEST
lattice55.py 第 20–27 行的 g(⌈(v_i+v_j)/Ng⌉−1) 与 g⌊(v_i+ v_j− 1)/(Ng)⌋ 相同，包括整除情形。
第 36–70 行分别使用实际折叠距离计算长度、使用整数首项 l_jk(i) 计算正量间隔；第 73–91 行另以有理断点积分，两种路径在第 97 行逐列核对。
删速度 1 一行的算式是 679/6075 − 64/1215 = (679−320)/6075 = 359/6075。
全列总式才是 9193/24300 − 7757/24300 = 1436/24300 = 359/6075。
两者一致是因为其余四列的保留长度与损失长度分别完全相等，并非把删 1 的分子直接当成全列分子。
compare55.py 第 12–23 行核对直接法区间以及投影法在 K= 256、K= K* 的两组区间；三者都包含精确值 359/6075≈ 0.05909465，并要求下界为正。它只核本次重放日志，不参与判正。
直接法与投影法共同调用 project55.py 的同一套三角区间例程，不能称为两套独立三角算术实现。 独立于此三角例程的是 lattice55.py 的精确共同格及断点积分。

⑧ GAP
式（7）Z+ P_(H*)⁺ − M_(H*) > η/2 尚未对所有 N≥ 5 及所有相异本原 V 得到证明。 式（6）只给出单张输入的有限判定：判定该列时不必先寻找成功圈号；这绝不等于已经证明“每一列都会判定成功”。
固定输入上的 M_3 > Z 只否定“丢去 P_H⁺、单用 Z 控制 M_H”这一估计；∑_(n≤256)[−C_n]₊ > Z′ 也只否定“合并时间频率后丢去全部正 C_n”这一估计。两者都没有给出违反式（7）的输入，也没有否定保留正负项后的判正，故本题不是 COUNTEREXAMPLE。

总结：⑤–⑦均为 TEST，⑧为 GAP；固定列的三种核算一致，但全称式（7）仍缺统一严格正下界，TF-N 仍 OPEN。

Correction to the header above: the exact chat URL is https://www.kimi.ai/chat/1a2950c8-8df2-824f-8000-09ce1a01a4f7 (chat title "R55-E 审稿任务"; signed in as [redacted] via Google). Sent-message Copy control confirmed the card text was posted verbatim with its line breaks. Kimi's reply action buttons (Copy/Share/etc.) are icon-only, so they were not clicked, per the card's rule.
