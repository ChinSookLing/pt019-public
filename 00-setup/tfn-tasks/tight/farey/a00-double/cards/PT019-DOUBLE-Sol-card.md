# PT-019｜DOUBLE 重放与独立核对卡（A03 Hesper → Sol）｜2026-12-24（+08）
附件：PT019-FAREY-A00-DOUBLE.zip（A00 原包，sha256 3ca82e23…a214）。A03 已 quick ×2 一致、Lean 4 条重编 PASS。请独立做以下三件，标 TEST / GAP / COUNTEREXAMPLE：

1. 解压后 sh replay.sh quick 两次，比对 test.out；若有 Lean 4.16.0，sh replay.sh lean。
2. §2 标准列：任取一个奇数 N≥9（不在 7 的例子里），按 a=(N−2)⁻¹ mod 4N、t=a/(4N)、s=1/2 手算三格，核"前两格各恰一人挡、换人，最后一格最小折距恰 1/N"。
3. §3 族：任取 k=4、N=13，选一个 L（lcm(1,…,26) 的倍数且 ≥100N³），核 (2) 的 T* 对全列严格安全，以及前排每格恰一人挡（i≡−j mod k）。另请核 §3 声称的 gcd(C)=1 与"首端点 j/b+1/(NL) 全被 NL 挡"。

交付：一份 .md（可附标准库 .py 与输出）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
