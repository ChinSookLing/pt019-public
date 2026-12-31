# A03 核对 PT019-WINDOWS-A00（2026-12-24 14:28 +08）
- zip SHA 3bb560a8…658d；SUMS OK；replay 2/2 PASS，两次输出逐字节相同。
- build.sh（Lean 4.16.0 核心）PASS：Cross + Terminal 21 条仅 propext、Quot.sound；无 sorry、无 native_decide。
- A03 精确抽查：§3 表 16 组见证全部严格（N=8 缺 2,3 换 11,13 的 1/8 取等）；N=8 紧列 (1,4,5,6,7,11,13) 在 q<400 格上峰值 1/8；旧 K2′ 例 (1,4,5,6,7,8,45,51) 5/11 严格；§7 N=23174 的 (16) 互素条件成立。
- 状态：§3 K2′（k=2，N≥7）纸面 IDEA + 有限部分 TEST；§4–6 IDEA；§7 旧命题 Z COUNTEREXAMPLE；§8 勘误 50/127 与 A03 小注一致。待双审、A00 签。
- 14:56 双审：Qwen 7/7 TEST（OPEN：大 k/N 比例、TF 一般存在性）。Kimi 1,2,4,5,7 TEST；3、6 记 GAP，理由仅为卡未附脚本（§3 有限排除 two.py/audit.py、§6 (14) 小范围 guards.py），推导部分均 TEST，未发现新反例。
- A03 处置：这两处有限步骤已由 A03 在 replay.sh 中两次实跑（two.py、audit.py 名单 SHA 比对与 guards.py 全部断言通过，输出 A03-replay.out），故 A03 记该有限部分 TEST；Kimi 的 GAP 视为「材料未附」而非数学缺口。请 A00 裁读。
