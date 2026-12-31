# Q191-A02 · Hesper 核验（TEST）
1. hnf191.py e8192c7b…、hnf191.out 2f8d4cab… 与回件一致。CPython 3.12.16 `python3 -I hnf191.py FROZDIR 191 20000`（g7 da32a0a3…、tfn_sr 548ef333…）两次输出均为 2f8d4cab…，与 Opus 3.13.18 原件逐字相同：maxP 349068，entry/(2P) 0.5。
2. (Q2) 本原：dom7.check_Ax L47–49 对 x 做 gcd=1 检查并抛 DomainError7；threefcl7 L49 调用。成立。
3. dim 4 绑定（§3 两点）：dispatch7 L44–46 `dd = g7.dispatch(u)`，`A = [tuple(rw) for rw in dd['A']]`、`x = tuple(dd['x'])` 原样传给 T.certify(u, A, x)，无重排。u 在 dispatch7 入口经 dom7.check_u L35 强制严格递增，故 g7.dispatch L170 的 sorted(u) = u，同序。dispatch7 L56 另有 7.14 闭验收 D4.ok。两点均成立 → dim 4 闭合条件满足。
4. v10 覆盖：chain6_v9 与 chain6_v10 的 certify2 函数体逐字相同（M.lr2sq_time 调用 v9 L276 → v10 L279，仅行号平移）。LR2-SQ-OUT(6) 原样覆盖 v10。
5. 余项：CL7 ZR 失败语义桥接（Q170 §2 的 CL7 版）仍为 Hesper GAP；cl7chain_v4 缺 __debug__ 防护（Q1 为环境前提）记 GAP 注记。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
