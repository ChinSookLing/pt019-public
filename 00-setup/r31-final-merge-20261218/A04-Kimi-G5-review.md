## Environment notes (kimi.ai PT-019 review task)

- Kimi page loaded at https://www.kimi.ai/ (not signed in; sidebar shows "Log in" and "Log in to sync chat history").
- Chat box has: text field, "Upload files or use more tools" pop-up button, reasoning-effort control showing text "InstantHigh" (pop-up/menu trigger), voice input, send button.
- Browser container file listing at file:/// shows NO /workspace mount (root has .cache, bin, boot, chromium, dev, etc, home, lib, media, mnt, opt, proc, recordings, root, run, sbin, srv, sys, tmp, uk, usr, var). file:///workspace/work/r31/up/g5-review-card.txt -> ERR_FILE_NOT_FOUND.
- Next step: try reading the local files from the run_script JS runtime (fs) to get the exact review-card text; tab.uploadFile may still map workspace paths for the attachment.
## Progress (kimi.ai, 2026-12-18)

- Signed in to kimi.ai via Google ([redacted]), chat history visible.
- Model menu confirms: K3.1 Pro selected (Value 1), Thinking effort High (Value 1). Tools menu shows no Web Search toggled on (web search off).
- Uploaded /workspace/work/r31/up/PT019-M6-A00-R31-E.txt (TXT 15.56 KB) to the new-chat box.
- Also uploaded g5-review-card.txt temporarily to read its exact text in Kimi's preview; that attachment is removed before sending.

## g5-review-card.txt content (recovered from Kimi preview, line breaks per preview layout)

【PT-019 · R31-E G5 非作者独立审读卡】
你是非作者审读员。附件 PT019-M6-A00-R31-E.txt 是 A00 的 R31-E 报告（繁体中文）。请只用纸笔推理，不写、不运行暴力搜索程序，不联网。状态词只用 PROOF / TEST / OPEN / COUNTEREXAMPLE / GAP / IDEA；你的结论最高为 TEST，PROOF 只由 A00 裁定。

背景：八人（N=8，七个非零整数速度），安全条件 N·‖t·v‖≥1（含等号），‖·‖为到最近整数的距离。四行为 4X（固定组），外三行为奇数 a、b 与 2r（r 奇）。G5 主张：对任意四个正整数 x_i 与任意正奇数 r，存在 s∈(0,1)，使 ‖x_i s‖≥1/8 且 ‖r s‖≥1/4；于是 t_k=(s+k)/4（k=0..3）中，2r 四格皆安全，两个奇速各至多挡一格，至少两格合格。

请逐项独立核对，每项答「对 / 错（给反例或指出哪一步）/ 不确定」：

1. §1 四格判据：奇速至多挡一格；2r 挡同奇偶两格或零格；‖rs‖=1/4 时 2r 不挡。§1 的 COUNTEREXAMPLE（V=(192,84,340,256,119,91,154)，s=1/15 全失、s=261/512 时 t=261/2048 合格）是否成立。
2. §2 化约：P、Q=8P、w=r⁻¹ mod Q、J、u=wj、s=u/Q 的构造使 r 行自动合格、最大二幂行自动合格；剩三行系数 c、±c 同类去重、P∣c 的行直接合格——各步是否正确。
3. §2.1 小表：请独立重建至少 Q=8,16,32,64 四行（J 大小与最大三项 B_Q(c)），并核 B_Q 的整数指示公式 floor((cj+H−1)/Q)−floor((cj−H)/Q) 对开禁弧是否正确。
4. §2.2 大模数偶系数 B_Q(c)≤7Q/64 的推导，特别是每周期禁格数 2p−1、扣 8 倍数格的计数（p≥8 为 p/4−1，p=2,4 为 1）、以及平移 Q/2 的配对论证。
5. §2.3 奇系数：65 点鸽笼得 hc=b+qQ（1≤h≤64，1≤b≤Q/65），h、b 同奇偶；F_M 的同余方向（m≡−qj mod h）与端点误差 E=b/2+h/4+1；A≤1/8+1/(8bh) 及 bh=1、3 的特例。
6. §2.4：从 Q 到 Q/8 共用同一个 A 只在 h 奇时成立是否正确；三条数值上界（142/1000、148/1000）与总比例 432/1000<7/16 是否成立；例外类 c≡±3 mod Q 只有一个正负类。
7. §3 与 §4：「前三格中必命中」、八人首个反例的奇偶分支是否穷尽；前缀和二分只需可加性、S(n,m,a,b)=S(y,a,m,z) 的倒排等式是否正确。
8. 其他你发现的实质缺口。
（§5 G6 / d=5 全型已标 GAP，本卡不要求审读。）


最后给一句总评（TEST 或指出 GAP / COUNTEREXAMPLE）。请用简体中文回答，简洁。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

---

## Kimi answer received (2026-12-18)

Chat URL: https://www.kimi.ai/chat/1a286753-ab02-8b93-8000-09ce5d16bcf4
Chat title: "PT-019 证明核" · Model: K3.1 Pro, thinking effort High, web search off · Attachment: PT019-M6-A00-R31-E.TXT 15.56 KB
Kimi never asked to run code, so no follow-up reply was sent. Final answer copied verbatim via the page's Copy control (markdown with LaTeX):

