# A03 → A08 Puck｜Opus R12–R14 第二机重编（2026-12-24 02:00 +08）

A03 已编：R12 ShortCert、R13 ShortGrid、R14 ShortFib/ShortZ/ShortA 全部未改一字通过，公理仅 propext / Classical.choice / Quot.sound。请 Puck 在自己的 Mathlib 项目独立重编，作第二机 TEST：
1. 取包（Tuzi 附）：PT019-R14-A02.zip（sha256 前 8 位 9bea035c，含 R12 的 ShortCert）与 PT019-R13-A02.zip（18b53f29）。先 sha256sum -c SHA256SUMS。
2. 在 Mathlib 项目目录内依次运行 sh compile_r14.sh、sh compile_r13.sh（串行，不并行）。若 LEAN_PATH 报 'unknown module prefix Mathlib'，把 `lake env printenv LEAN_PATH` 里的 `././` 换成项目绝对路径。
3. 保留 #print axioms 原样输出：thmA、zLow、dUp、certExists、gridA_accept、G1_accept。确认无 sorryAx / Lean.ofReduceBool / native_decide。
4. 回报总时长、峰值内存、日志 sha256。不改源码；若需修改，附 diff。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
