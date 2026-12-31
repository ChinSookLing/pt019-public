# PT-019｜灰格 A08 Puck · P1（5E-1）v2 回执：按 Opus 修正后的 L2 公式重跑

- **日期**：2026-12-24（+08）｜A08 Puck → A03 Hesper
- **依据**：`opus_artifacts/PT019-GREY-A02.md`、`opus_artifacts/Grey.lean`（SHA-256 `94146549…cfef`，与 `SHA256SUMS` 相符；Hesper 已编译，归档 `5ba4ad1`）。
- **约束**：WEB OFF · 只用 Python 3 标准库 · 只用精确整数／`Fraction`（无浮点）· 只标 `TEST` / `COUNTEREXAMPLE` / `IDEA` / `GAP`，不签 `PROVED` · 不上墙、不改台账。
- **出处纪律**：v1 三个文件原样保留，重跑前后 SHA-256 一致（`sha256sum -c` 全部 OK）：
  - `puck_a08_check.py` `a58bc70c…1dae`
  - `puck_a08_output.txt` `b3ebcd41…8069`
  - `PT019-GREY-A08-Puck-report.md` `41799701…d3ad`

## 0　Opus 修正公式核对

从 `Grey.lean` 原文读出（$L=\frac{Na+1}{Nu}$，$R=\frac{Nb-1}{Nv}$，$A=u\ell-wa$，$B=wb-v\ell$）：

| | (1) | (2) | (3) | 单端推论（$g=\gcd(w,u)$） |
|---|---|---|---|---|
| 开封锁 $\lvert wt-\ell\rvert<1/N$ | $\lvert NA-w\rvert<u$ | $\lvert NB-w\rvert<v$ | $w(u+v)\le N(vA+uB)$ | $\exists m:\ w\le Ngm<w+u$ |
| 闭封锁 $\lvert wt-\ell\rvert\le 1/N$ | $\lvert NA-w\rvert\le u$ | $\lvert NB-w\rvert\le v$ | $w(u+v)\le N(vA+uB)$ | $\exists m:\ w\le Ngm\le w+u$ |

- **第三式的符号**：开、闭两版都是**非严格** $\ge$，系数都是 $N$。`grey_L2_open` 的第三项写的是 `w * (u + v) ≤ N * (...)`，与闭版相同。`TEST`
- 因为 $vA+uB=w(ub-va)$，第三式等价于 $N(ub-va)\ge u+v$，也就是 $L\le R$。脚本在 $3\le N\le7$、$u,v\le11$ 上核对，违反数为 0。所以只要分量非空，第三式自动成立。`TEST`
- Lean 里的 $\exists m$ 形式与 $Ng\lceil w/(Ng)\rceil<w+u$（闭版为 $\le$）等价：不小于 $w$ 的最小 $Ng$ 倍数就是 $Ng\lceil w/(Ng)\rceil$。脚本核对 21,294 组，不一致 0 组。`TEST`
- Opus 给出的旧第三式（系数 $N-1$）反例已复算：$N=3,u=1,v=4,w=3,a=0,b=2,\ell=1$ 得 $12<15$，而修正式为 $18\ge15$。`TEST`

## 1　最小输入（按 $(N,\sum V, V$ 字典序$)$ 排序）

搜索范围：$3\le N\le7$，$V\subset[1,B_{\max}]$，$B_{\max}=40,30,22,18,15$。要求 $V$ 本原。每个 $w$ 在修正后的单端推论下出度 $\ge1$；并且存在某个 $w$ 及 $V\setminus\{w\}$ 的某个 $1/N$-安全分量 $[L,R]$（分量内含 $V\setminus\{w\}$ 的 $1/(N-1)$-安全点），使得没有同一个 $\ell$ 同时满足修正后的 (1)(2)(3)。$\ell$ 的枚举范围由精确界推出，覆盖所有可能满足 (1) 或 (2) 的整数。

| 变体 | 无限制 | 满足 COMMON §1 |
|---|---|---|
| 开封锁 | **$N=3,\ V=(1,3)$**，$\sum=4$ | **$N=3,\ V=(1,6)$**，$\sum=7$ |
| 闭封锁 | **$N=3,\ V=(1,3)$**，$\sum=4$ | **$N=3,\ V=(1,6)$**，$\sum=7$ |

四种情形的最小输入相同。`TEST`

