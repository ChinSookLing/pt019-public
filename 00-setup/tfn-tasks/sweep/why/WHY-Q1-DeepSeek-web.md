# DeepSeek reply — PT-019 WHY-Q1 驳斥/压力卡 v2

Chat URL: https://chat.deepseek.com/a/chat/s/c253d0b9-06d8-40aa-94f5-a4c862ffd46b
Chat title (auto-generated): 质数界计数法失效
Settings used: New chat, DeepThink ON, Search OFF (web search disabled).
Reply status: generated to completion; no cut-off, no usage-limit message shown.
Text below is verbatim (copied from DeepSeek's own Copy button, markdown retained).

---

WHY-Q1-DeepSeek.md

1. **GAP/TEST：超 p 速度的新增否决面**
- 第一段 \(d\le 2N-p\)：标签 \(t=(2Nj+1)/(2Nd)\) 的新否决条件是
  \[
  \exists m,\quad |v(2Nj+1)-m\,2Nd|<2d,\qquad v>p.
  \]
  典型新形式是 \(v\approx 2Nd\) 的小偏移类；在 \(j=0\) 规范下，\(d\ge2\) 时 \(2Nd\ge4N>L\)，故只剩 \(d=1\) 的 \(2N-1,2N,2N+1\)（超过 \(p\) 且 \(\le L\) 者）。若 \(j\ne0\)，须按同余类逐 \(d\) 核；这是 GAP。按现有范围，每条新速度对第一段至多命中一个 \(d\)。
- 第二段 \(2N-p<d<p-N\)：新增否决者为 \(p+d\)（同余 \(+d\)）、\(2p-d\)（同余 \(-d\)），满足 \(\le L\) 才有效；此外 **速度 \(p\) 本身否决全部第二段标签**，因为 \(p(a/p)=a\)。\(p+d,2p-d\) 每条至多命中一个 \(d\)；\(p\) 可同时命中约 \(2p-3N\) 个第二段标签，最大近 \(N\)。
- 第三段 \(p-N\le d\le N\)：新增为 \(3d,4d\)（\(5d>5(p-N)>2.5N>L\)）。每条 \(v\) 可同时是 \(v/2,v/3\) 或 \(v/3,v/4\) 的倍数，故至多命中 2 个第三段标签。\(p\) 对该段一般只可能经整除 \(d\mid p\) 命中，实际无第三段 \(d\)。

2. **GAP：计数法的代价**
- 若仍按“每条速度最多否决 \(k\) 个标签”的统一计数，最大 \(k\approx 2p-3N\le N\)（来自 \(p\) 吞掉第二段）。要保证 \(N-1\) 行漏标签，需 \(M>k(N-1)\)，最坏约需 \(N(N-1)+1\) 个标签；现有 \(M=N\) 完全不够。
- 若把 \(p\) 单独列型：\(p\) 至多吞 \(m_2\approx2p-3N\le N\)，其余新速度对剩余两段至多 \(k=3\)。则至少要
  \[
  M\ge m_2+3(N-2)+1,
  \]
  最坏约 \(4N\) 个标签。换标签最直接是：第二段改用 \(p\) 不否决的标签（分母不含 \(p\)），或把 \(p\) 行先固定后，为第一/三段各补两套独立标签。
- 最可能失败的 \(d\) 段：第二段 \((2N-p,p-N)\)，尤其 \(p\approx2N\) 时长度近 \(N\)；其次是第三段 \(d\approx N/2\) 附近，因 \(3d,4d\) 同时落入 \(\le L\) 且一个 \(v\) 可兼吞两个标签。状态：GAP/IDEA。

3. **IDEA：候选反例形状**
- \(N-1\) 行候选应形如
  \[
  \{1,\ldots,N\}\setminus\{r,s\}\ \cup\ \{p\},
  \]
  其中 \(r,s\) 优先取第二段，使 \(p\) 一行覆盖它们原本负责的大块标签；若 \(p\) 覆盖不足，则再取
  \[
  \{1,\ldots,N\}\setminus\{r,s,t\}\cup\{p,\,3d\text{ 或 }4d\}
  \]
  型。关键不是标签覆盖，而是这些新速度的坏时间弧能否补上删去 \(r,s\) 留下的整段覆盖。当前只有候选形状，未构造出全封表；不宣称 COUNTEREXAMPLE。状态：IDEA/GAP。

4. **GAP：未消除**
- 未消除的假设是“每条速度至多否决一个标签”。它在 \(v\ge p\) 失效，核心是速度 \(p\) 对第二段的全否决，以及 \(3d,4d\) 对第三段的一速多标签。
- 本次只把失效位置和候选换标签规模定位清楚，没有消除命题真伪缺口。状态：GAP。

TF OPEN · WEB OFF · 不开 Q · 不上墙、不改台账。
