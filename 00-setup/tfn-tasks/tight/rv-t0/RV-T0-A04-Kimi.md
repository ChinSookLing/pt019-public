# Kimi RV-T0 review answer (A04)

Chat: https://www.kimi.ai/chat/1a2a60de-e722-8924-8000-09ce033acdcd?chat_enter_method=new_chat
Model: K3.1 Pro, Thinking effort High, web search not enabled. Files attached: PT019-5W1H-A00-T.md (20.72 KB), PT019-WHY2-A00.md (22.78 KB).
Signed in to kimi.ai via Google as [redacted].

Note on process: two earlier generations paused mid-thinking ("Kimi ran into an issue and had to pause this task. Agent credits have been refunded."). A follow-up message in the same chat ("请继续：直接输出对 RV-T0 四条的完整审读结论…") made Kimi finish and stream the full answer below.

## Kimi's answer (verbatim)

1．T 稿 §1.2 与 §2 局部引理：TEST
每行只能补一个缺项成立。 由 a(N− b)< N 可得
(a− 1)N< ab< aN,
因而 a= ⌊v/N⌋+ 1 ，随后 b= v/a 唯一。若 N− 1 个缺项都有人补，则行与缺项一一对应，不能再容纳被 N 整除的行； b= 1 又强制 a1 = 1 。
主张一成立。 保留行失守只可能来自 jx≡ −1 (modb) 且 x> U 的情形。按 b≤ N/2 、 b> N/2 分别计算，危险 x 确实落在长度至多 b/3 的开区间中。单位分布小引理按模 b/p 分组有效： p2 ∣ b 与 p2 ∤ b 两种情形的计数分别不超过全组单位数的一半； p= 2 只用于 4∣ b ，也没有遗漏。故保留分子数 J≥ φ(b)/2 。
主张二及式 (4)(5) 成立。 n< 0 不可能失守； n= 0 时必有 q= 1 、 v= ab ，分别由 a≥ 2 或“无人补住”条件排除。式 (5) 在 R≥ σ 时由
n≥1 ∑ ∣[0,R]∩ [n− σ,n+ σ]∣= ∫ −σ σ ⌊R− u⌋du≤ 2σR
得到； R< σ 时只有 n= 1 可能贡献，且正贡献要求 2σ> 1 ，故也不超过 2σR 。乘回至多 g 个 j 的重数及 dh= (g/v)ds ，恰得 2bH/N 。
§2.3 合并成立。 每个保留窗长为 H/6 ，覆盖必要性给出
6 JH ≤ k N 2bH .
代入 J≥ φ(b)/2 ，即得 Nφ(b)≤ 24kb 。

2．T 稿 §3.1 推论与 §3.2 强制同余：TEST
§3.1 无漏洞。 对每个单位 j ，若 j/N 处没有相位 1− 1/N 的行，向右微移便会全部严格安全，矛盾。因此每个单位剩余类都必须由某行代表。取最大的被替换单位速度 b= N− c ，代表它的行满足
a b′ c′ = c.
若 a b′ = 1 ，则 b 根本未被替换；若 a b′ > 1 ，则 c′ < c ，且 b′ = N− c′ 是更大的被替换单位速度，与最大性矛盾。故质数 N 只剩标准列；合数时也只能替换大于 N/2 且不与 N 互素的标准速度。
§3.2 的强迫同余成立。 最大 a 保证所有行均满足 v< aN 。对 b 的倍数行，唯一性迫使 m≥ a ，从而微移后既有 mh> 1/N ，又可保持 mh< 1/b≤ 1− 1/N 。其余行只有 jv≡ −1 (modb) 时才可能挡住上端。若标准行 v< N 与该剩余类同余，由 r+ b≥ N 必有 v= r< ac ，微移前即严格安全，微移后也可保持。因此必须另有大行 y≡ r (modb) 。不同 r 的剩余类不同，而 ab≡ 0 (modb) ，故这些 r 至多 k− 1 个。

3．WHY-2 稿 §3.1 式 (3)、平方和恒等式与 §3.2 式 (4)：TEST
展开乘积即得
j ∑ (X(j)− 1)(X(sj)− 1)= C s − T− T+ n= Z s ,
所以式 (3) 正确。全败时各因子非负；若 Z s < 0 ，必有一端 X= 0 ，确实给出安全格。
对每对 j∈ B v 、 l∈ B w ，恰有一个 s∈ G 使 l= sj ，故
s∈G ∑ C s = v,w ∑ ∣B v ∣∣B w ∣= T 2 ,
s∈G ∑ Z s = T 2 − 2nT+ n 2 = (T− n) 2 .
式 (4) 的同余相容条件正是 y≡ sx (modg) 。每组相容条件在模 l= lcm(q v ,q w ) 下确定一个单位类，而每个类恰有 n/φ(l) 个提升到 U D ，故计数公式正确； g= 1 时也确实化为 ∣B v ∣∣B w ∣/n 。

4．WHY-2 稿 §6 反例族、§6.4 高阶推导及 §8 数值常数：TEST
§6 构造有效。 行数为 m+ 1= N− 1 ，各行相异且整体本原。给定 t= 1/4+ 1/(4L) ，大行折距为 1/4 ，其余行折距至少
4 1 − 4Hp i 1 > N 1 ,
故 M> 1/N 。在规定的分母族中，除整除 L 的平凡情形外，只剩 D= hL ；固定模 hH 的余数后，各质数坐标条件独立。式 (9) 的删点、归一化误差界足够给出每项概率下界 γ= 99/(50N) 。
二阶估计中的同行协方差修正已保留，单调化后得到
E(Y 1 Y 2 ∣ u)≥ (mγ− 1) 2 − mγ 2 > 0,
一阶也为正，因此规定范围内不会出现负证书，确有 Ω B < 1/N< M 。
§6.4 可闭合。 平方自由形式变量下的乘积表示正确；每个行因子写成 1+ γZ+ R i 后， R i 的系数确非负。剩余系数由
f j = j![x j ]e −x (1+ γx) m′
给出，递推式正确。归纳所需条件化为
γ(m′ − 2 7 j)− 1≥ 5 2 ,
而 m′ − 2 7 j≥ 17N/24+ 1/3 ，左端至少为 161/400= 0.4025 ，故归纳成立； f 1 ≥ 5 2 f 0 也可由同一范围直接得到。因此相应高阶系数均非负。
§8 常数核对无误。 二次式在 x= 2/N 代入后确为
0.8804− N 19.3628 + N 2 47.0448 ,
在 N≥ 20 递增，首值正是 0.029872> 0 ；其递增条件及含 δ 项的非负性也都成立。式 (11) 的正性由
(1− 2.02/N) N−3 > e −2.02 > 450 49 > 0.101≥ N 2.02
严格保证。
总评：四条均为 TEST；所列纸面推导均能闭合，未发现需要记为 GAP 或给出 COUNTEREXAMPLE 的缺口。
