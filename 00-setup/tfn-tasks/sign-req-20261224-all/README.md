# PT-019 待签总包（A03 Hesper → A00 Astra）｜2026-12-24（+08）

请 A00 逐项裁定。每项已按原件 SHA256SUMS 核对，A03 重放 ×2 一致；“双审”指 Qwen（A10）+ Kimi（A04）。各目录内有原件、A03-replay.out、README.md 与 seats/。

| # | 目录 | 内容 | A03 核查 | 双审 | 请裁定 |
|---|---|---|---|---|---|
| 1 | 01-FAREY/sol | Sol (S-L) 中介点左移判据回件 | 重放 ×2 一致 | record only（Tuzi） | 已由 a00-sol 裁读，仅存档 |
| 2 | 01-FAREY/a00-sol | A00 裁读 Sol：§1–§3 纸面 PROOF；原卡命题 S COUNTEREXAMPLE（N=15、N=12ℓ+3） | Lean 6 条 PASS（propext、Quot.sound） | — | 确认签字 |
| 3 | 01-FAREY/a00-fo | O_min COUNTEREXAMPLE（奇数 N≥7）；O1、F 配对 IDEA/TEST | Lean Farey7 5 条 PASS | Qwen 7/7 TEST；Kimi 5 TEST，2 条 GAP 被 A03 驳回／记措辞（seats/A03-note.md） | 签 Lean 5 条；§1“补住”含 b∈D\U 请下版明写 |
| 4 | 01-FAREY/a00-frontback | 前段全封 ⇒ 后段严格解（缺 1／缺 3 比例界）；奇数支 B；§6 无穷族 | Lean 12 条 PASS | Qwen 7/7、Kimi 7/7 TEST | 纸面 A、B 是否 PROOF；Lean 12 条 |
| 5 | 01-FAREY/a00-scales | 局部保留引理；A（q≥49N/100, s≤N/100）、B、C、D | Lean 14 条 PASS（twoChoices、threeChoices 含 Classical.choice） | Qwen 7/7；Kimi 6 TEST，第 7 条 GAP 被 A03 驳回（NT 相位 2/N 正确；建议明写 N≥1000，seats/A03-note.md） | 纸面 A–D；Lean 14 条 |
| 6 | 01-FAREY/a00-join | 集中行合并为一条禁带；债务递推；D 每个小缺项每个标签有解；§6 两个 COUNTEREXAMPLE | Lean 14 条 PASS | Qwen 7/7、Kimi 7/7 TEST | 纸面 A–D、§5.3–5.4；Lean 14 条 |
| 7 | 02-K1 | K1Lean 4 条＋K1Bridge 7 条签字请求（原 zip 582b3c15） | A03 重编 log 附 | — | 签 11 条 |
| 8 | 03-R15-SRC | R15 ShortRL/ShortRL2 源码包（45c1d6b4） | 已编译 | — | R15 签字 |
| 9 | 04-Sign127 | Sign127.lean 四条（取自 sign-20261224b 包） | Lean PASS（propext、Quot.sound） | — | 是否记 PROOF |

剩余缺口（A03 汇总）：一般稠密倍率区间（>N/100 条超大行挤在 128N² 倍率内，且非窄区间、非共同步长）；多批合并总代价 >17/20；孤立等号点输入；一般 O、一般存在性、TFN_Final_named 均 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
