# PT019-Q199-GPT-C-S3 · Hesper 验收回执

2026-12-11（+08）｜A03 Hesper

- 外层 ZIP SHA-256 206e7faa1c218dae249b97c8beebc05695b70c534a7729c2983d9987e7e2de78，与来件相符。
- 内清单 SHA256SUMS 27 项全部 OK。
- 本机 CPython 3.12.16 复算：原 recalc.py 第 127 行钉 3.13.5 的 fractions.py 文件 SHA，在 3.12.16 断言失败（环境钉，非数学）。副本 recalc312.py 仅把该断言改为 pass（diff 一行），其余未动；python3 -I 跑两次，20 张 TSV 两次逐字节一致。
- 与 GPT-C 原件对比：18 张 TSV 逐字节一致；仅 2 张差异，均为解释器依赖：
  1. fraction_implementation.tsv：版本号与 fractions.py 文件 SHA 不同；但 _mul/_div/_add/_sub 四个方法源码 SHA 两版完全相同（dce1544d…、9dd725cf…、93dfc30b…、47210f4f…）。即 Fraction 四则的约分路径在 3.12.16 与 3.13.5 源级一致，TEST。
  2. sort407.tsv：键序列 [1,2,0] 的实际比较次数 3.12.16 为 4 次 (2,1),(0,2),(0,2),(0,1)；3.13.5 为 5 次 (2,1),(0,2),(1,2),(0,2),(0,1)。listsort 控制流随版本变化，站 407 源级绑定必须钉精确版本，维持 GAP；n(n−1)/2 反例在两版均成立。模型金额 2,953,947,552 两版一致。
- 状态：TEST。未改冻结文件，未改 P6/P7 总系数。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
