# PT-019 Q266 recheck — A05 DeepSeek reply (re-judgement of item 1 under q=N−1)

Chat: https://chat.deepseek.com/a/chat/s/058f2b26-4c5e-4a42-b315-9b7706492a39 ("R10审读卡判定")
Settings: DeepThink ON, Search OFF. Reply generated 2026-12-16 (~21:04 +08), "Thought for 27 seconds".
Text below is the reply captured via its Copy button (single click, no Regenerate).

---

1. OK：在 \(q=N-1\) 下，\(\eta=1-\frac{2(k-1)}q-\frac2N=\frac{q-2k}q+\frac{2(N-q)}{Nq}=\frac{q-2k}q+\frac2{Nq}\)；因 \(q-2k\) 为整数且 \(N\ge5\)，\(\eta>0\iff q-2k\ge0\iff k\le\lfloor q/2\rfloor\)；奇数 \(N\) 时 \(q\) 偶、\(k=q/2\) 给 \(\eta=2/(Nq)\)；\(\delta>0\iff q>N-k\iff k>1\)，由 \(k\ge2\) 保证；且 \(1+\lfloor 2k/(\eta d)\rfloor>2k/(\eta d)\) 故 \(M_d>2k/\eta\)，即 \(1/M_d<\eta/(2k)\)。
2. OK：维持 OK；Markov＋联集给核心超标 \(\le3m/(16p^2\delta^2)\le3\eta/16\)，且 \(\|u_\ell(s_0+x)\|\ge1/(N-k)-\delta=1/q\)。
3. OK：维持 OK；\(W\) 频率为 \(\sum c_\ell u_\ell\)（\(|c_\ell|\le H\)），无 (R) 表示给 \(1\le j\le M_{d_i}-2\) 的矩消失（\(s_0\) 只添相位，负频率由共轭），且 \(d_i=q,N\) 均为 \(\ge4\) 的整数、\(M_{d_i}\) 为 \(d_i\) 的倍数，可套 (A)。
4. OK：维持 OK；\(\sum 2/d_i=1-\eta\)，\(\sum1/M_{d_i}<\eta/2\)，故外来者失败和 \(<1-\eta/2\)，加核心 \(3\eta/16\) 得总失败 \(<1-5\eta/16<1\)；逐人矩条件＋union bound 已足，不需外来者间独立性或无关性。
5. OK：维持 OK；\(p_*\ge6\sqrt m/\delta\) 给核心 \(\le1/192\)；\(q\ge10\) 给 \(\cos(2\pi/q)>4/5\)，未达 \(b\) 则 \(Z\ge4/5\)；两上界函数均非负且支配失败指示，期望分别为 \(5/9\)（用 \(EZ=0\)）与 \(25/57\)（用 \(EZ=0,EZ^2=1/2\)）；\(1/192+5/9+25/57=10937/10944<1\)，故存在正测度 \(x\) 使两人都过更严的 \(b\)；未找到反例。
总评：TEST
