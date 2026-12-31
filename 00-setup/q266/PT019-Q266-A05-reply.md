# PT019-Q266 · A05 DeepSeek 审读回复

- Chat URL: https://chat.deepseek.com/a/chat/s/058f2b26-4c5e-4a42-b315-9b7706492a39
- Chat title: R10审读卡判定
- Settings: DeepThink ON, Search OFF; card sent verbatim as one message, sent once; reply complete (DeepSeek "Thought for 106 seconds").
- Text below is the full text returned by the reply's Copy button (1127 characters), matching the rendered reply which ends 「总评：错」.

---

1. 错：两式一般不相等，差为 \(2(N-q-1)/(Nq)\)，仅 \(N=q+1\) 时相等；按第一式 \(\eta=1-2(k-1)/q-2/N\)，\(\eta>0\) 并不恰等价于 \(k\le\lfloor q/2\rfloor\)（如 \(N=9,q=10,k=5\) 得 \(\eta=-1/45\)）；“奇数 \(N,k=q/2\Rightarrow\eta=2/(Nq)\)”只在第二式/补 \(N=q+1\) 后成立；\(1/M_d<\eta/(2k)\) 确由 \(1+\lfloor t\rfloor>t\) 推出。δ>0 是额外前提 \(q>N-k\)，非由 \(k\le\lfloor q/2\rfloor\) 自动得到。
2. OK：Markov 加联集给 \(\le 3m/(16p^2\delta^2)\le3\eta/16\)；核心位移 \(\le\delta\) 时三角不等式给 \(\|u_\ell(s_0+x)\|\ge1/(N-k)-\delta=1/q\)。
3. OK：W 的频率均为 \(\sum c_\ell u_\ell\)（\(|c_\ell|\le H\)），无 (R) 表示则相应系数为零；平移 \(s_0\) 只增相位因子，负频率由实偶/共轭得到，故可对 \(1\le j\le M_d-2\) 套 (A)，且 \(d=q,N\) 给 \(M_d\) 为 \(d\ge4\) 的倍数。
4. OK：按第一式定义的 \(\eta\)，有 \(\sum 1/M_{d_i}<\eta/2\)，故 \(\sum(2/d_i+1/M_{d_i})<2(k-1)/q+2/N+\eta/2=1-\eta/2\)；再加 \(3\eta/16\) 得 \(<1-5\eta/16<1\)。外来者之间不需要独立性或无关性，逐人矩条件加 union bound 已足够。
5. OK：\(p_*\) 给核心界 \(\le1/192\)；由 \(\delta>0,N\ge11,k=2\) 得 \(q>N-2\)，故 \(q\ge10\)，于是 \(\cos(2\pi/q)>4/5\)；未达 \(b=1/q\) 确给 \(Z\ge4/5\)。两上界函数分别非负且支配失败指示，期望分别为 \(5/9\)（用 \(EZ=0\)）与 \(25/57\)（用 \(EZ=0,EZ^2=1/2\)）；\(1/192+5/9+25/57=32811/32832<1\)，故存在正测度 \(x\) 使两人都过更严的 \(b\)。未找到反例。
总评：错
