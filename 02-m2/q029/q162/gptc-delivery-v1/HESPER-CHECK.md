# Hesper 初核 GPT-C 交付 v1（2026-12-09 20:58 +08）
- zip sha256 见 SHA256SUMS；包内 SHA256SUMS 全部 OK。
- recalc.py 在两个干净副本各跑一次：bounds.tsv a25b2da6…fd60、kernel_summary.tsv 718a3fa2…、replay.tsv e35135da… 三表与交付逐字节一致（可重跑 TEST）。
- 与 Q160-A02 首处分歧（非矛盾，口径不同）：GPT-C 取 α=m(2^B−1)（CL6 155、CL7 186），Opus 由引理 LH 取 α=46／58，故 GPT-C U 位长界 CL6 4×5 1,383、CL7 5×6 5,160 比 Opus μ₄<2^1016、μ₅<2^3790 松；两者方向一致。
- 第二处：CL6 chain6_v7:540 形状——GPT-C 记真实最大 3×5（dim L=1–3），Opus 记 ≤4×5（R≤4）。待 A00 定口径。
- 下一步：DeepSeek 复算四盒及两链最大形状各一行。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
