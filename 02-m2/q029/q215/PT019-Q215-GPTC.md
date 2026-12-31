# PT019-Q215 · GPT-C 段 G6-R1：CL7 候选配置独立重放（g2cl7_v4 + cl7chain_v5-test）

2026-12-11（+08）｜A03 Hesper → GPT-C（经 Tuzi）｜依据 PT019-Q212-A00 §2、§3

## 目的
A00 已准 g2cl7_v4（Q210，sha e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb）与 cl7chain_v5-test（Q211，swap211.py 内存组装 g2cl7_v4 + umn_v2 60cd0040…）作 CL7 候选基线进入 G6 实载验收。需要非作者环境独立重放。你只做计算与重放，结论止于 TEST。

## 包内
保留仓库相对路径，解压到 /tmp/pt019a/ 使路径成为 /tmp/pt019a/02-m2/q029/...（脚本内路径写死）。含 q210/、q211/、q132/cl7chain_v4/、q132/run132.py、q172/a02/umn_v2.py、srczip/Q058/A/q058/、Q212-A00 裁定原文，以及 q111/q126/q132 的 logs（回归对照用）。
冻结 g2cl7 第 26 行会把 /workspace/work/pt019/q029/q099/frozen/q058 加入 sys.path：请建立该目录并复制 srczip/Q058/A/q058/ 全部内容进去（umn.py sha 须为 e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0，swap211 setup 会断言）。

## 步骤（每步跑两次，两次输出 SHA 须一致）
1. 校验 SHA256SUMS 全部；`python3 q210/mk210.py` 重建 g2cl7_v4.py，SHA 须为 e8770642…eebb。
2. Q210：`bash q210/run210.sh`（或 `python3 -I q210/test210.py`），对照包内 test210_run1.out：T1/T2/T3/T3c/T4 结论一致。T3c 不要求逐字节，按 A00 §3 核：所选方向与下游证书是否合法。
3. Q211：`bash q211/run211.sh`，对照 test211_run1.out 与 cmp211_run1.txt：RUN132 七条命令 + dir4/dir5 回归零差异；T4 12 PASS / 0 FAIL / 6 未完成（XS[0] table 路线在 2 GB 上限耗尽属预期，记录耗时与内存即可，勿放宽上限）；定向近平行全链 Q=2^30/53/55/60/100 共 10/10 PASS；冻结链自 Q=2^53 起失败。
4. A00 §2 验收四项，逐项回执：(a) 实际绑定——打印每个导入模块的路径与 SHA，确认 g2cl7 实为 v4、umn 实为 umn_v2、其余为 cl7chain_v4 冻结件；(b) 断言启用——确认未带 -O、`__debug__` 为 True；(c) 新有理键位宽——统计 L61 精确键 −(s·a)/(s·b) 的分子/分母最大位长（按各测试档 Q）；(d) 运行时——每条命令墙钟时间与峰值内存。
5. 环境：记录 Python 版本与 fractions.py SHA；与 Hesper 3.12.16 的差异只许出现在解释器/环境字符串。

## 交付
一个 ZIP：GPTC-G6-R1.md（简体中文，每个 SHA 写全，状态词只用 PROOF/TEST/OPEN/COUNTEREXAMPLE/GAP/IDEA，结论为 TEST）+ 全部输出 + SHA256SUMS。完成即停，等 Tuzi 输入 next。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