1. **对。** 奇速对应的整数 \(A\) 落在长度为 \(1\) 的开区间内，故至多一个，进而至多挡一格；\(2r\) 的 \(C\) 至多一个，其奇偶性固定，故挡同奇偶两格或零格。\(\|rs\|=1/4\) 时严格不等式无解。
   所列 **COUNTEREXAMPLE** 成立：\(s=1/15\) 时三行分别挡 \(\{0\},\{2\},\{1,3\}\)；\(s=261/512\) 时分别为 \(\{1\},\{2\},\varnothing\)。\(t=261/2048\) 的七个余量确为所列正数。

2. **对。** \(ru\equiv j\pmod Q\)，而 \(Q/4\le j\le3Q/4\)，故 \(\|rs\|\ge1/4\)。最大二幂行的相位为奇数乘 \(j/8\)，且 \(8\nmid j\)，故距离至少 \(1/8\)。\(c\) 与 \(-c\) 的否决集相同。若 \(P\mid c\)，模 \(8\) 约去 \(P\) 可知 \(c/P\) 为奇数，所以该行直接合格。

3. **对（独立重建了要求的四行）。**

   | \(Q\) | \(|J|\) | 独立计数要点 | 最大三项 |
   |---:|---:|---|---|
   | 8 | 5 | 无待计类 | 0，0，0 |
   | 16 | 8 | \(B(1,3,5,7)=(0,2,0,2)\) | 2，2，0 |
   | 32 | 14 | \(c=3,7,9,13,15\) 时 \(B=4\)，其余至多 2 | 4，4，4 |
   | 64 | 28 | \(B(3)=10\)，其余均不超过 8，且 \(B(7)=B(9)=8\) | 10，8，8 |

   开禁弧满足 \((cj-H)/Q<n<(cj+H)/Q\)，所以整数指示式恰为
   \[
   \left\lfloor\frac{cj+H-1}{Q}\right\rfloor-
   \left\lfloor\frac{cj-H}{Q}\right\rfloor .
   \]
   上端严格故减 \(1\)，下端严格故直接取下整；再扣 \(8\mid j\) 项正确。更高五行未逐行展开。

4. **对。** 每周期原禁格为 \(0,\pm1,\ldots,\pm(p-1)\)，共 \(2p-1\) 格。扣去 \(8\) 倍数格后，\(p\ge8\) 扣 \(p/4-1\)，\(p=2,4\) 均只扣 \(1\)，故剩余至多 \(7p/4\)。
   平移 \(Q/2\) 的论证也正确：对非端点的每个平移对，\(J\) 恰取其中一格；两个端点均被 \(8\) 倍数条件移除。因此 \(B_Q(c)\le7Q/64\)。

5. **对。** 65 点给出 \(hc=b+qQ\) 及所列范围；约分后 \(\gcd(h,q)=1\)，由 \(Q\) 偶、\(c\) 奇得 \(h,b\) 同奇偶。令 \(m=nh-qj\)，即得正确方向
   \[
   m\equiv-qj\pmod h.
   \]
   每个 \(m\) 只对应一类 \(j\bmod h\)，非空 \(I_m\) 的 \(m\) 落在长度 \(b/2+h/4\) 的区间内，故总端点误差 \(E=b/2+h/4+1\)。\(A\) 的积分式、奇偶结论及 \(bh=1,3\) 的三个数值均核对无误。

6. **对。** \(M=Q/8\) 时须写成 \(hc=b+(8q)M\)；只有 \(h\) 奇才能保证 \(\gcd(h,8q)=1\)，所以共用同一个 \(A\) 的条件确为 \(h\) 奇。首项实际至多约 \(0.1418427<0.142\)，其余一般项及例外项也分别小于 \(0.142,0.148\)。例外仅 \(c\equiv\pm3\pmod Q\)，确为一个正负类。故总比例
   \[
   <0.148+2(0.142)=0.432<7/16=0.4375.
   \]

7. **前三格与前缀部分对；奇偶分支有一处 GAP。** 两奇速至多挡两格，所以前三格必命中；二分只需要权值可加性，不需要前缀单调。倒排恒等式 \(S(n,m,a,b)=S(y,a,m,z)\) 正确，但计数解释宜写成
   \[
   n-\max\{0,\lceil(jm-b)/a\rceil\},
   \]
   否则在 \(jm<b\) 时原字面计数会超过 \(n\)，这不影响恒等式。

   奇偶分类漏写了：恰有一个偶数外行时，它可能被 \(4\) 整除，并不属于 \(2r\)（\(r\) 奇）的 G5 型。可修补为：把该行并入固定组，五行由 \(N=6\) 的较小存在性取共同安全的 \(s\)，剩下两奇行仍至多各挡一格。

8. **未发现 G5 主链的其他实质缺口。** 上述两处均属 §3／§4 的表述或分类修补，不构成 G5 的 **COUNTEREXAMPLE**。

**总评：G5 核心命题、存在性估计及取票构造给 TEST；§3 首个反例的奇偶分类有上述可修补 GAP。**
