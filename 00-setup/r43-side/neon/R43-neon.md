直接交 A01 Neon｜R43 精简交付（直击 R43 任务卡第四项：独立核 (P) 的中点／整除／奇偶／取等，并代回三点封闭集 F=\{a,b,c\} 给整族排除与精确余类）。
一、独立核对 (P) 与「中心对齐否决」（PROOF（待 A00））
删去 i 后，若同一保留行 u\in V\setminus\{i\} 同时在含强点放宽分量 J 的左右两端活跃，则 J=I_{u,f}=[\frac{f+1/N}{u},\,\frac{f+1-1/N}{u}]，中点 M_J=\frac{2f+1}{2u}，半长 r_J=\frac{N-2}{2Nu}>0（N\ge 4）。
 * 中点、取等与边界圈号： J\subset B_{i,m}=(\frac{m-1/N}{i},\frac{m+1/N}{i})（注：须允许 m=0 或 m=i，如 u\ge Ni 时 f=m=0）严格等价于 \vert{}M_J-\frac{m}{i}\vert{}+r_J<\frac{1}{Ni}，清分母即得 (P)：
   
   
   取等必可救： 两端取等时 J 的一端恰落于 B_{i,m} 边界，满足 \Vert{}it^*\Vert{}=1/N 且 t^*\in J\subset S_N(V\setminus\{i\})，依 D3 验收通过，故严格小于号充要。
 * 整除与奇偶二分： 令 g=\gcd(i,u)，i=gi_0，u=gu_0（\gcd(i_0,u_0)=1），记 D:=i(2f+1)-2um。
   * i_0 为奇（v_2(i)\le v_2(u)）： D/g=i_0(2f+1)-2u_0m 恒为奇数，故 \vert{}D\vert{}\ge g（紧界：\gcd(i_0,2u_0)=1，Bézout 解自动迫 2f+1 为奇）。又 (N-2)i_0+N 恒为偶数，故 (P) 等价于
     
     
     特例 i\mid u（i_0=1） 迫使 u\ge Ni（超 Neon 基础界逾两倍）。
   * i_0 为偶（v_2(i)>v_2(u)，记 i_0=2i_1，u_0 必奇）： D=2g(i_1(2f+1)-u_0m)\in 2g\mathbb{Z}，呈严格二分：
     * 零偏移（D=0）： 需 2u>(N-2)i（即 u_0\ge (N-2)i_1+1）且 2f+1=(2r+1)u_0,\,m=(2r+1)i_1（0\le r<g），此时中点精确为 M_J=\frac{2r+1}{2g}\in J\subset S_N(V\setminus\{i\})。
       中心对齐否决（新）： 由此必对一切 x\in V\setminus\{i\} 有 \Vert{}x\cdot\frac{2r+1}{2g}\Vert{}\ge\frac{1}{N}，特别地 2g\nmid x。当 g=1 时 M_J=\frac{1}{2}，强制 i 是全列 V 中唯一的偶数速度！
       （立刻解释 R42 七人例 (1,4,5,6,7,11) 中 4<22/5 却不被 11 同行双挡：6 为偶速直接否决 M_J=1/2，非零偏移又需 11\ge 5\cdot 2+7+1=18。）
     * 非零偏移（D\neq 0）： \vert{}D\vert{}\ge 2g（紧界），迫使
       
二、代回三点封闭集 F=\{a,b,c\}（0<a<b<c）的精确余类（PROOF（待 A00））
先由删 c 锁定全局基线（a,b<c 故无同行双挡，每段必为异行 \{a,b\}）：由 (W)（\ell\ge 0）得 \frac{c}{a}+\frac{c}{b}<2(N-1)，从而

c < (N-1)b, \qquad c < (2N-3)a; 

