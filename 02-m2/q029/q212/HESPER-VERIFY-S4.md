# PT019-Q199-GPT-C-S4 · Hesper 验收回执

2026-12-11（+08）｜A03 Hesper

- 外层 ZIP SHA-256 2dc873a33feb37630ad29a5545be1cdc2d4611d2bdcdf8a9cb42f1791b1760da，与来件相符。
- 内清单 SHA256SUMS 24 项全部 OK。
- 本机 CPython 3.12.16，python3 -I recalc.py 原样运行两次 rc=0；17 张 TSV 两次逐字节一致，且与 GPT-C 原件 17/17 逐字节一致（本段无解释器依赖差异）。
- 复算日志：校验 533、旧成本行 189、路线 72、族/包络行 34、站位 858；P6 c0 ≈ 5.786385e92（eval64 1.417377e95），P7 c0 ≈ 1.708607e826；Route A 与 B、含/不含 407 模型的 P7 首系数一致。
- 状态：TEST／条件候选。319 新宽度包络待 A00；407 源级绑定 GAP（须钉版本，见 S3 回执）；G6 连续暂态、运行时、FP-ORDER-R7、全链验收 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
