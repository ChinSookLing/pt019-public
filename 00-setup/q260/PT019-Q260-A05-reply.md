# PT-019 Q260 non-author review (A05) — DeepSeek answer

Chat URL: https://chat.deepseek.com/a/chat/s/eebbc88c-ed04-4936-9a90-50e576d698a1
Chat title shown in sidebar: 四人引理审读
Settings: New chat, DeepThink ON, Search OFF
Attachment: PT019-Q260-card.txt — uploaded successfully, shown as "TXT 11.46KB". No "read only N%" / partial-read notice appeared anywhere on the page.
Note: the first response hit DeepSeek's output limit while still in the thinking block; the page's "Continue" button was pressed once and the answer then completed ("Thought for 260 seconds").

## Final answer, verbatim (copied from the page's copy button)

1. **OK**：$D=A(f_b+1)-Bf_a$ 与交集长度公式可逐项还原；$S$ 偶或 $S$ 奇且 $B-A\ge2$ 时可达宽度 $1/(2b)$，只剩 $B=A+1$。该分支中 $c\le3a$、$A\ge2,c>3a$、$A=1$ 的三种情形及 $c=3a,10a/3,4a$ 等号端点均对，故充要条件确为 $b=2a,\ 3a<c<10a/3$。

2. **OK**：把 $\delta=(c-3a)/a$ 代入，$j$ 的公式正是首个使 $(2j+1)\delta\ge(1-3\delta)/4$ 的整数；整数性给 $\delta\ge1/a$，且此分支实际 $a\ge4$，故 $j\le\lceil a/8\rceil$、$k=3j+2<c$。$T\le z<1/2$、同宽取最早及 $t=(4k+1)/(4c)$ 的三人合格性均成立；$(4,8,13)$ 得 $k=2,t=9/52$，距整数分别约 $4/13,5/13,1/4$，通过。

3. **OK**：$B_x$ 的取法保证从较严核心解移动 $J$ 后核心仍过；$E_y$ 是长度 $L$ 区间内该速率开禁区总长的上界。条件 (2) 下，单开区间因长度不超 $L$ 不能盖住闭段，两个以上开区间若覆盖闭段必有正重叠，故总占长严格超 $L$，矛盾。所得 $t$ 使未删者至少 $B_x$，在 $[t-d,t+d]$ 上损失至多 $xd$，保持 $1/N$；越出 $0$ 或 $1$ 会包含整数点而与正门限矛盾。

4. **OK**：由 (1) 的系数确有 $Y\ge nZ$，加之 $W\ge Y$ 得 $Z/W\le1/n$，故 $B_Z=1/n$；$y\le W$ 且 $1/(N-1)\le2/N$ 给 $B_y\le2/N$。随后
   \[
   \sum E_y\le \frac{4(k-1)}N L+\frac4N\sum_{y\in H}\frac1y
   \le \frac{4(k-1)}N L+\frac{4(k-1)}{NY}\le L
   \]
   的最后一步等价于 (1)；第一条件 $2B_y/y\le4/(NY)\le L$ 也可由 (1) 及 $k\ge2$ 补出。

5. **OK**：前缀公式中一周期有 $2h-1$ 票，余数段左、右两侧计数分别为 $\min(r,h)$ 与 $\max(0,r-p+h-1)$，正确。总票数至多 $DL$，格点数 $DL+1$，每次保留“点数多于票数”的半段，故至多 $\lceil\log_2(DL+1)\rceil$ 步。等号例算得 $B_{90}=4/39,B_{180}=5/39,L=1/270,D=7020$，两项上界和为 $4/1755+1/702=1/270$，格点数 $27$，五步；取左半规则可得 $t=53/540$，再取 $t-d=53/540-1/3510=229/2340$，快速者 $270$ 的相位为 $11/26$，合格。

6. **GAP**：有若干可补但未明写的假设：§3 分组证明仍默认先排除“删除者与留下者同速”的情形；§4 默认核心解可取有理数（虽可由整数端点的交集推出）；二分若两边都可保留时未指定取哪一半，因此等号例的 $53/540$ 依赖“取较早半段”的具体实现；§2 的 $a\ge4$ 也未写出推导（可由 $3a<c<10a/3$ 有整数解推出）。这些均非反例，但应显式声明。

GAP
