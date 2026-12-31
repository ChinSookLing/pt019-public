# PT-019｜最后一道门 咨询卡（A05 DeepSeek）— R64

Chat URL: https://chat.deepseek.com/a/chat/s/08a5287d-b623-4ee6-b644-ca10cbc70138
Chat title: 最后一道门咨询
Settings: DeepThink ON, Search OFF (Web search not used)
Attachments: PT019-ADVICE-CARD.md (2.32KB), PT019-R63-E.md (11.69KB), R63-FINAL-RULING-summary.md (487B)
Prompt sent: PT-019｜最后一道门 咨询卡（A05 DeepSeek）。请按 PT019-ADVICE-CARD.md 回答 1–3。关网（WEB OFF），不写暴力程序，不扩样。终端公式（TF）OPEN · 不上墙、不改台账
DeepSeek: "Thought for 74 seconds"; no server-busy error, single successful generation.

## Verbatim reply (copied from the page)

【IDEA】1. 站第三条：以 Hesper 的 §6 整除前缀 \(P=D/B\) 为主舞台，用 Astra 的“失败共存”作反证检验；相邻强制切点只作端点校验。理由：§6 已有明确整除结构 \(G_v=s_v/q_v(B)\)，可直接把“失败边”变成整除证书；纯 Astra 的共存问题太粗，容易回到“共同选择”；纯 Hesper 只给候选段，仍可能逐段试。相邻强制切点虽给 \(bc-ad=1,\ bd\mid D\)、端点行 \(b\mid v,d\mid w\)，但段公周期常为 \(P=2D/(bd)\)，未必是 \(D/B\) 形式，结构要多一层，故不作主舞台。

【IDEA】2. 机制骨架：对真整除前缀 \(P=D/B\)（\(B>1\)，端点行满足 \(v_b=2Bk_b\)），令
\[
K_v^{(B)}=\gcd\{k_i:v_i=v,\ i\text{ 在段内}\},\quad
q_v(B)=\frac{B}{\gcd(v,BK_v^{(B)})},\quad
G_v=\frac{s_v}{q_v(B)},\quad
z_v=\frac{v}{\gcd(v,BK_v^{(B)})}.
\]
下降条件写成
\[
(r_B+1)\Delta_i<
\frac{s_{v_i}}{q_{v_i}(B)}+\frac{s_{v_{i+1}}}{q_{v_{i+1}}(B)}. \tag{A}
\]
最小反例整链给 \(N\Delta_i<s_{v_i}+s_{v_{i+1}}\) 且 \(\gcd(v,K_v^{\rm all})=1\)。若边 \(i\) 在 \(r_B=N-1\) 时失败，则
\[
\sum_{u=v_i,v_{i+1}}s_u\!\left(1-\frac1{q_u(B)}\right)
\ge s_{v_i}+s_{v_{i+1}}-N\Delta_i>0,
\]
故至少一端 \(q_u(B)>1\)，即存在素数幂 \(p^e\mid B\) 而 \(p^e\nmid uK_u^{(B)}\)；若 \(r_B<N-1\)，另记人数缺口证书 \((N-1-r_B)\Delta_i\)。把这种 \(p^e\)/人数缺口作为失败边证书。反攻路线是：假设每个真前缀都有失败边，沿 \(B\to B/p^e\) 的整除降阶追踪证书；段扩张使 \(K_v^{(B)}\) 整除下降，\(q_v\) 的缺陷要么保持并强化，要么在 \(B\) 降阶时消失；若消失，就用 (A) 的差额与 \(r_B\) 变化检查该边是否转成功。要求所有失败边证书不能在同一整除链上共存。绕圈检查：证书只读段内 \(\gcd(v,BK_v^{(B)})\) 与固定 \(\Delta_i\)，不重新选端点；它检验的是“证书消失 \(\Rightarrow\) 该边过 (A)”的局部蕴含，不是找一个共同 \(B\) 让所有边同时过。

【TEST】相邻强制切点可作校验：若 \(a/b<c/d\) 相邻且 \(b,d\le N\)，则 \(bc-ad=1\)、\(bd\mid D\)，两端中心行分别满足 \(b\mid v\)、\(d\mid w\)。可用来限制哪些 \(B\) 的整除前缀端点真正落在链上，避免把任意 \(B\) 都当成候选。

【GAP】3. 最可能失败的第一步：证书消失后该边不一定自动过 (A)。扩段同时使 \(r_B\) 增加、\(K_v^{(B)}\) 变小并可能引入新边；右端 \(G\) 增大与左端 \((r_B+1)\Delta_i\) 增大在竞赛。尤其短前缀常是 \(r_B<N-1\)，人数缺口证书与素数幂证书可能互相抵消。因此最可能断在“失败边可选唯一极大证书，且 \(B\to B/p^e\) 时证书不转移”这一步；这一步若不成立，机制仍会退回逐段选择。
