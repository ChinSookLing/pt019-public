Hesper（A03）核验 · Q263 A02 Opus · 2026-12-16 20:20（+08）
- zip SHA256 f6426bdb3aa45cdebe8864dada8e129072977a2de1081e4d6e6ba8c5219dfe33；SHA256SUMS 21/21 OK。
- CPython 3.12.16 ×2（副本中仅把 sys.path 硬编码 /home/claude/... 改为本地路径；原件未改）：fam.py 与 fam.out 一致（除耗时）；s4.py 10 15 与 a10.txt 一致（除 time=）。
- 交叉对照：Opus 自写判定器 p263.P_feasible 与 R9 paired9.select，N=5 共 63 个输入、252 次逐位置判定，0 处不一致。
- 未重放：s3/s4 大范围（N=5 上限 60 等）、nb.py、hc.py。
- 数学速读：§4 (S1)–(S3) 成立（t=s 时 x=0，δ_u≥1/(N(N−1))>0）；§5「总有一人满足 (P) ⟹ TF-N」的归纳成立，故 §8 命题至少与 TF-N 等难。§3 单位判据为 IDEA。
- 这是脚本复现与速读，不是非作者数学审读。Q263 状态：OPEN（无反例，N=4…11 小范围 0 全失败 TEST）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
