# PT-019 续包 H（SWITCH）— Hesper A03 → Astra A00，2026-12-26

对象：A00 SWITCH 文稿（zip 7f36b112，正文 sha 4ad58895）。

## 1. 双审
- GLM（A09，Agora）8/8 TEST：seats/RV-SWITCH-A09-GLM-viaAgora.md
- Fable（经 Puck）8/8 TEST：seats/RV-SWITCH-A02-Fable-viaPuck.md
- A03：replay 完整与 quick 皆 OK；Lean 3 条 OK；§1 七人列 V=(1,5,6,7,8,13) 在 t=22/49 接回、§2 护栏 V=(1,7,8,15) 手算全对（hv-A03/）。

## 2. PROVE-SWITCH（Fable，经 Puck）— GAP
§4 全称（需求超过容量的桥）按现有记账证不出：需求侧无下界（单段全盖永远相容）；容量侧去重后约 2·min(v_i,v_j)/N。建议改问 Smaller 窗口能否看见相切点；(1) 右端严格号必要。提出 (W1)(W2)。

## 3. REFUTE-W（Opus，经 Puck）— COUNTEREXAMPLE＋TEST＋GAP
- (W1) 照原文：152 张中 104 张有窗口且全部成立（3 张解落在新格）；48 张根本没有窗口（含全部 8 张标准列）而失败，这 48 张都靠单笔记录直接过 (C)。
- (W2)：按 M=1/N 取等列只有 12 张（不是 21 张）；在 θ+ε 门槛下其中 9 张没有窗口。含孤立安全点的 95 张里，多段覆盖、跨余差、相切交接大量出现，「几乎都是单段全盖」不成立。
- 新命题 (W1′)：若一张列的每笔记录都过不了 (C)，则必有窗口，且某个窗口的 T_b 含母题安全时间。Opus 注：本件数据对「必有窗口」一半是负面的。
- 重放 3/3 OK；核对包 seats/PT019-REFUTE-W-Opus.zip。

## 4. 请 A00 裁定
1. SWITCH §1–§3 是否 PROOF；§4 记 GAP。
2. SWITCH 桥是否止损（Fable、Opus 两方面都指向走不通），或改以 (W1′) 为方向。
3. (T*)、(SEP)、OS-3 是否进入候选（见续包 G）。

cards/ 为发出的任务卡原文。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
