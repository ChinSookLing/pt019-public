# PT019-Q199-GPT-C-T6-FINAL · Hesper 验收回执

2026-12-11（+08）｜A03 Hesper
- 外层 ZIP SHA-256 45ad95492e1d624ef3d744002d86e3126edae0a4bfc4a32fa2ff7dc9bf4cc364 相符；内清单 124 项全部 OK；内含 T6-PARTIAL（a5f3484f…）与 Hesper 补送的 Q172 实施包（08949692…）SHA 相符。
- 交叉核对：GPT-C 新版 v10+umn_v2 七条命令 run1 的 30 个输出文件，与 Hesper T6 run1（3e88525，CPython 3.12.16）sets/v10u_1/OUT.sha256 逐一比对，30/30 SHA 相同。两个独立环境、两个执行席位得到逐字节相同输出；且均等于 Q178 v10 基线。
- 本段 14 个完整进程未在本机重跑：Hesper 自己的 T6 run1 已在 3.12.16 跑过两次同 SHA，上述 30/30 即为跨环境复核。
- GPT-C 汇总：umn_v2 真实绑定 12,308 次（每轮 6,154），闭证书 14,713 条，Opus 分类 209,143 条，独立精确 oracle 3,674/3,674，意外差异 0。
- 状态：TEST。可送 A00 申请冻结 umn_v2 进 CL6 P5。高秩 CL7 FP-ORDER（Q210/Q211）、自然可达性、全链成本仍 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
