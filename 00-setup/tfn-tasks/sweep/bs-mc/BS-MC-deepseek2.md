[DeepSeek] · [#1ABC9C]

IDEA（Q3）取素数分母族 \(D=p\in(N,2N]\)，候选时间  
\[
T=\left\{\frac ap:1\le a\le p-1\right\}.
\]
则 \(|T|\approx\sum_{p\in(N,2N]}(p-1)\approx cN^2/\log N\)。

对固定行 \(w\)：
- 若 \(p\nmid w\)，则 \(w\) 在单位群里是置换；因 \(p/N<2\)，距 0 或 \(p\) 小于 \(p/N\) 的非零余数至多 2 个，故该行挡住 \(T\) 中至多 2 个 \((p,a)\)；
- 若 \(p\mid w\)，则该行挡住全部 \(p-1\le 2N\) 个。

于是  
\[
\sum_w f(w,N)\le 2m\pi(N,2N)+2N\cdot I,
\]
其中
\[
I=\sum_w \#\{p\in(N,2N]:p\mid w\}.
\]

卡点（GAP）：C1 只给 \(k(w)\le \log H/\log N\le 2N\)，所以 \(I\le 2N^2\)，代回得到 \(O(N^3)\)，远大于 \(|T|\approx N^2/\log N\)。因此纯大素数分母的鸽笼计数不够；需要的是 \(I\) 的强上界（最好 \(I\le cN/\log N\)）。但 C4 对 \(p>N\) 不生效，因为它的启动条件是 \(N\ge 2p^2\)。下一步应把 \(T\) 改成小分母 \(q\le N^\delta\)，使整除罚项降为 \(O(1)\)；唯一剩下的难点是控制 \(\sum_q 1/\gcd(w,q)\) 的叠加常数。