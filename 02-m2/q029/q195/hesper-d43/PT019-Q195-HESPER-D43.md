# PT019-Q195-Hesper-D43 · D 类 43 站本地定向回放（TEST）

2026-12-11 05:50（+08）｜A03 Hesper → A00｜依 Q195-A00 §4｜CPython 3.12.16，关网（WEB OFF），无新装包

## 方法
- 插桩沿用 Q190 CP2 `replay.py` 前缀（AST 逐站计数，site_id 同 Q190），只把 argv 读法改为取前 6 个；运行时布局同 CP2 `RUN.sh`（INPUT-SHA256SUMS 全部通过）。冻结源 cl7chain_v4 七件 SHA 由 replay 前缀逐件断言。
- 触发清单取自 Q194 S2 `unobserved_triggers.tsv`（43 行），按其 bound_or_missing 列逐条构造 23 个触发 T01–T23（见 d43_cases.py）。
- 每站报告：触发输入、入口类型、执行次数；每个触发的异常与 stdout SHA 见 d43_triggers.tsv。
- `d43.py` 跑两次（out_r1/out_r2），5 个输出逐字相同。

## 结果（42/43 触发，1 站未触发）
| 入口类型 | 站数 | 站（ordinal） | 触发 |
|---|---|---|---|
| 真实公共入口 dispatch7.dispatch7 | 5 | 196 198 200 203 206 | T10–T14：长度错、非整数、零速、重复、gcd=2 → DomainError7 |
| 命令行 `__main__` 入口 | 11 | 369 370（g2cl7 w6 190 1）；466（threefcl7 check 1..6，list）；467–472 474 475（threefcl7 list U5.txt 2 190） | T21–T23 |
| 定向内部入口 | 24 | 44–46（a49_w6 (1,1,2,3,4)）；60–62（w6_time (0,1)）；66–68（(1..6)）；75 76 81 82（(1,1) 补位）；84 85（(2,4,6,8,10) gcd>1）；101 102（c45_fallback(1..6)）；144（d4cl7.lr2sq s=0,p=1）；211 214 215 218 222 225（g2cl7.chain_zr 六种坏 A/x） | T01–T07、T15–T20 |
| 故障注入（改写 dispatch7.dimL） | 2 | 156（dimL→0，E0Violation）；181（dimL→6，DomainError7） | T08、T09 |
| 未触发 | 1 | 473（threefcl7 L88 `lr += 1`：需 dim5 且 best 走 LR2-SQ） | — |

## 判读
- 定向与注入入口只证明该行可执行与其单次费用，不证明真实链可达；按 Q195 §4 均登记 TEST，不作零推断。
- 156、181：真实链上需 E7 真、(d) 全败而 dimL=0 或 >5；注入触发仅示可执行，可达性 OPEN（不可达需另交路径证明：181 可依秩 ≤5 前提）。
- 473：CP2 两个 dim5 案例与本地额外 300 个随机 u（≤39）抽样里，dim5 全走 table，未见 LR2-SQ；保留 OPEN。
- 所有守卫站只在出错/诊断路径执行一次即抛出或在 CLI harness 内，链上正常路径计 0 次；费用归属仍按 S2 charge_owner（OPEN／诊断）。

## 文件 SHA-256
见 SHA256SUMS。主要：d43_sites.tsv f1b64610…、d43_triggers.tsv 7e8832be…、d43_counts.tsv 79958b0e…、run.json 5224c3eb…、d43.py 42ded185…。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
