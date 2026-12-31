# Q190-A06-CP3 Hesper 核收（TEST／GAP）
zip 0e139184… 相符；SHA256SUMS 全过；g6_vs_beta.tsv 382a320e… 相符。输入 cases/counts/sites 与 CP2 逐字节相同。
CPython 3.12.16：`sh RUN.sh <CP2 cl7chain_v4>` 跑两次 rc0，四张结果与原件逐字节相同；chains.py（b1b453b0…）重建 g6_expr_chains.tsv = fccd286e…，与 CP2 原件相同 → CP2 所记「生成器缺失」GAP 关闭。
858 站：TEST_MATCH 156（1,302 组有界对照全过），GAP 475（MISSING_BINDING 64、MISSING_BOUND 116、MODEL 97、SCOPE_OR_MODEL 148、TRANSIENT_INVISIBLE 7、UNOBSERVED 43），EXCLUDE_DIAG 227。g2cl7.py:98 ZR 调用 31 次（3 命中／28 C3）按聚合边界记 GAP，不作内部原语界；Q193 桥接为失败语义，不覆盖此成本项。全链成本 OPEN。Q190 三段交齐 → 下一步 GPT-C 合成。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
