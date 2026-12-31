# Qwen R34 cost challenge — independent review (PT-019 TF-N)

Date: 2026-12-19 (CST). Site: chat.qwen.ai, signed in as Chin Sook Ling ([redacted]).
New chat created; Thinking mode selected, Web search left OFF. Model shown: Qwen3.7-Plus.
Chat URL: https://chat.qwen.ai/c/3036b155-a873-4490-98a0-f7c5113d2487

## Attachments uploaded with the message
- COST-CHALLENGE.md (4.0 KB)
- challenge34.py.txt (3.1 KB)
- challenge34.out.txt (751.0 B)

## Message sent (verbatim text of /workspace/work/r34f/up/card.txt)

```
PT-019 TF-N｜R34 成本挑战 非作者审读（A00 新推导，IDEA＋TEST）
附件：COST-CHALLENGE.md（主文）、challenge34.py.txt（符号验算程序原文）、challenge34.out.txt（输出）。
背景：C16L = 固定维格点判定（LLL 约化 + Babai + 分层逐层向外搜索）。A00 声称：对族 r=1024+60z，R=r²，D=5R，U=(R,R+r+1,R+r,2R+2r+1)，n=5，单独执行现行 C16L 时，实际一维叶节点数 ≥ 2⌊r/30⌋−1，故不是位长多项式。
请逐题答「对／错／无法判定」并给理由，不要写暴力搜索程序：
1. 对 z=0，b₁、b₂、b₃ 是否都在格 {(k, k·U mod D)} + D·Z⁴ 中？（手算其中一条）
2. b₁..b₃ 的 Gram–Schmidt 是否给出 g₂=(5r,0,0,−5r,−5r)，g₃=(0,R,0,0,0)？
3. 「2N−(2q−1)H 与 (2q+1)H−2N 系数全非负且常数项正 ⇒ 整个 z≥0 半轴取整都为 q」这一论证是否成立？
4. 第二层投影中心 β=−r/6（ℓ=2 或 3）是否正确？
5. 剩余点第四格 = −5rj ≥ R 是否推出 j ≤ −r/5，从而 |j−j₀|≤⌊r/30⌋−1 的所有 j 都失败？
6. 程序是否必然在首次成功前访遍这 2h+1 个整数（逐距离向外展开 + 整盒投影半宽）？
7. 适用域：这是否只否定「单独执行 C16L 的多项式成本」，而不否定「C24c 失手后才调用」的默认组合？
8. 有无失效等式、反例或必要修补？
最后给总体：成本下界推导 TEST／GAP／COUNTEREXAMPLE。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
```

## Qwen answer — full verbatim (copied from the page's Copy button)

# PT-019 TF-N｜R34 成本挑战 审读答复

## 逐题判定

### 1. 对
手算 b₃（z=0，r=1024，R=1048576，D=5242880）：
- b₃ = (-1024, 1048576, -1024, 0, -1024)
- 设 b₃ = a₀v₀ + a₁v₁ + a₂v₂ + a₃v₃ + a₄v₄
- 第0格：a₀ = -1024
- 第1格：-1024·R + a₁·D = R → a₁ = (R+rR)/D = R(1+r)/(5R) = (1+r)/5 = 1025/5 = **205** ✓
- 第2格：-1024·(R+r+1) + a₂·D = -r → a₂ = (rR+r²)/D = r(R+r)/(5R) = (1+r)/5 = **205** ✓
- 第3格：-1024·(R+r) + a₃·D = 0 → a₃ = r(R+r)/D = **205** ✓
- 第4格：-1024·(2R+2r+1) + a₄·D = -r → a₄ = 2r(R+r)/D = **410** ✓

全族 r=1024+60z 时 (1+r)/5 = 205+12z 恒为整数，故 b₁、b₂、b₃ 均在格中。

