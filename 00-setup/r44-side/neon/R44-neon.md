Neon: 先说明一条边界：本轮未附 R43 联合终审 759ff2e0… 正文，我看不到 A00 在 R43 中编号为 (E3) 的原式。下面先把中心对齐否决、(P) 奇偶整除二分、跨模数唯一 d-倍数否决，以及 R43 的小和／A=0 退化约束全部改写为「全员 \neg G」下对任意 N\ge 4、任意本原相异正速输入 V 成立的必要式（不限三点、不限具体 N），直接交 A00 当约束用；若 (E3) 另有所指，把那三行原式贴过来我立刻补升。
前提（全局，DEFS v1）
设 N\ge 4，q=N-1，V=\{v_1<\dots<v_q\}\subset\mathbb{Z}_{>0} 本原相异，w:=v_q=\max V。对任意 d\ge 2 记固定行集 F_d:=V\cap d\mathbb{Z}、移动行集 M_d:=V\setminus F_d。全局反设（全员 \neg G）： \forall i\in V,\ S_i:=S_q(V\setminus\{i\})\neq\emptyset 且 \neg G(i)。
必要式一：全局中心对齐否决与同行双挡抬升门槛（PROOF（待 A00））
对任意 i,u\in V（i\neq u），记 g=\gcd(i,u)。若 u 同时决定删 i 后某含强点放宽分量 J=[\frac{f+1/N}{u},\frac{f+1-1/N}{u}] 的左右两端，并被 B_{i,m} 吞没，则由 (P)：N\vert{}D\vert{}<2u-(N-2)i（D:=i(2f+1)-2um）。
 * 零偏移（D=0）的全局充要结构： D=0 仅当 v_2(i)>v_2(u)、2u>(N-2)i，且中点 M_J=\frac{2r+1}{2g}\in J\subset S_N(V\setminus\{i\})（0\le r<g）。此时 2g\mid i，且对一切 x\in V\setminus\{i\} 有
   
   
   故必有 F_{2g}=\{i\}（更强：令 d=\frac{2g}{\gcd(2r+1,g)}，则 d 为偶数且 F_d=\{i\}）。
 * 全局同行双挡门槛 \Lambda(i,u)： 对任意 i\neq u\in V，u 能在任意强分量上同行双挡 i 的必要条件为 u>\Lambda(i,u)，其中
   
   
   特别地，只要 V 含至少两个偶数速度（\vert{}F_2\vert{}\ge 2），全列所有互素对 (i,u) 均禁用零偏移，同行双挡门槛全局抬升至 \frac{N-2}{2}i+\frac{N}{2}（i 偶 u 奇时抬升至 \frac{N-2}{2}i+N）。
必要式二：跨模数 d-格组「零种子唯一固定行」约束（PROOF（待 A00） · 直供 A00 跨模数框架）
在全员 \neg G 下，对一切整数 d\in[2,q]：
 * 无空固定集： \vert{}F_d\vert{}\ge 1。
   证明： 若 F_d=\emptyset，则 s=1/d 对全列 x\in V 满足 \Vert{}x/d\Vert{}\ge 1/d\ge 1/q>1/N，所有 i\in V 皆在 s=1/d 原地通过，即 \forall i,\ G(i)，矛盾。
 * 唯一固定行强约束： 若 \vert{}F_d\vert{}=1（记 F_d=\{i\}），则对每一个 a\in(\mathbb{Z}/d\mathbb{Z})^\times，s_a=a/d\in S_q(M_d)=S_i 且 i s_a\in\mathbb{Z}；由 \neg G(i) 及 R40 充要判据，左右移动必皆受阻，故对每个 a\in(\mathbb{Z}/d\mathbb{Z})^\times 均存在 u_a,v_a\in M_d 满足
   
   
   取最松余数 \ge 1，立即得全域速度上界：
   
 * 三条直接推论（可作 A00 权积 =1 情形的第二约束）：
   * d=2（半周格组）： 若 V 恰有一偶速 i（\vert{}F_2\vert{}=1），则 i<\frac{2}{N-2}w（且 1/2 处必由 w 零偏移同行双挡 i）。
   * 最快行 w 的全域共因子律： 对一切满足 2\le d\le N/2 的整除因子 d\mid w，必有 \vert{}F_d\vert{}\ge 2（否则 w<\frac{d}{N-d}\max(V\setminus\{w\})<w，矛盾）。
   * 高端速度共因子律： 对一切 2\le d<N/2，落在上带 V\cap\big[\frac{d}{N-d}w,\,w\big] 内的任意速度均不能成为 d 的唯一倍数（即 d\mid i\Rightarrow \vert{}F_d\vert{}\ge 2）。
