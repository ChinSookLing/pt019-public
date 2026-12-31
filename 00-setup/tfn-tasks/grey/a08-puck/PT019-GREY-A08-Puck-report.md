# PT-019｜灰格任务回执（A08 Puck → A03 Hesper / A00 Astra）

- **日期**：2026-12-24（+08）
- **席位**：A08 Puck（承接原派 5E-1 与暂代 GLM 的 5D-2 $k \ge 2$）
- **约束核对**：WEB OFF · 全程仅用 Python 3 标准库（`math` / `fractions.Fraction` / `itertools`）精确整数与有理数运算（零浮点）· 状态仅标 `TEST` / `COUNTEREXAMPLE` / `IDEA` / `GAP`（不签 `PROVED`）· 不上墙、不改台账。
- **可重放产物（2× 重放逐字节一致 `REPLAY_2X_IDENTICAL=OK`）**：
  - 核对脚本：`/workspace/pt019-courier-20261224/puck_a08/puck_a08_check.py`
    - SHA-256: `a58bc70c80061f93fcf9489fab3f2d69da3e28a712b50247e113dddeb4531dae`
  - 核对输出：`/workspace/pt019-courier-20261224/puck_a08/puck_a08_output.txt`
    - SHA-256: `b3ebcd4124ec0fca06f77f8afa078b374b56ed1a1601fb282184af62ee3c8069`

---

## P1（5E-1）单行条件全过、双端条件不过的输入与有向图循环

### 1. 精确定义核对
对速度列 $V$（$|V|=N-1$ 个互异正整数，本原 $\gcd(V)=1$）：
- **单行推论有向图 $G(V)$**：顶点为 $V$，有向边 $w \to u$（$u \in V \setminus \{w\}$）存在当且仅当
  $$N \cdot g \cdot \left\lceil \frac{w}{(N-1)g} \right\rceil < w + u, \qquad g = \gcd(w, u).$$
- **双端三式**：删去 $w$ 后，$V \setminus \{w\}$ 的某 $1/N$-安全连通分量 $[L, R]$（$L = \frac{Na+1}{Nu}$，$R = \frac{Nb-1}{Nv}$，且含 $V \setminus \{w\}$ 的 $1/(N-1)$-安全点），对单一整数 $\ell$ 令 $A = u\ell - wa$、$B = wb - v\ell$，要求同 $\ell$ 满足：
  $$(1)\ |NA - w| < u, \qquad (2)\ |NB - w| < v, \qquad (3)\ (N-1)(vA + uB) \ge w(u+v).$$
  注：$vA + uB = w(ub - va)$ 与 $\ell$ 无关，式 (3) 等价于 $(N-1)(ub-va) \ge u+v$（分量宽度足以容纳端点的 $1/(N-1)$-安全点）。

---

### 2. 最小输入与逐式整数核对（`TEST` / `COUNTEREXAMPLE`）

#### (A) 严格按 $(N, \sum V)$ 字典序最小的输入：`N = 3, V = (3, 4)`（`sum = 7`）`TEST`
- **最小性穷举（`TEST`）**：在 $N=3$、$\sum V \le 7$ 的全部本原列 $(1,2),(1,3),(1,4),(2,3),(1,5),(1,6),(2,5),(3,4)$ 中，仅 $(3,4)$ 满足每点出度 $\ge 1$。
- **单行推论逐边核对**：
  - $3 \to 4$：$g=1$，$\lceil 3/2 \rceil = 2$，$\text{LHS} = 3 \cdot 1 \cdot 2 = 6 < 7 = 3+4$（PASS）。
  - $4 \to 3$：$g=1$，$\lceil 4/2 \rceil = 2$，$\text{LHS} = 3 \cdot 1 \cdot 2 = 6 < 7 = 4+3$（PASS）。
  - 邻接表：$\{3:[4],\ 4:[3]\}$，最小出度 $= 1 \ge 1$。