### 1.1　无限制最小：$N=3,\ V=(1,3)$（开、闭相同）`TEST`
- 最小性：$N=3$ 时唯一更小的本原列是 $(1,2)$。开版中 $1\to2$ 为 $3\lceil1/3\rceil=3\not<3$，$2\to1$ 为 $3\lceil2/3\rceil=6\not<3$，两点出度都是 0。闭版中 $(1,2)$ 出度都 $\ge1$，但没有「无共同 $\ell$」的分量。
- 修正推论：$1\to3$：$3\cdot1\cdot\lceil1/3\rceil=3<4$；$3\to1$：$3\cdot1\cdot\lceil3/3\rceil=3<4$（闭版为 $\le$）。邻接表 $\{1:[3],\ 3:[1]\}$。对照旧式 $(N-1)$：$3\to1$ 为 $3\lceil3/2\rceil=6\not<4$，所以旧式下 $3$ 的出度为 0。这正是 v1 最小输入为 $(3,4)$ 的原因。
- §1 核对：$2$ 不整除 $1$ 也不整除 $3$，所以 $(1,3)$ 不满足 §1。
- 见证 1：$w=1$，$V\setminus\{1\}=\{3\}$ 的分量 $[4/9,5/9]$（$u=3,a=1;\ v=3,b=2$），内含 $1/2$-安全点 $t=1/2$。(3)：$9\ge6$。(1) 与 (2) 在所有候选 $\ell\in[-1,2]$ 上都不成立，共同 $\ell=\varnothing$。
- 见证 2：$w=3$，$V\setminus\{3\}=\{1\}$ 的分量 $[1/3,2/3]$（$u=1,a=0;\ v=1,b=1$），内含 $t=1/2$。(3)：$9\ge6$。(1) 只在 $\ell=1$ 成立（$A=1,\lvert3-3\rvert=0$）；(2) 只在 $\ell=2$ 成立（$B=1,\lvert3-3\rvert=0$）。共同 $\ell=\varnothing$。两端各自可封，但同一个 $\ell$ 封不住。

### 1.2　COMMON §1 最小：$N=3,\ V=(1,6)$（开、闭相同）`TEST`
- §1 核对：$\gcd=1$；$6>2\cdot1$；$1\mid1$，$2\mid6$，$3\mid6$。在 $N=3$、满足 §1 且 $\sum V\le7$ 的列中，只有 $(1,6)$。
- 修正推论：$1\to6$：$3<7$；$6\to1$：$3\lceil6/3\rceil=6<7$（闭版 $\le$）。邻接表 $\{1:[6],\ 6:[1]\}$。旧式下 $6\to1$ 为 $3\lceil6/2\rceil=9\not<7$。
- 见证：$w=6$，$V\setminus\{6\}=\{1\}$ 的分量 $[1/3,2/3]$，内含 $t=1/2$。(3)：$18\ge12$。(1) 只在 $\ell=2$ 成立；(2) 只在 $\ell=4$ 成立；共同 $\ell=\varnothing$。另外 $w=1$ 在 $[7/18,4/9]$ 与 $[5/9,11/18]$ 上，(1)(2) 都无解。

### 1.3　与 v1 对照
- v1 用旧式：无限制最小 $N=3,(3,4)$；§1 最小 $N=4,(1,4,6)$。
- v2 用修正式：无限制最小 $N=3,(1,3)$；§1 最小 $N=3,(1,6)$。修正后的推论更容易满足（分母由 $(N-1)g$ 变为 $Ng$），所以出现更小的输入。

## 2　有向图的被迫 2-循环（供 DeepSeek 后续）

**结论：在修正后的开、闭两种推论下，被迫 2-循环仍然成立。** `IDEA`（纸面推理）+ `TEST`（批量核对）

- **引理**：若 $w\to u$ 且 $u<w$，则 $u\to w$。
  令 $g=\gcd(w,u)$。由 $u<w$ 得 $\lceil u/(Ng)\rceil\le\lceil w/(Ng)\rceil$，于是
  $$Ng\left\lceil\frac{u}{Ng}\right\rceil\le Ng\left\lceil\frac{w}{Ng}\right\rceil\ \overset{w\to u}{<}\ w+u=u+w \quad(\text{闭版把 } < \text{ 换成 } \le).$$
  所以 $u\to w$ 成立。证明只用到 $\lceil\cdot\rceil$ 单调，与分母是 $Ng$ 还是 $(N-1)g$ 无关。
- **推论**：若每点出度 $\ge1$，则 $B=\max V$ 的任一出邻点 $u$ 都满足 $u<B$，所以 $B\leftrightarrow u$ 是被迫 2-循环。
- **批量核对（`TEST`）**：$3\le N\le8$，$V\subset[1,25]$。
  - 开版：下行边 8,199,016 条，反向缺失 0 条；出度全 $\ge1$ 的图 721,214 个，其中没有经过 $B$ 的 2-循环的 0 个。
  - 闭版：下行边 9,067,643 条，反向缺失 0 条；出度全 $\ge1$ 的图 724,365 个，其中没有经过 $B$ 的 2-循环的 0 个。
- 上述最小输入中，$3\leftrightarrow1$、$(1,6)$ 中 $6\leftrightarrow1$，都吻合。

## 3　说明与边界

- 这些输入只说明「单端推论全过」推不出「存在同一个 $\ell$ 封住双端」，属于 5E-1 的必要条件检验（`TEST`）。它们本身都有 $1/N$-安全时间（例如 $t=1/2$），不是孤独跑者猜想的反例。
- 「分量内含 $V\setminus\{w\}$ 的 $1/(N-1)$-安全点」沿用 v1 的读法。四个最小结果在这一要求下得到。
- 最小性只在上述有限搜索范围内成立（`TEST`），不是全称结论。

## 4　产物与重放

- `/workspace/pt019-courier-20261224/puck_a08/puck_a08_p1_v2_check.py`
- `/workspace/pt019-courier-20261224/puck_a08/puck_a08_p1_v2_output.txt`：运行两次，`cmp` 逐字节一致（`REPLAY_2X_IDENTICAL=OK`）。
- 本报告：`/workspace/pt019-courier-20261224/puck_a08/PT019-GREY-A08-Puck-P1-v2-report.md`
- SHA-256 见交付说明（报告不写入自身哈希）。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
