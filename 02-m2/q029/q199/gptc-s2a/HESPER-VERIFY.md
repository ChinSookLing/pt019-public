# Q199-GPT-C-S2A Hesper 核对（2026-12-11 07:20 +08，python 3.12.16）
- ZIP sha256 a2bc39c1…a75a3 与声明一致；包内 SHA256SUMS 29 项全 OK。
- recalc.py（-I -S -B）×2：两次输出逐字节一致；与 GPT-C 封存 result 对比 17 张中 16 张逐字节一致，唯 literal_bytecode.tsv 版本列 3.13.5→3.12.16（本机字节码同为 LOAD_CONST -1、无 UNARY_NEGATIVE），结论在 3.12.16 上也成立。
- 40 站：OLD_SLOT 16 / EDGE 9 / DIAG 8 / RESERVE 5 / LITERAL 2；余 228 站在 remaining_A228.tsv。
- 作者自检，须 DeepSeek/GLM 非作者验收。TEST／条件候选。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