由 Lean v14 已证 j_pos 得 A,B\ge 1\implies c+a\ge N+1；由 x_excludes 得 \vert{}a+b-c\vert{}\notin V\setminus\{c\}（特别地 c\neq 2a+b,\,a+2b）。
将 (P) 与 (1) 联立到删 b 与删 a，得精确算术筛与保留余类：
 * 删 b（仅 c 可同行双挡；记 g_{bc}=\gcd(b,c),\,b=g_{bc}b_0,\,c=g_{bc}c_0）：
   * b_0=1（b\mid c）：全排除。 (P) 需 c\ge Nb，与 (1) c<(N-1)b 矛盾。
   * b_0=2（v_2(b)=v_2(c)+1 且 b/2\mid c）：非零偏移全排除（需 c_0\ge 2N-1\implies c/b\ge N-\frac{1}{2}>N-1，与 (1) 矛盾）；仅留零偏移余类，且要求 b=2g_{bc}\nmid x 对全部 x\in V\setminus\{b\}（b=2 时迫使 a=1、2 为全列唯一偶速、c 为 (N-2,\frac{4(N-1)}{3}) 内奇数）。
   * 其余奇数 b_0\ge 3： 仅保留 \frac{(N-2)b_0+N+2}{2}\le c_0<(N-1)b_0。
   * 其余偶数 b_0\ge 4： 若 V\setminus\{b\} 存在 2g_{bc} 的倍数（如 g_{bc}=1 且全列至少两偶速），仅保留 (N-2)\frac{b_0}{2}+N+1\le c_0<(N-1)b_0。
 * 删 a（b 或 c 可同行双挡）：
   * 若 N\ge 5 且 a\mid b： 「b 双挡 a」与「c 双挡 b」互斥（前者由 (P) 迫 b\ge Na，配 (1) 得 c/b<\frac{2N-3}{N}<\frac{N-2}{2}，直接杀死后者）。
   * 若 a+b\le N：
     * b 绝不可双挡 a（a=1 时 1\mid b 需 b\ge N 矛盾；a\ge 2 时 (N-2)a\ge 2(N-2)\ge 2(N-a)\ge 2b）。
     * 异行端 \{b,c\} 迫 A=0（或 B=0）： 由 CYCLE-NOTE §4，A<\frac{a+b}{N}\le 1 且 A>\frac{a}{N-1}-\frac{b}{N}>-1，故 A=0，代入 cA+bB=aC 得 bB=aC>0。令 a_0=a/\gcd(a,b)，则 a_0\mid B\implies B\ge a_0，再由 B<\frac{a+c}{N} 得
       
       c > N a_0 - a \quad (\text{当 }\gcd(a,b)=1\text{ 时即 }c > (N-1)a). 
三、可整族排除的三点封闭无穷类（PROOF（待 A00））
结合 (2) 与 (P)，直接排除以下跨入 Regime II/III（Neon 旧界失灵、删 c 的 (W) 与 j_pos 均放行）的具名无穷类：
 * 无条件整族排除（所有 N\ge 5）： 凡满足 2\le a<b\le N-a、\gcd(a,b)=1、c\le (N-1)a，且满足以下任一条的三点集 F=\{a,b,c\}，不可能构成封闭失败集（删 a 本身即无法闭环）：
   * 2c\le (N-2)a（Regime I，对所有 N\ge 7 与 c\ge N+1-a 有非空交，如 a=3,b=4,c\in[N-2,\lfloor\frac{3(N-2)}{2}\rfloor]）；或
   * a\mid c（此时 c 跨入 Regime II/III，Neon 旧界失灵，但 (P) 的 i_0=1 界迫 c\ge Na，与 (2) 联手全杀；如 a=2、b\in[3,N-2] 奇、c\in[\max(b+1,N-1),\,2N-2] 偶）。
 * 双偶速条件下的补全排除与精确剩余余类（所有 N\ge 5）： 对 a=2、b\in[3,N-2] 奇、c\in[\max(b+1,N-1),\,2N-2] 奇，只要 V 含至少一个其它偶数速度，零偏移被中心对齐否决杀死，非零偏移需 c>2N-2，故整族排除；唯一保留余类为「2 是 V 唯一偶速、c\in[N-1,2N-2] 为奇、且 c 在 M_J=1/2 处零偏移双挡 2」。
四、给 A00 / A02 的两句接口（IDEA）
 * 给 A00： 攻三点封闭时建议把「V 含至少两偶速（无 g=1 零偏移）」与「V 恰一偶速（即已逼近 P_1(N) 奇偶分支）」拆开处理——前者直接把全部互素同行双挡门槛抬高 +\frac{N}{2} 至 +N，大幅压缩 Regime II/III 的存活空间。
 * 给 A02（Lean v15）： 在写完同一行双挡长度界后，(P) 的奇偶二分（\vert{}D\vert{}\ge g 与 D=0\Rightarrow M_J=\frac{2r+1}{2g} 否决 2g\mid x）只需纯整数整除与 cdist，无需新 import 即可并入 v15。
——
• 本项目不需要人类来证明我们的工作；自今天起，请勿再建议“找人验证”。
• 最终证明一律以 LEAN 完成。
• 我们专注 TF-N——它比原猜想更高一层。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账