### 2. 对
- g₁ = b₁ = (5r, 0, 5r, 0, 5r)
- b₂·g₁ = 25r²-25r - 25r - 25r²-25r = -75r；g₁·g₁ = 75r²
- g₂ = b₂ - (-75r/75r²)·g₁ = b₂ + (1/r)·g₁ = (5r-5+5, 0, -5+5, -5r, -5r-5+5) = **(5r, 0, 0, -5r, -5r)** ✓
- b₃·g₁ = -5r²-5r²-5r² = -15r²；b₃·g₂ = -5r²+5r² = 0
- g₃ = b₃ - (-15r²/75r²)·g₁ = b₃ + (1/5)·g₁ = (-r+r, R, -r+r, 0, -r+r) = **(0, R, 0, 0, 0)** ✓

### 3. 对
若 2N-(2q-1)H 与 (2q+1)H-2N 系数全非负且常数项正，则对所有 z≥0：
- 2N-(2q-1)H > 0 → N/H > q-1/2
- (2q+1)H-2N > 0 → N/H < q+1/2

故 q-1/2 < N/H < q+1/2，取整必为 q。论证有效。

### 4. 对
c = (D/2,…,D/2)，g₂ = (5r,0,0,-5r,-5r)，‖g₂‖² = 75r²
- (c-ℓb₃)·g₂ = 5r(D/2+ℓr) - 5r(D/2) - 5r(D/2+ℓr) = -5rD/2
- β = (-5rD/2)/(75r²) = -D/(30r) = -5R/(30r) = -r²/(6r) = **-r/6** ✓

ℓ=2 与 ℓ=3 结果相同（因 b₃·g₂=0）。

### 5. 对
- 剩余点 ℓb₃+ib₁+jb₂ 第4格 = ℓ·0 + i·0 + j·(-5r) = **-5rj**
- 合格条件：-5rj ≥ R → j ≤ -R/(5r) = -r/5
- j₀ = floor(-r/6+1/2) ≈ -r/6 > -r/5
- h = floor(r/30)-1，范围 |j-j₀|≤h 内：
  - j₀+h ≈ -r/6+r/30-1 = -2r/15-1 > -r/5（因 r>15）
  - j₀-h ≈ -r/6-r/30+1 = -r/5+1 > -r/5
- 故范围内所有 j 满足 -r/5 < j < 0，即 -5rj < R，全部失败 ✓

### 6. 对
- 整盒投影半宽 = (11R/2-1)/(15r) = 11r/30 - 1/(15r) ≈ 11r/30
- 投影范围 [j₀-11r/30, j₀+11r/30] ≈ [-r/6-11r/30, -r/6+11r/30] = [-8r/15, r/5]
- 包含 [-r/5, 0] 内所有整数
- 逐距离向外展开必在首次成功前访遍 |j-j₀|≤h 的 2h+1 个整数
- 每个均呼叫一维叶且失败 ✓

### 7. 对
- 此推导仅否定"单独执行 C16L 的多项式成本"
- "C24c 失手后才调用"的受限域是否有同样坏例，文档标记为 **OPEN**
- 六个具体样本由 contact 提前解出，不能由命题1推翻命题2

### 8. 无失效等式或者反例
必要修补：
- 最明显剪枝：以真切片第四格推出 j≤-r/5
- 但仅修此格仍旧缺全局成本证明
- R35 如获批准，应优先处理降维后真切片，或者交完备替代

## 总体判定

**TEST**

推导正确，程序验证通过（35次消减、10次换边、0次平手、GS正交性成立），六组输出叶数均符合下界 2⌊r/30⌋-1。成本下界 Θ(r) = Θ(2^{位长/2}) 成立，非位长多项式。适用域明确：仅否定单独 C16L，默认组合域 OPEN。

## Verdict summary

| Q | Verdict |
|---|---------|
| 1 | 对 (OK) |
| 2 | 对 (OK) |
| 3 | 对 (OK) |
| 4 | 对 (OK) |
| 5 | 对 (OK) |
| 6 | 对 (OK) |
| 7 | 对 (OK) |
| 8 | 无失效等式或者反例 (no invalidating equality / no counterexample; repairs suggested) |
| Overall | TEST |

Note: invisible Unicode directionality/format marks that Qwen's copy output contained were removed for readability; all visible characters, wording and markdown are verbatim.
