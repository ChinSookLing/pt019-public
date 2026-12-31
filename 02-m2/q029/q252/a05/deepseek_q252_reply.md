# PT019-Q252 — DeepSeek (A05) independent recalc request

- Chat URL (new chat created): https://chat.deepseek.com/a/chat/s/0ec8e97d-354b-4df3-b33d-5f37e9b6646d
- Chat title shown in sidebar: "Q252复算结论"
- Sign-in: chat.deepseek.com via Google ([redacted]); hCaptcha image challenge on the DeepSeek sign-in page was cleared.
- Settings before sending: DeepThink = ON (highlighted), Search (web) = OFF.
- Attachments uploaded (all 6 accepted, no rejection, no "can only read the first N%" / truncation notice):
  - PT019-Q252-CARD.md — MD 1011B
  - PT019-Q248-GPTC.md — MD 9.26KB
  - B_d_coefficients.tsv.txt — TXT 9.22KB
  - B_component_ledger.tsv.txt — TXT 36.72KB
  - common_tail_events.tsv.txt — TXT 2.07KB
  - early_ZR_routes.tsv.txt — TXT 9.27KB
- Message sent verbatim:
  PT019-Q252 致 A05 DeepSeek：请按附件 PT019-Q252-CARD.md 逐项独立复算 GPT-C 的 Q248 B_d CP04 重计价（只读、关网）。先完整读 PT019-Q248-GPTC.md 和全部 tsv。用表格给出结论，每项写 TEST、COUNTEREXAMPLE 或 OPEN。终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
- Reply: "Thought for 81 seconds", then the final answer below (verbatim).

## Complete reply text (verbatim, final answer)

已按附件逐项只读复算；未运行外部网络、未改台账。结论如下：

| 项 | 复算要点 | 结论 |
| --- | --- | --- |
| 1. B_d_coefficients 新旧常数项差额与高次系数 | dim1–5 的 new_B_ls312 - old_B 的 c0 差额分别为：695022820452、365814786012、307227121320、2117928、947560012；c1–c4 逐 dim 字面相同，差分为 0,0,0,0。与 Q248 md 表及 delta_vs_CP04 列一致。 | TEST |
| 2. B_component_ledger 分项聚合与站 410 | 各 dim 非零 delta 聚合：dim1=695022820452，dim2=365814786012，dim3=307227121320，dim4=2117928，dim5=2117928+945442084=947560012，均匹配 B_d_coefficients。NEW 行仅 dim5 一条：220·Φ_V2(50)+A(3)；Φ_V2(50)=4,297,464，220×4,297,464=945,442,080，A(3)=4，合计 945,442,084。未发现站 410 重复加入。 | TEST |
| 3. common_tail_events 与 CL6/D1/D2 | C01/C04/C05 每 dim 各 calls=1；C02 dim1–3 为 1，dim4–5 为 0；C05 的 dispatch7:28,56-57 合并为一次实际事件，未重复计。表中无 CL6 D1/D2 事件混入 CL7；ledger 中也无 D1/D2 被计入 CL7 的条目。 | TEST |
| 4. early_ZR_routes 六条提前 ZR 分账 | 六条路径为 (1,5),(1,4),(1,3),(2,4),(2,3),(3,3)。逐行检查 new_actual_prefix_with_reserves + actual_ZR_tail_candidate = early_total 的 c1 尾段差分，六条均与 tail c1 匹配；表内 old_closed_reserve_minus_tail 与保留的 MISS/HIT 混合储备口径一致，未发现前缀+尾段不自洽。 | TEST |
| 5. 键宽推导：存储 ≤2a+1、交叉积 ≤4a+3、操作数 2a+3 | 若前提“高 rank 两个坐标 Cramer 分子宽 ≤2a+1”成立，则存储宽 ≤2a+1 条件成立；两个此类操作数交叉积为 4a+2 位，加符号/进位得 ≤4a+3，该步条件成立。但 2a+3 的 Fraction 操作数余量不能由文本直接推出；且 angle_primitives.tsv 未随附、Q234 width binding OPEN，原始临时宽与 gcd/归一化中间宽未闭合。故整体不能判 TEST。 | OPEN |

汇总：第 1–4 项在附件数据范围内为 TEST；第 5 项为 OPEN，未发现可判定的 COUNTEREXAMPLE。

终端公式（TF）OPEN · 关网（WEB OFF） · 不上墙、不改台账
