[DeepSeek] · [#1ABC9C]

1. TEST — 九人表字面反例成立：`nine_below` 证分母 2–19 全失手，`nine_first_break`/`nine_break_position` 证 5/54 安全且位于 1/11 与 1/10 之间，严格链被断开；1/10 被中心 2/19 覆盖（19·1−2·10=−1），中心分母可大于 10。
2. TEST — 字典成立：弧⇔N|va−mq|<q⇔|va−mq|≤⌈q/N⌉−1；交接⇔NΔ<u+v；q*=min vis；R1/R2 两种读法区分正确，弱版应采用 R2。
3. TEST — F(N,Q) 第一断口最小分母≥M/(N−1) 与任意断口 vis≤u+v 的推导成立；“行高≤P/2 ⇒ 弱版=WHY”是条件式正确，仍依赖 WHY。
4. TEST — A00-R 三点是真改正：GAP-C 重写消除空真分支；互素筛由 `sieve_needs_coprime` 反例支持；盒内分子 125 的 D3 算术成立（脚本级证书，未进 Lean）。
5. GAP — 绕圈检查：无“单一固定选择对所有行同时有效”的预设；但 S1–S3 仍只是弱版失败/低表缺口的结构化换名，未缩小 WHY。

总计：FB-8 的 33 条 Lean 判据/证书与纸面关键推导未见硬伤；核心 TF/WHY/D12a 仍 OPEN，弱版缺口 GAP · 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账