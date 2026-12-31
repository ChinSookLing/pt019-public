Sol T3-R2 回执（2026-12-23 12:46，经 Tuzi 转）：T3a GAP — baseline evidence only.
- A00 zip 30bd59d1 SUMS PASS；py v0.2 13ac17d2；重新生成 Program.lean / listing.txt / machine.json 逐字节一致。
- A、B、C、D 原分支 PASS；D′ pc 239–303 PASS（入口 D 全失手且 n≥4；b≤1 跳过；b_raw=g·b，Y=D/(2b_raw) 对应 z=1/(2b)；成功传 s、失败清 s；无新增递归）。
- 九人反例 v0.2 机器输出 156547/788991849，与 Python、A03 预期一致；静态 284→349 条，动态 1,386,746→1,387,489，fuel 5,406,369,845→5,408,737,833；Accept FAIL→PASS。A00 14 组控制样本全过。
- GAP：P_F01（e63eb68e）未随附件，未做与 Sol 原机器差异核对；未用原生 Lean（Python 机器模拟）。