- **双端三式逐式整数核对（取 $w=4$，$V\setminus\{4\}=\{3\}$ 的 $1/3$-安全分量 $[L,R] = [1/9, 2/9]$）**：
  - $u=3, a=0, v=3, b=1$，$L = (3\cdot 0+1)/(3\cdot 3)=1/9$，$R = (3\cdot 1-1)/(3\cdot 3)=2/9$（两端均满足单行边 $4 \to 3$）。
  - 分量内含 $V\setminus\{4\}$ 的 $1/2$-安全点 $t = 1/6$（$\|3 \cdot 1/6\| = 1/2 \ge 1/2$）。
  - 式 (3)：$vA+uB = 4(3\cdot 1 - 3\cdot 0) = 12$，$(N-1)(vA+uB) = 24 \ge 24 = 4(3+3)$（成立）。
  - 式 (1) $|3(3\ell) - 4| < 3 \iff 1 < 9\ell < 7$：**无整数解**（$\ell \in \varnothing$）。
  - 式 (2) $|3(4 - 3\ell) - 4| < 3 \iff 5 < 9\ell < 11$：仅 $\ell = 1$（$B=1, |3\cdot 1-4|=1<3$）。
  - 共同 $\ell$ 集合：$\varnothing \cap \{1\} = \varnothing$（**不存在同 $\ell$ 同时满足三式**）。
  - （对称地，$w=3$ 在 $[1/12, 1/6]$ 上式 (1) 仅 $\ell=0$、式 (2) 无解，共同 $\ell = \varnothing$。）

#### (B) 额外满足 `to_opus_COMMON.md` §1 全部前提的最小输入：`N = 4, V = (1, 4, 6)`（`sum = 11`）`TEST`
- **为何 $N=3$ 无 §1-合法列（`IDEA`）**：对任意 $N \ge 3$，若 $B = \max V$ 有出边 $B \to u$，则 $B + \frac{B}{N-1} \le N g \lceil B/((N-1)g) \rceil < B + u \implies B < (N-1)u$。在 $N=3$ 时 $u = \min V$ 是唯一另行，故与 §1 的 $B > (N-1)\min V$ 直接矛盾。因此满足 §1 前提的最小 $N$ 必 $\ge 4$。
- **§1 前提核对**：$\gcd(1,4,6)=1$；$B=6 > 3\cdot 1 = 3$；$1\mid 1,\ 2\mid 4,\ 3\mid 6,\ 4\mid 4$ 全部成立。在 $N=4$、$\sum V \le 11$ 的 §1-合法列中，$(1,3,4)$ 的 $4$ 出度为 $0$，故 $(1,4,6)$ 为最小。
- **单行推论逐边核对**：
  - $1 \to 4$（$4<5$ PASS）、$1 \to 6$（$4<7$ PASS）、$4 \to 6$（$g=2, 8<10$ PASS）、$6 \to 4$（$g=2, 8<10$ PASS）；$4 \to 1$（$8\not<5$）、$6 \to 1$（$8\not<7$）不连。
  - 邻接表：$\{1:[4,6],\ 4:[6],\ 6:[4]\}$，最小出度 $= 1 \ge 1$。
- **双端三式逐式核对（取 $w=1$，$V\setminus\{1\}=\{4,6\}$ 的 $1/4$-安全分量 $[3/8, 7/16]$）**：
  - $u=6, a=2$（$L=9/24=3/8$），$v=4, b=2$（$R=7/16$），**左右两端 $u\ne v$ 且均是 $1$ 的单行出邻点**。
  - 分量内 $t = 7/18$ 为 $V\setminus\{1\}$ 的 $1/3$-安全点（$\min(\|28/18\|, \|42/18\|) = 1/3$）。
  - 式 (3)：$vA+uB = 1\cdot(6\cdot 2 - 4\cdot 2) = 4$，$(N-1)(vA+uB)=12 \ge 10 = 1\cdot(6+4)$（成立）。
  - 式 (1)：$A=6\ell-2$，$|4A-1|<6 \iff A \in \{-1,0,1\}$，但 $6\ell-2 \equiv 4 \pmod 6$，无解（$\ell \in \varnothing$）。
  - 式 (2)：$B=2-4\ell$，$|4B-1|<4 \iff B \in \{0,1\}$，但 $2-4\ell \equiv 2 \pmod 4$，无解（$\ell \in \varnothing$）。
  - 共同 $\ell = \varnothing$。