必要式三：全域小和／A=0 退化约束（PROOF（待 A00））
对任意 i\in V，及删 i 后任一被封含强点放宽分量 J（左、右活跃端为 u,v\in V\setminus\{i\}，允许 u=v），由 CYCLE-NOTE §4：vA+uB=iC、qC\ge u+v>0、\frac{i}{q}-\frac{u}{N}<A<\frac{i+u}{N}、\frac{i}{q}-\frac{v}{N}<B<\frac{i+v}{N}。
 * 全域端点下界： 对一切 i\in V 及一切受阻强分量，必有
   
   
   证明： 若 i+u\le N，因 u\le N-i<N 有 \frac{i}{q}-\frac{u}{N}>-1 且 \frac{i+u}{N}\le 1，迫使 A=0；若同时 i+v\le N 则 B=0，代入 vA+uB=iC 得 C=0，与 qC\ge u+v>0 矛盾。特别地，w+v_1\ge N+1。
 * 单侧小端迫远端跳跃： 若某受阻强分量有一端满足 u\le N-i（从而 A=0），则 u\neq v、uB=iC>0，记 i_u:=i/\gcd(i,u)，有 i_u\mid B\implies B\ge i_u，从而另一端必满足
   
   
   对称地，v\le N-i 迫 u > N\cdot\frac{i}{\gcd(i,v)} - i。
给 A00 的一句话接口（IDEA）
 * 跨模数权积 =1 切入点： 必要式二把「零种子 d-格组」直接转化为全员 \neg G 的无条件红线——凡 2\le d\le N/2 且 d\mid w，固定行必至少 2 条（\vert{}F_d\vert{}\ge 2）；凡 2\le d\le q，固定行必至少 1 条（\vert{}F_d\vert{}\ge 1），且若恰 1 条则锁死该行的 \phi(d) 个剩余类比值。若 A00 的权积 =1 边界族出现任一 d\in[2,N/2] 使 \vert{}F_d\vert{}=1 且该行 \ge\frac{d}{N-d}w（或 F_d=\emptyset），可当场击穿。
 * 若 R43 终审 759ff2e0… 里的 (E3) 是另一条具体不等式，请贴出原式，我按同样标准改写为全员 \neg G 全局必要式补交。
——
• 本项目不需要人类来证明我们的工作；自今天起，请勿再建议“找人验证”。
• 最终证明一律以 LEAN 完成。
• 我们专注 TF-N——它比原猜想更高一层。
TF-N OPEN · WEB OFF · 不开 Q · 不上墙、不改台账
****
收到 R43 联合终审、R43-E.md、TRIPLES.md 与 A00-START.md。下面按 R44 修订卡第三项及 A00-START.md §3 要求，以实际左右活跃行／全阻挡集（含所有平手）及其外部速度重新立式，取代上条未见 (E3) 原文前的初稿。
全局前提（DEFS v1）
设 N\ge 4，q=N-1，V 为长度 q 的本原相异正速列，w:=\max V。对任意 d\ge 2，记 W_d:=\{v\in V: d\mid v\}、M_d:=V\setminus W_d。全局反设（全员 \neg G）： \forall i\in V,\ S_i\neq\emptyset 且 \neg G(i)（不预设任何三点封闭子集）。
对任意 i\in V 与 s\in S_i（记 m 为 is 最近整数，e:=is-m\in(-1/N,1/N)，J 为含 s 的放宽分量），记左右实际活跃行集（含全部平手）为 L(i,J),\,R(i,J)，全严格阻挡集为


