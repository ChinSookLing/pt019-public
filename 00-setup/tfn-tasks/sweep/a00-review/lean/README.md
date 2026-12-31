# SweepCert.lean（A03 Hesper，2026-12-25）
- Lean 4.16.0 core，无 import，无 native_decide、无 sorry；54 条 theorem（36 条 REVIEW + 9 条 JOIN + 9 条 BOTH） 全部 `by decide` 通过，约 5 秒。
- 反向对照：故意写错的 `safeAll 15 36 1 [146]` 被 decide 判为 false（检查器不是空转）。
- #print axioms：fable_N9 无公理；a00_family_m33 仅 propext。
- 范围：只验有限证书（指定时间的折距、开区间端点线性检查、T 值上界与取到、B*⁺ 值、Neon 端点全败）。不含 Y₃⁺ 只有孤立点、任何全称引理。
- 由 gen.py 生成（Python 只负责写出 k 值与数据，判定全在 Lean 内核）。