#### (C) 补充算例（左右两端各自有解，但 $\ell_L \ne \ell_R$ 不重合）：`N = 4, V = (1, 4, 9)` `TEST`
- 同为 §1-合法列，$G(V) = \{1:[4,9],\ 4:[9],\ 9:[4]\}$。
- 取 $w=9$，$V\setminus\{9\}=\{1,4\}$ 的 $1/4$-安全分量 $[5/16, 7/16]$（$u=4, a=1; v=4, b=2$，内含 $1/3$-安全点 $t=1/3$）：
  - 式 (3)：$3 \cdot 36 = 108 \ge 72$（成立）。
  - 式 (1) 仅 $\ell = 3$ 成立（$A=3, |12-9|=3<4$）；式 (2) 仅 $\ell = 4$ 成立（$B=2, |8-9|=1<4$）。
  - 共同 $\ell = \{3\} \cap \{4\} = \varnothing$：直接展示“单端可封、同 $\ell$ 双端不可封”。

---

### 3. 有向图 $G(V)$ 的被迫循环（供 DeepSeek 后续用）`IDEA` + `TEST`
1. **有限图必有圈（一般性）**：$G(V)$ 有限、无自环且每点出度 $\ge 1$，由抽屉原理必含至少一条长度 $\ge 2$ 的有向圈。
2. **更强的算术结构——必含包含 $B = \max V$ 的被迫 2-循环（`IDEA`）**：
   - **引理（下行边自动对称）**：若 $w \to u$ 是一条**下行边**（即 $u < w$），令 $g = \gcd(w, u)$，则
     $$u < w \implies \left\lceil \frac{u}{(N-1)g} \right\rceil \le \left\lceil \frac{w}{(N-1)g} \right\rceil \implies N g \left\lceil \frac{u}{(N-1)g} \right\rceil \le N g \left\lceil \frac{w}{(N-1)g} \right\rceil < w + u = u + w,$$
     故反向的**上行边 $u \to w$ 必然同时存在**！
   - **推论**：对最大速度 $B = \max V$，不存在比它更大的顶点，因此 $B$ 的任何一条出边 $B \to u$ 必然是下行边，从而 **$B \leftrightarrow u$ 必然构成一个被迫 2-循环**（上述三例中分别为 $3\leftrightarrow 4$、$4\leftrightarrow 6$、$4\leftrightarrow 9$，全部 `TEST` 吻合）。且该 $u$ 必满足 $u > B/(N-1)$。

---

## P2（5D-2，$k \ge 2$，原 GLM 项）多重贴边结构

设 $f(t) = \min_{v \in V} \|vt\|$，全局最大值 $M = \max_t f(t) = k/q$ 在既约点 $t^* = a/q$ 达到，$k \ge 2$。记 $|x|_q = \min(x \bmod q,\ (-x) \bmod q)$。因 $M = k/q > 0$ 且 $\gcd(a, q)=1$，**对所有 $v \in V$ 均有 $q \nmid v$**。当 $M < 1/N \le 1/3$ 时必有 $2k < q$（$+k \not\equiv -k \pmod q$）。

### 1. 每个与 $q$ 互素的 $j$ 处：贴边行数与上升/下降成对性（`IDEA` + `TEST`）
对任意 $j \in (\mathbb{Z}/q\mathbb{Z})^\times$，因 $q \nmid v$ 且 $M = k/q$ 为全局最大，必有 $f(j/q) \in \{1/q, 2/q, \dots, k/q\}$。与 $k=1$（所有单位 $j$ 被迫全为主动峰）不同，$k \ge 2$ 时单位 $j$ 分裂为两类：
- **Case A（主动峰：$f(j/q) = k/q = M$）**：至少包含 $j \equiv \pm a \pmod q$。因 $t_j = j/q$ 为 $f$ 的局部极大点，为防止 $f(t_j - \varepsilon) > M$ 必有至少一条**上升贴边行**（$v_+ j \equiv +k \pmod q$），为防止 $f(t_j + \varepsilon) > M$ 必有至少一条**下降贴边行**（$v_- j \equiv -k \pmod q$）。由 $2k < q$ 知 $v_+ \ne v_-$，故**至少 2 条行，且上升/下降贴边仍必须成对**。
- **Case B（严格次极大：$f(j/q) = r/q < k/q$，$1 \le r \le k-1$）**：这是 $k \ge 2$ 独有的自由度。此时已有更近的行把 $f$ 在 $j/q$ 邻域压到严格低于 $M$，故折距恰为 $k/q$ 的行数**可以是 0 条、1 条或 $\ge 2$ 条，且上升/下降贴边不再需要成对**。
- **小 $N$ 精确核对（`TEST`，注意小 $N$ 下 $M \ge 1/N$）**：
  - $N=4, V=(1,2,6)$，$M = 2/7 \ge 1/4$，$t^* = 2/7$（$k=2, q=7$）：
    - $j=2, 5$（Case A）：$\min = 2/7$，贴边行 $= [1, 6]$（各 1 升 1 降，成对）。
    - $j=1, 6$（Case B）：$\min = 1/7$，贴边行 $= [2]$（**仅 1 条，不成对**：$j=1$ 仅升，$j=6$ 仅降）。
    - $j=3, 4$（Case B）：$\min = 1/7$，贴边行 $= []$（**0 条**）。

