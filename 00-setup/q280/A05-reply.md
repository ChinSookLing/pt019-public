# PT-019 Q280 — Seat A05 (DeepSeek) reply

- Site: chat.deepseek.com (signed in as [redacted] via Google, existing session)
- Chat URL: https://chat.deepseek.com/a/chat/s/2499ae1a-4187-4980-87b2-460bda45e716
- Chat title (auto): 复核PT019-Q280
- Settings: DeepThink ON, Search OFF
- Attachment: /workspace/work/q280.txt (accepted, shown as "q280.txt — TXT 4.05KB")
- Message sent once: 请按附件 PT019-Q280 复核卡作答（你是席位 A05 DeepSeek），完整读完附件，用你自己的推理，不联网。
- Reply: "Thought for 96 seconds", then complete answer. Copy clicked once; clipboard returned 2263 characters (not truncated) and matches the rendered page end-for-end (11 numbered OK steps + 小问题 section + closing line). No Regenerate used.

## Full reply (verbatim, as copied)

复核结论：主证明与五人反例的关键步骤均 OK；未发现 GAP 或错。以下逐步列。

1. OK — $h=\lfloor Ws+1/2\rfloor$，由 $W$ 不安全得 $|Ws-h|<1/N$，故 $t_-=h/W-1/(NW)<s<t_+=h/W+1/(NW)$，且 $t_\pm\in(0,1)$。$h=0,W$ 会迫使较慢者也不安全，排除正确。
2. OK — 端点处 $\|Wt_\pm\|=1/N$，故 $W$ 本人恰好合格。
3. OK — 任一端点否决者 $x$ 有 $1/(N-1)\le\|xs\|<1/N+2x/(NW)$，从而 $x>W/[2(N-1)]$。
4. OK — 若 $x$ 不可用，则存在速度为 $Nx$ 的正倍数；因 $Nx>W/2$，倍数只能为 1，即列表中有速度 $Nx$。且 $N(Nx)=N^2x>W$，所以 $Nx$ 本身可用。
5. OK — 特别核 (1) 严格不等式链：因 $\|xt\|<1/N$，
   \[
   \|Nxt\|\le 1-N\|xt\|<\frac{2x}{W}-\frac1{N-1}\le\frac2N-\frac1{N-1}<\frac1N .
   \]
   第一步对任意 $a=N\|xt\|<1$ 有 $\|Nxt\|\le\min(a,1-a)\le1-a$；第二步用 $\|xt\|>1/(N-1)-2x/(NW)$；第三步用 $x\le W/N$；末步等价于 $N-2<N-1$。严格号均成立。因此 $Nx$ 否决同一端，且因严格 $<1/N$，不可能等于恰好合格的 $W$。
6. OK — 特别核 (2) 同一人 $v$ 不能同时否决两端：若两端在同一禁区，居中的 $s$ 也被否决，违反删 $W$ 后 $\|vs\|\ge1/(N-1)>1/N$；若在两个不同禁区，则两端相位差严格 $>1-2/N$，而实际相位差只有 $2v/(NW)<2/N\le1-2/N$（$N\ge4$），矛盾。故左右否决者互异。
7. OK — 替换后左右各得一位互异可用锚点 $x,y$，且均不同于 $W$；$W$ 自身可用（$NW>W$），故至少三位可用锚点。定理结论成立。
8. OK — 速度大小限制：从 $s$ 到左右禁区的移动量分别严格超过 $1/[N(N-1)x]$、$1/[N(N-1)y]$，相加得 $W(1/x+1/y)<2(N-1)$。$P,Q$ 的正性、$NP<W+x$、$NQ<W+y$、同余与下界 $(N-1)(yP+xQ)\ge W(x+y)$ 均与前述模距离计算一致。
9. OK — 特别核 (3) 五人反例：$N=5$，$V=(6,30,34,35)$，$W=35$，$s=3/8$。删 $35$ 后 $6,30,34$ 的距离均为 $1/4=1/(N-1)$，恰好合格；$W$ 距离为 $1/8<1/5$，不安全。$h=13$，故 $t_-=64/175$、$t_+=66/175$。
   - 左端：$6t_-=384/175$，距整数 $2$ 为 $34/175<1/5$；同时 $30t_-=1920/175$ 距 $11$ 为 $5/175<1/5$。$6$ 恰由 $5\cdot6=30$ 替换。
   - 右端：$34t_+=2244/175$，距 $13$ 为 $31/175<1/5$；$6,30$ 在右端合格。
   因而两端都失手。可用锚点为 $30,34,35$：$5\cdot6=30$ 使 $6$ 不可用，而 $5\cdot30,5\cdot34,5\cdot35$ 均大于最大速度。恰三个可用锚点。
10. OK — “全组另有 $1/4$”：$s=1/4$ 时删 $35$ 后三人距离均为 $1/2\ge1/4$，且 $35s=8.75$ 距整数 $1/4>1/5$，$W$ 安全。它与 $s=3/8$ 的反例不冲突。
11. OK — 量词结论“最小反例至少三个可用锚点”由至多两个可用锚点时可直接接回 $W$ 得到；没有误推成“三个已足以”。

### 小问题：恰三个可用锚点时，能否用 $Nx,Ny$ 分母限制换 $s$ 或换被删者

[TEST/COUNTEREXAMPLE] 五人组正好检验这一点：左右可用否决者为 $x=30$、$y=34$。但
\[
Nx=150>35=W,\qquad Ny=170>35=W.
\]
因此“$Nx,Ny$ 不整除列表中任何速度”自动真空成立，分母限制不提供任何新信息；而 $s=3/8$ 仍两端失手。故仅凭 $Nx,Ny$ 的分母限制不能排除恰三个可用锚点的反例。

[IDEA] 可分两类看：若 $Nx\le W$ 或 $Ny\le W$，分母限制可能有内容，可继续套 $P,Q$ 的同余与下界；若 $Nx>W$ 且 $Ny>W$（五人组即此类），限制自动满足，必须另加模条件或换删者论证。

[TEST] “换一张子时间”在五人组中确实可换到 $s=1/4$ 使 $35$ 安全，但这只说明存在另一张安全子时间；最小反例只要求存在一张失手子时间，故不能用“总能另换一张”否定 $s=3/8$ 的反例资格。换被删者则需要另立量词，不能从当前 $Nx,Ny$ 限制直接推出。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账。
