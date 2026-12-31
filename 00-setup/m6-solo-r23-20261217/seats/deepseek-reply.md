# DeepSeek reply — PT-019 · M6 R23 非作者审读卡

Chat URL: https://chat.deepseek.com/a/chat/s/896bfa33-a3c1-4f08-8585-719ffaf8f670
Chat title (auto-generated): 审读卡数学项判定
Settings: DeepThink ON, Search OFF. Signed in as [redacted]. Message sent once; no regeneration; reply completed (no Stop/Continue shown; "Thought for 73 seconds").

Reply below is the markdown copied from the page via its Copy button (first 2,246 characters; the
clipboard read truncated mid-formula), followed by the remaining lines reconstructed from the rendered
page (marked), so the final 总评 is included.

---

逐项审读如下（只审数学，按题面前提）：

**第1项：OK**
- 闭窗长度 \(\Delta=R-s\)，锚点圈号跨度 \(J\le v\Delta\) 成立。
- (i) \(v\le u\)：\(J\le v\Delta\le u\Delta\le B\)。取 \(W=0,a=0\)，\(b\) 为 \(w\bmod v\) 的最小绝对余数，则 \(|b|\le v/2\)，故 \(|b|J\le (v/2)B\le Bv\)。满足工具条件。
- (ii) \(v>u\)：\(v\) 为前两大之一。以另一前两大 \(w^*\) 的模 \(v\) 余数为 \(W\)：对 \(w^*\) 取 \((a,b)=(1,0)\)，对锚点取 \((0,0)\)，对其余 \(w\le u\) 取 \((0,w)\)。因 \(wJ\le u\,v\Delta\le Bv\)，条件成立；且 \(1\le B\)。
- 至多两种速度时 \(u=0\)，窗取整个；两种速度时上述(ii)可用，一种速度时可直接取 \(W=0,a=b=0\)。不影响结论。
- 故在 \(d=1\) 前提下，该窗可精确判定最早点或判空。

**第2项：OK**
- \(q\) 失手意味着对某行 \(w\)，\(wq\) 严格位于某开禁弧 \((m-1/N,m+1/N)\) 内，其中 \(m=\lfloor wq+1/2\rfloor\)。
- 该行向右离开此禁弧的时刻正是 \((m+1/N)/w\)，且此前一直留在同一开禁弧内。
- 取所有失手行出口的最大值 \(s\)，达到最大值的那一行在整个 \([q,s)\) 内仍处于同一开禁弧，故 \([q,s)\) 无安全点。端点 \(s\) 未断言，正确。

**第3项：OK**
- 对一行速度 \(w\)，相位长度 \(wT=h+z\)。在任意起点，长度 \(h+z\) 的相位区间与周期禁弧的交测度至多 \(h\lambda+\min(z,\lambda)\)。
- 换算到时间轴，该行禁区总长至多 \((h\lambda+\min(z,\lambda))/w\)。
- 各行禁区长之和若严格小于 \(T\)，则这些开禁区的并集不能覆盖长度为 \(T\) 的闭窗，故窗内至少存在一个安全点。理由成立。

**第4项：GAP**
- 传递不变量的核心推理本身成立：增加约束行不会恢复旧解；命中旧前缀最早点时，任何完整解不可能更早；判空到右端时，后续完整解只能从右端之后找。因此若每次窗判定都确实完备，"命中即全局最早"成立。
- 但关键缺口是：第4项直接调用第1项作"精确判定"，而第1项的完备性只断言在 **\(d=1\)** 时成立；第4项没有说明、也没有限制当前前缀的约束组必满足 \(d=1\)。一般不同正整数速度前缀不能由题面自动推出这一条件。因此"精确判定最早或判空"的调用条件缺失，导致后续排除与全局最早结论缺少依据。
- 次要记号缺口：当前缀至多两行时 \(u=0\)，区间右端写成 \(\min(1/2,s+N/u)\) 会分母为零；虽可按第1项"窗可取整个"解释为 \(1/2\)，但卡面未在该式处说明。
- 若题目另有全局默认"第4项所有当前约束组均取 \(d=1\)"，则第4项可转 OK；按当前卡面严格判为 GAP。

**第5项：OK**
- (a) 速度 \(1\) 迫使 \(t\ge 1/N\)；在 \(t=1/N\) 时，除末行外所有速度相位均在安全区间内，故最早为 \(1/N\)。
- (b) 末行 \(K+N\) 在 \(t=1/N\) 的相位为
  \[
  \frac{K+N}{N}=\frac K N+1\in\mathbb Z,
  \]
  出口为
  \[
  \frac{1/N+1/N}{?}\quad\text{具体为 } \frac{1/N+m}{K+N}
  = \frac1N+\frac{1}{N(K+N)}.
  \]
  其他行在 \(1/N\) 均未失手，故移动量正确。
- (c) 速度 \(N-1\) 在 \(1/N\) 位于相位 \(1-1/N\) 的边界，随后进入开禁弧；退出到右边界 \(1+1/N\) 需相位增量 \(2/N\)，时间增量 \(2/[N(N-1)]\)。故在 \(s=1/N+1/[N(K+N)]\) 已处于开禁弧，直到 \(1/N+2/[N(N-1)]\) 才退出。
- (d) 末窗右端为
  \[
  1/N+\frac1{N(K+N)}+\frac{N}{K+1}.
  \]
  给定不等式保证该右端早于 \(N-1\) 行的退出时刻，因此整窗被该行开禁弧否决；且右端远小于 \(1/2\)，按规则回 OPEN。计算与不等式均成立（\(K=N(N-2)m\) 且 \(m\ge N^2\) 足以保证第二个不等式）。
- (e) \(K\equiv0\pmod{N-2}\)。速度 \(1,\dots,N-5,N-1,K+1,K+2,K+N\) 模 \(N-2\) 的余数分别非零；任何非零余数 \(r\in\{1,\dots,N-3\}\) 给出分数 \(r/(N-2)\)，满足

[clipboard copy ends here — following lines reconstructed from the rendered page]

  \[
  \frac1{N-2}>\frac1N,\qquad 1-\frac1{N-2}<1-\frac1N,
  \]
  故 \(t=1/(N-2)\) 合格。

**总评：**
- OK：第1、2、3、5项。
- GAP：第4项。主要缺口是调用第1项时未保证 \(d=1\)；另有 \(u=0\) 时 \(s+N/u\) 的分母记号问题（可解释性补丁，非主缺口）。