---

### 2. 类似 $k=1$ 的 $\varphi(q)+\omega(q) \le N-1$ 计数界（`IDEA` / `TEST` / `COUNTEREXAMPLE` / `GAP`）

#### (A) 可严格推出的 $k \ge 2$ 计数界（`IDEA`，$2k < q$ 下成立）
1. **单行对 $(\mathbb{Z}/q\mathbb{Z})^\times$ 的最大覆盖数**：
   对任意 $v \in V$，设 $g = \gcd(v, q) < q$。满足 $1 \le |vj|_q \le k$ 的单位 $j$ 要求 $\gcd(|vj|_q, q) = g$。记 $R_k(q, g) = \#\{1 \le r \le k : \gcd(r, q) = g\}$，每个合格 $r$ 对应 $\pm r$ 两类，每类在模 $q/g$ 锁定一个单位类，提升到模 $q$ 恰有 $\varphi(q)/\varphi(q/g)$ 个单位，故精确覆盖数为
   $$C(v; q, k) = 2 \cdot R_k(q, g) \cdot \frac{\varphi(q)}{\varphi(q/g)}.$$
   - 若 $g > k$，则 $R_k(q, g) = 0 \implies C(v; q, k) = 0$。
   - 若 $g \le k$，由 $R_k(q, g) \le \lfloor k/g \rfloor$ 及 $\frac{\varphi(q)}{\varphi(q/g)} = g \prod_{p\mid g,\ p\nmid (q/g)}(1-1/p) \le g$，恒有
     $$C(v; q, k) \le 2 \left\lfloor \frac{k}{g} \right\rfloor g \le 2k.$$
2. **大素因子 $p > k$ 的不交迫出项**：
   对任意素数 $p \mid q$ 且 $p > k$，在 $t = p/q$ 处每行折距皆为 $p/q$ 的整数倍；由 $f(p/q) \le k/q < p/q$ 必存在 $v_p \in V$ 使 $\|v_p \cdot p/q\| = 0$，即 $(q/p) \mid v_p$。因 $q \nmid v_p$，必有 $\gcd(v_p, q) = q/p$。不同素数 $p_1 \ne p_2$ 给出不同的 $q/p_i$，故 $v_p$ **两两互异**。
   若进一步满足 $q/p > k$，则 $\gcd(v_p, q) = q/p > k \implies C(v_p; q, k) = 0$，即这些 $v_p$ 与覆盖 $(\mathbb{Z}/q\mathbb{Z})^\times$ 的行**完全不交**！
   定义 $\omega_{>k,\text{disj}}(q) = \#\{p \text{ 素} : p \mid q,\ p > k,\ q/p > k\}$。（注：当 $\omega_{>k}(q) \ge 2$ 时，任一 $p > k$ 自动有 $q/p \ge p' > k$，故 $\omega_{>k,\text{disj}}(q) = \omega_{>k}(q)$；在 $M < 1/N$ 下 $q > Nk$，所有 $p \le N$ 亦自动满足 $q/p > k$。）
3. **合并峰点双行要求（$j = a$ 与 $j = q-a$ 各需 $\ge 2$ 行）**：
   剩余至多 $(N-1) - \omega_{>k,\text{disj}}(q)$ 条行需贡献总覆盖票数 $\ge \varphi(q) + 2$，每行至多 $2k$ 票，故得：
   $$\left\lceil \frac{\varphi(q) + 2}{2k} \right\rceil + \omega_{>k,\text{disj}}(q) \le N - 1 \qquad \Longrightarrow \qquad \frac{\varphi(q)}{2k} + \omega_{>k,\text{disj}}(q) \le N - 1.$$

