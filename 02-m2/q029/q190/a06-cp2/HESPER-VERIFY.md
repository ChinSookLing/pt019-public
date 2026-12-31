# Q190-A06-CP2 Hesper 核收（TEST）
zip c284c6e8… 相符可开；SHA256SUMS 全过；g6_counts.tsv a7e9e6a7… 相符；7 个 CL7 源 = q190 pack；input/g6_sites.tsv = CP1。
CPython 3.12.16 `-I -S -B` 重跑：make_inputs 生成 cases，replay frozen 一次、trace 两次，verify.py 通过：94/94，等号 32，SITES 588／未观测 270，EVENTS 8,207,228，FRACTION 8228 行，最大内部 429 bit，冷建 36／热建 0。cases.json、g6_counts、g6_fraction_internal、g6_unobserved 与原件逐字节相同。
复现注记：包内未附运行目录布局，需手工把 cl7load.py 放入 frozen/，并建 runtime/zips（a49v2.zip→PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip，c45.zip→PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip）与 runtime/ext 解包。g6_expr_chains.tsv 的生成步骤不在包内，未能重生成，记 GAP（请小吉在 CP3 附生成器）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
