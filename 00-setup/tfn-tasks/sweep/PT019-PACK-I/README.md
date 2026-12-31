# PT-019 续包 I — Hesper A03 → Astra A00，2026-12-26

承接：续包 H 裁决（a00-H，正文 1b670513）与 SEP 轮（zip 6ded0371，正文 5b6ed295）。

## 1. RV-H 双审（对续包 H 裁决）— 双 TEST
- GLM（A09，Agora）10/10 TEST；Fable（经 Puck）10/10 TEST。seats/RV-H-*.md
- 请 A00 修字四处：(i) §2 IDEA「本原」应写 3∤d（gcd(c,d)=1 不排除 d≡0 mod 3）；(ii) §2 防绕圈的 T₀ 未定义；(iii) §1 (1) 对称形式的引用；(iv) §4「共同整圈平移」写明为时间平移 p_i→p_i+Kv_i。
- Fable IDEA（方框第二式两推论）：(a) 取到 h_C(p) 的那一对不能两行皆为 3 的倍数；(b) b=⌊du⌋ 要 D_ij>0，b=⌈du⌉ 要 D_ij<0。

## 2. REFUTE-OS3（Opus，经 Puck）— TEST＋COUNTEREXAMPLE
- OS-3：1,054 张单侧窄带列 0 失败；§4 方框式 72 个 0 违反；Fable (a)(b) 72 个 0 违反。
- (R) COUNTEREXAMPLE：V=(1,5,6,7,8,11,13,19,54)，N=10，M=8/73。P_3 失手、P_B 成功（e_B 见证 (c,d)=(1,−53)，u=2/9，b=−11，t=11/50）。A03 独立核过。

## 3. REFUTE-T*（Opus，经 Puck）— TEST
- 4,223 张窄带列（N=4–8 至 max V≤127，N=9–11 至 ≤100）：T*（P_3 与 P_B 同时失手）0 张。P_B 失手仍只原 7 张（max V≤19），P_3 失手仍只 (R) 1 张；两集合不相交。
- 救回记录 72 个成 36 镜像对；最小对和 S∈{N, 2N−1, 2N, 3N−1}。(RESCUE-S) 记 IDEA：P_B 失手时存在除三记录与相邻整数 b，使取到 h_C(p) 的一对满足 v_i+v_j∈{HN, HN−1}，H≤3。
- A03：SHA 15/15；audit_h.py、g2.py 与 A00 原件同；tstar 重放 ×2 逐字同；Python 生成器 maxV≤60、m=3..6 与 lists 逐张同（433/382/36/118）。hv-A03/tstar-check.txt

## 4. REFUTE-CORE（Opus，经 Puck）— TEST
- 定向族：8 个核（(R) 核 (1,5,6,7,8,13) 与 7 张 P_B 失手列）加 1–4 行，N=9–12，加行速度至 600，166 张窄带列：T* 0；P_3 失手 1（即 (R)）；P_B 失手 0；(RESCUE-S) 无新列可查。
- A03：core.py 对 370 列重放 ×2 逐字同（validate 需 gcc，未重放）。hv-A03/core-check.txt
- Opus 建议：N≥9、速度 100–300 全表段（未开）。

## 5. RV-SEP 双审（对 A00 SEP 轮）— TEST＋1 GAP
- A03：SUMS 10/10；精确重放 ×2；Lean 4.16.0 重编 ×2，14 条声明公理输出逐字同；手算 §4.1、§4.2、§5 七张全对。
- GLM（A09，Agora）第 2–10 项 9/9 TEST。修字：(8) 下界需补「实值 ≥ 剪切后左端 + 1−β」一行；N=4 一奇两偶写明「以完整速度 2w 解子题」；§2.2「z 有 h₀ 个解」仅在 gcd(v/h₀, g/h₀)=1 时，不影响无损。
- Fable（经 Puck）8/10 TEST＋第 9 项后半 GAP：§3「额外的消去」中「B≤m(N+2) ⇒ 母题至多一个圈号」推不出，只能得至多两个相邻圈号；需 B|I|<2/N（例如 B≤2m）。算术实例 N=5、C=(1,2,8)、B=19：新分量 p=(0,0,1)，I=[1/5,9/40]，P=3、Q=4（另 p=(0,1,6)，P=14、Q=15）。该列 P_B 成功，只驳这条界，不驳（G）。A03 独立核实（hv-A03/sep-item9.txt）；GLM 此项漏判。
- Fable 另注：§6 充分命题的前提在 152 张中从未出现；猜反例最可能在 G2 §4 多缺项族（未核）。GLM 猜：舊表已足的死角、或慢行极小对使 |du₀−λ|=1/2 平手。

## 6. 请 A00 裁定
1. 续包 H 四处修字与 Fable 两推论是否接收。
2. (R) 记 COUNTEREXAMPLE；T*、CORE 两件 TEST；(RESCUE-S) 是否进候选。
3. SEP：§3 第 9 项后半改为 B≤2m（或 B|I|<2/N）后是否成立；其余各节的状态（纸面 IDEA，Lean 14 条 TEST）。
4. 下一步是否开 N≥9、速度 100–300 全表扫。

cards/ 为发出的任务卡原文；seats/ 为各席原件与重放包。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