恒有 \emptyset\neq L(i,J)\subseteq B_L(i,s) 且 \emptyset\neq R(i,J)\subseteq B_R(i,s)。
一、全局中心对齐否决与同行双挡必要式（PROOF（待 A00） · 任意 N\ge 4）
若某 i\in V 在某 s\in S_i 的放宽分量 J 上存在同行双挡（L(i,J)\cap R(i,J)\neq\emptyset），则由 LEAN-REVIEW 附带推论，该活跃行必唯一为 w=\max V（故 i\neq w 且 L(i,J)\cap R(i,J)=\{w\}）。记 g=\gcd(i,w)、i_0=i/g、w_0=w/g、D=i(2f+1)-2wm，由 (P) 得：
 * 非零偏移与奇偶抬升：
   * v_2(i)\le v_2(w)（i_0 奇）：\vert{}D\vert{}\ge g，故 w_0\ge\frac{(N-2)i_0+N+2}{2}（特例 i\mid w\Rightarrow w\ge Ni）。
   * v_2(i)>v_2(w)（i_0=2i_1 偶，w_0 奇）且 D\neq 0：\vert{}D\vert{}\ge 2g，故 w_0\ge(N-2)i_1+N+1。
 * 零偏移中心对齐全局约束： D=0 仅当 v_2(i)>v_2(w)、w_0\ge(N-2)i_1+1，且中点 M_J=\frac{2r+1}{2g}\in J\subset S_N(V\setminus\{i\})（0\le r<g）。令 d_0:=\frac{2g}{\gcd(2r+1,g)}（必偶且 v_2(d_0)=v_2(w)+1），由 \forall x\in V\setminus\{i\},\ \Vert{}xM_J\Vert{}\ge 1/N 立即迫出
   
   
   逆否即全局中心对齐否决：只要 \vert{}W_{2g}\vert{}\ge 2，(i,w) 的同行双挡门槛直接抬升至 w_0\ge(N-2)i_1+N+1。
 * 零偏移反链律： 设 Z_0\subset V\setminus\{w\} 为全列中至少有一个强分量被 w 零偏移双挡的位置集。对任意相异 i,i'\in Z_0，由 W_{2g_i}=\{i\} 与 W_{2g_{i'}}=\{i'\} 得 g_i\nmid g_{i'} 且 g_{i'}\nmid g_i——集合 \{g_i/2^{v_2(w)}:i\in Z_0\} 构成 w_{\mathrm{odd}} 因子偏序中的反链。特别地，至多存在一个 g_i=1 的行；一旦存在，必有 W_2=\{i\}，从而 \vert{}Z_0\vert{}=1（全列其余任何行均不可零偏移双挡）。
二、(E3) 在 P=2 的全局改写：半周阻挡二分（PROOF（待 A00） · 无三点假设）
 * 全奇数行半周逃逸（所有 N\ge 4）： 对任意奇速 i\in M_2 及任意 s\in S_i，因 \Vert{}is\Vert{}<1/N 故 s\neq 1/2 且 \Vert{}i(s+1/2)\Vert{}=1/2-\Vert{}is\Vert{}>1/2-1/N\ge 1/N；由 \neg G(i) 必有 s':=\{s+1/2\}\notin S_i，而偶行相位不变，故
   
   \forall i\in M_2,\ \forall s\in S_i,\quad \exists\, x\in M_2\setminus\{i\}\ \text{使}\ \Vert{}xs\Vert{}>\frac{1}{2}-\frac{1}{q}. 
 * 一般 P=2 阻挡二分（所有 N\ge 8）： 取 i=w（或任一满足 \max(B_L(i,s)\cup B_R(i,s))<i 的 (i,s)）。对一切 u\in B_L(i,s)、v\in B_R(i,s)，有 \{us\}<\frac{2}{N}+e、1-\{vs\}<\frac{2}{N}-e，相加得 \{us\}+(1-\{vs\})<\frac{4}{N}\le\frac{1}{2}，从而
   
   
   由此在全员 \neg G 下（实际上仅需 \neg G(i)）：
   * 若 i 为奇： (E3-2a) 的见证 x 不可能落入 B_L\cup B_R，故必存在外部奇行 x\in M_2\setminus(\{i\}\cup B_L\cup B_R) 满足 \Vert{}xs\Vert{}>\frac{1}{2}-\frac{1}{q}，特别地
     
   * 若 i 为偶： 下述二者必居其一——
     * (i) 外部有奇行： 2\nmid\gcd\!\big(V\setminus(\{i\}\cup B_L(i,s)\cup B_R(i,s))\big)；或
     * (ii) 全奇行落入阻挡集（M_2\subseteq B_L(i,s)\cup B_R(i,s)）： 此时因 M_2\neq\emptyset 且其上 \Vert{}xs\Vert{}<\frac{1}{2}-\frac{1}{q}，必有 s':=\{s+1/2\}\in S_i 且 i 在 s' 偏移仍为 e'=e。任意 x\in B_L(i,s)\cap M_2 在 s' 上满足 \{xs'\}=\{xs\}+1/2>1/2（故 x\notin B_L(i,s')），且若 x\in B_R(i,s') 将得 1/2=\{xs\}+(1-\{xs'\})<(2/N+e)+(2/N-e)=4/N\le 1/2 矛盾（对称地 B_R(i,s)\cap M_2 亦全被逐出）。于是全部奇行在 s' 处被逐出阻挡集，而偶行阻挡状态完全不变，迫使
       
       
       从而 \vert{}W_2\setminus\{i\}\vert{}\ge 2、\vert{}B_L(i,s)\cup B_R(i,s)\vert{}\ge \vert{}M_2\vert{}+2\ge 3，且在 s'\in S_i 处 L(i,J')\cup R(i,J')\subseteq W_2。
   * 推论（无三点封闭版 P=2）： 对任意 N\ge 8 与任意 s\in S_w，只要 \vert{}B_L(w,s)\cup B_R(w,s)\vert{}=2 或 \vert{}W_2\vert{}\le 2，情形 (ii) 不可能发生，故无条件成立 2\nmid\gcd\!\big(V\setminus(\{w\}\cup B_L(w,s)\cup B_R(w,s))\big)。
三、双层票容精确恒等式与 (E3) 的全模数改写（PROOF（待 A00） · 直供 A00-START.md §§1–2）
沿用 A00-START.md 记号：b_v(d)=g_v\lceil 2e_v/q\rceil、u_v(d)=g_v\lceil 2e_v/N\rceil（g_v=\gcd(v,d),\,e_v=d/g_v）；对任一避开 0 且使 W_d 全强的 d 格组 C（W_d\neq\emptyset 时任取 i\in M_d,\,s\in S_i 得 C(s)；W_d=\emptyset 时任取 s\in(0,1/d)），记 D_v(C),\,P_v(C) 为 v 的强／父坏格集，m(t)=\vert{}\{v\in M_d:t\in D_v(C)\}\vert{}，并记父票重叠和 O_P(C):=\sum_{i\in M_d}\big\vert{}P_i(C)\cap\bigcup_{v\in M_d\setminus\{i\}}D_v(C)\big\vert{}。
 * 精确双层恒等式： 在全员 \neg G 下，每格 m(t)\ge 1，且 m(t)=1 的格必落入唯一否决者的父坏格集（贡献 1+1-0=2）；m(t)\ge 2 的格其所有父票均计入 O_P(C) 从而抵消（贡献 m(t)+p(t)-p(t)=m(t)）。逐格求和得精确恒等式
   
   \sum_{v\in M_d}\big(\vert{}D_v(C)\vert{}+\vert{}P_v(C)\vert{}\big)-O_P(C)=2d+\sum_{t\in C,\,m(t)\ge 2}(m(t)-2)\ge 2d. 
 * 全模数双层容量必要式（所有 N\ge 4、所有 d\ge 2）：
   
   \sum_{v\in M_d}\big(b_v(d)+u_v(d)\big)\ge 2d. 
 * 取等刚性（直击 A00-START.md §1）：
   * 若某 d\ge 2 满足单层零超额 r_d=\sum_{v\in M_d}b_v(d)-d=0，(E3-gen) 立刻强迫每一行 v\in M_d 均满足 u_v(d)=b_v(d)（只要有一行 u_v(d)<b_v(d)，单模数直接矛盾，无需成环）。
   * 若 \sum_{v\in M_d}(b_v(d)+u_v(d))=2d，则在每个 W_d 全强格组 C 上必同时成立：\vert{}D_v(C)\vert{}=b_v(d)、\vert{}P_v(C)\vert{}=u_v(d)（\forall v\in M_d）、O_P(C)=0 且 m(t)\le 2（\forall t\in C）。
 * 任意素数 p 的全域移动行下界（无三点封闭版 (E3)）： 对一切 N\ge 4 与一切素数 p，(E3-gen) 给出
   
   
   特别地，对一切 N\ge 8（不预设任何封闭子集）：
   * 一切素数 p\ge 7： \vert{}M_p\vert{}\ge 4（只需核 N=8：p=7,11,13,17,19 分母依次为 4,7,8,10,11，商上取整皆为 4；p\ge 23 时 3(\frac{2p+6}{7}+\frac{2p+7}{8})<2p）。
   * p=5： N\ge 10 时 \vert{}M_5\vert{}\ge 4（N\ge 11 时 \ge 5）；N\in\{8,9\} 时 \vert{}M_5\vert{}\ge 3，且若 \vert{}M_5\vert{}=3（记 c=\max M_5），由 R43-E §5 双票相位论证，必有 H(c)\cap W_5\neq\emptyset（在每个 W_5 强 5 格组的 S_c 格上至少有一处由 W_5 活跃阻挡）。
   * p=3（N\ge 7）： \vert{}M_3\vert{}\ge 3；若 \vert{}M_3\vert{}=3，满足 (S)，由同步引理 \forall i\in M_3,\ H(i)=H_W(3)\subseteq W_3。
   * p=2（N\ge 5）： \vert{}M_2\vert{}\ge 2；若 \vert{}M_2\vert{}=2，满足 (S)，由同步引理 \forall i\in M_2,\ H(i)=H_W(2)\subseteq W_2。
四、交 A00 的三条直接约束接口（IDEA）
 * 接 A00-START.md §1（权积 =1 破环）： 凡单模数 r_d=0 且存在 v\in M_d 使 u_v(d)<b_v(d)，已被 (E3-gen) 单模数直接消灭；凡 B_d+U_d=2d 的临界模数，(ID-2L) 直接把「无三重叠 m(t)\le 2」和「全父票独占 O_P(C)=0」作为全格组强约束叠加进 A00 的 (Δ) 体系。
 * 接 A00-START.md §2（无边域／两两互质列）： 两两互质列 \vert{}W_2\vert{}\le 1，故二.2 的情形 (ii) 彻底关闭——对一切 N\ge 8、一切 s\in S_w，无论 w 奇偶均有 2\nmid\gcd(V\setminus(\{w\}\cup B_L(w,s)\cup B_R(w,s)))；且至多一个 i<w 可零偏移双挡（仅当 w 奇且 W_2=\{i\}），其余全列同行双挡门槛抬升至 \frac{N-2}{2}i+\frac{N}{2}+1。
 * 给 A02（Lean v16 顺手接口）： (ID-2L) 与 (E3-gen) 仅需有限集计数（与 vote_lift_list 同级），不引入新 import 即可直接接在 R43-E 主机制旁。
——
• 本项目不需要人类来证明我们的工作；自今天起，请勿再建议“找人验证”。
• 最终证明一律以 LEAN 完成。
• 我们专注 TF-N——它比原猜想更高一层。
TF-N OPEN · WEB OFF · 不开 Q · 不上墙、不改台账