#### (B) 算例核对与对朴素 $\varphi(q)/2$ 界的反例（`TEST` / `COUNTEREXAMPLE`）
- **合数 $q$ 且 $\omega_{>k,\text{disj}}(q)=1$ 核对（`TEST`）**：$N=5, V=(1,3,4,5)$，$M=2/9 \ge 1/5$，$t^*=4/9$（$k=2, q=9, \varphi(9)=6, p=3>2$ 且 $9/3=3>2$）。行 $v_3=3$ 满足 $\gcd(3,9)=3>2$ 且 $C(3;9,2)=0$；界为 $\lceil 8/4 \rceil + 1 = 3 \le 4$，成立。
- **朴素 $\varphi(q)/2 \le N-1$ 的反例（`COUNTEREXAMPLE`，在一般 $M=k/q \ge 1/N$ 下）**：$N=4, V=(1,3,8)$，$M=4/11 \ge 1/4$，$t^*=5/11$（$k=4, q=11, \varphi(11)=10$）。此时 $\varphi(11)/2 = 5 > 3 = N-1$ 失效，而上式给出 $\lceil 12/8 \rceil + 0 = 2 \le 3$ 成立。
- **批量核对（`TEST`）**：在 $N=4, B\le 12$（157 个 $k\ge 2, 2k<q$ 本原列）与 $N=5, B\le 10$（151 个）中，上述界 **308/308 全部成立**，而朴素 $\varphi(q)/2 \le N-1$ 共有 $83 + 56 = 139$ 个反例。

#### (C) 明确的 `GAP` 位置
1. **小素因子 $p \le k$ 的缺失（`GAP`）**：当 $p \mid q$ 且 $p \le k$ 时，$p/q \le k/q = M$，$t=p/q$ 不再迫使 $(q/p) \mid v$；即使借 $t=1/p$（$M<1/N \le 1/p$）迫出 $p \mid v$，该行既可同时被多个小素数整除，又因 $\gcd(v,q) \le k$ 仍可参与覆盖 $(\mathbb{Z}/q\mathbb{Z})^\times$，无法直接计入不交项。
2. **分母 $2k$ 能否收紧（`GAP`）**：仅用 $2k < q$ 无法把 $\varphi(q)/(2k)$ 收紧到 $\varphi(q)/2$（已有大量 $M \ge 1/N$ 反例）；在 $M < 1/N$ 的额外约束下是否可收紧，目前未封口。
3. **素数 $q$ 情形**：当 $\omega_{>k}(q)=1$ 且 $q/p \le k$（含 $q=p$ 为素数）时，$\omega_{>k,\text{disj}}(q)=0$（即使在 $k=1$、$q=p$ 素数时，如 $N=3, V=(1,2), M=1/3$，亦仅有 $\varphi(3)=2=N-1$ 而非 $\varphi(3)+\omega(3)=3$）。

---

### 3. $M < 1/N$ 且 $k \ge 2$ 的精确有理数扫查护栏（`TEST`，不作全称结论）
使用纯整数探测 + 完备精确区间补集扫描（零浮点，每个返回的 $1/N$-安全时间另做独立整数同余验收），结果如下：

| 类别 | $N$ | 速度上界 $B_{\max}$ | 精确检验列数 | $M < 1/N$（含 $k \ge 2$）检出数 |
|---|---:|---:|---:|---:|
| 无过滤本原列（无 §1 假设） | 3 | 40 | 489 | **0** |
| 无过滤本原列（无 §1 假设） | 4 | 30 | 3,472 | **0** |
| 无过滤本原列（无 §1 假设） | 5 | 20 | 4,619 | **0** |
| 无过滤本原列（无 §1 假设） | 6 | 15 | 2,981 | **0** |
| COMMON §1-合法本原列 | 6 | 20 | 2,102 | **0** |
| COMMON §1-合法本原列 | 7 | 18 | 1,340 | **0** |

在以上精确有限范围内未发现任何 $M < 1/N$ 的列（从而亦无 $M < 1/N$ 且 $k \ge 2$ 的列）。此结果仅为有限护栏（`TEST`），不作全称证明。
