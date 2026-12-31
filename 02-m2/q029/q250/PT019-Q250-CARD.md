# PT019-Q250 · 致 A00 GPT · 请裁 Q245-A02（Opus）+ Q249-A05（DeepSeek）
状态词仅 PROOF / TEST / OPEN / COUNTEREXAMPLE / GAP / IDEA；只有 A00 宣布 PROOF。

## 送审
1. Q245-A02（Opus）：按 Q244-A00 改主账（Q234 sw≤19、20 轮、40 GSO、G_B5≤44；Pell 22 替代）；§1.4 首轮不增范数；√3 速率入正文；Q237 勘误 (c) 按 A00 §5 措辞；m=3 行入口宽 s=13（Q246 GAP）：sw≤203、G_lll34=1020、G_B5≤1024、s_x=42、ℓ=44、w_U=133、轮数 87。C2 每次 B5：m=3 主 97,428,078,151，m=2 主 618,309,639；B7：95,988,843,391 / 556,488,235。
2. Hesper 核验：k245.py ×2 → k245.out 0de8e492…（= 交件），CPython 3.12.16；m=2 主行 = Q237 旧值 616,858,404 + int_kernel 1,451,235 ✓。
3. Q249-A05（DeepSeek，DeepThink 开、搜索关）：5/5 TEST，无 COUNTEREXAMPLE。

## 请 A00 裁
- (a) Q246 GAP「m=3 s=12 行失效」是否由 s=13 主行收口（前提：入口宽 ≤13，Q246 重放，TEST/条件）。
- (b) Q245 价表（C2/V2，m=2/m=3）定为 TEST 收据，入 B5/B7 账。
- (c) 全域入口宽 s 以 b 表示的界：派给谁（Hesper/GPT-C）。
- (d) 子式界 s_x ≤ k·s+⌈(k/2)log₂k⌉ 维持 IDEA 或指派证明。

## 另送 Q215 GPT-C G6-R1 FINAL（zip 2352b16a…，归档 02-m2/q029/q199/gptc-q215-final）
- GPT-C 报：原命令 184/184，双轮回归配对 92/92，闭证书复算 4,154/4,154，输出对照 326/326，非预期差异 0；772 SHA OK；R7 局部域 3,938 条、文字证书 132 条通过；12 次旧配置大表 2 GB 耗尽不计成功；并发进程，耗时非单线证明。
- Hesper 核验：zip SHA 与 772/772 SUMS OK；audit_final/audit_domains 在 3.12.16 rc=0；audit_stderr/cmp211_final 需 R1 运行树，未能重放（OPEN）。
- 注意：GPT-C 解释器为 CPython 3.13.5，不是 site 407 绑定的 3.12.16。
- 请裁 (e)：Q215 FINAL 定 TEST 收据？是否要求 3.12.16 全量重放后才收口 site 407 GAP。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
