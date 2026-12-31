# PT-019｜R57-E 审查卡 甲 — Qwen4-Max (Thinking, WEB OFF) answer

Chat URL: https://chat.qwen.ai/c/0d4bd7b2-a09b-4245-8401-cf64f90c5993
Model: Qwen4-Max, mode "Thinking" (no separate "Qwen4-Max Thinking" entry in the model list; Qwen4-Max + Thinking is the closest). Web search not enabled (Select Mode menu showed "Web search" unselected; answer cites no web sources).
Status: "Thinking completed" shown; answer finished, no stall or loop.

Verbatim answer text (copied via the page's Copy button):

**PT-019｜R57-E 审查卡 甲 · 手推核查（WEB OFF）**

**Q1｜TEST**
紧行全同号时，沿使紧行 |e| 增大的方向微移（sign(e)·δ>0），紧行由 d 升为 d+v_jδ 严格上升，非紧行因 |e_k|>d 有严格余量、小 δ 下仍 >d，故 f 严格提高；峰处必双侧紧，两紧行相加消去 d 得 α(v_i+v_k)=m_i+m_k，故 α=(m_i+m_k)/(v_i+v_k)∈Q（d>0 保证符号可分、紧行处非折点）。

**Q2｜TEST**
由 αv_j=m_j+e_j 直接得 Cv_j+Be_j=(A−αB)v_j+B(αv_j−m_j)=Av_j−Bm_j，且 z_i=z_k=m_iv_k−m_kv_i；括号式 v_j[v_i(λ_j−λ_i)+v_k(λ_k−λ_j)] 展开即 v_j(C+Bλ_j)，λ_i<0<λ_k 使两项非负且不同时为零 ⇒ z_j>0，C=e_k−e_i≥2d>0（B≠0 由速度相异）。

**Q3｜TEST**
v_j(Cu+αℓ)=(z_j−Be_j)u+ℓ(m_j+e_j)=n_j+ℓm_j+r_j(u)+(ℓ−Bu)e_j 逐项恒等，对任意实 u 与整数 ℓ 成立（ℓ∈Z 只用于保证 n_j+ℓm_j∈Z），与 b、c 取值无关。

**Q4｜GAP**
"开区间"（凸集沿 y 投影＋y 向严格，可取 u∈int J_n 作见证）与 FM 严格性传递（严格＋非严格⇒严格，单变量区间交精确）本身成立，但 y=Bu 时条件退化为 d<r_j<1−d，而 r_j 只保证 ∈[b,1−b]，故"含 B·J_n"需 **b>d（即 c+1≤N）**——卡内 c 未定义、b>d 未证；且"同圈／同方向／相邻取整"未定义，⇔ 只验得"ℓ∈Y_n(d)⇒f(Cu+αℓ)>d"一向，逆向（任一合格改善必可参数化为 u∈J_n、|ℓ−Bu|<1，含 b-边距限制）缺构造。

**实例·纯算术｜TEST**
m=(0,1,2,2,3)、e=(5,4,−2,3,2)/11、A=−2、B=−3、C=−7/11、z=(−2,−3,−2,−4,−5)、取 n≡−1 得 r=(562,451,562,340,229)/784∈[1/5,4/5]（u 在窗内）、Δ=−451/784 且 |Δ|<1、t=Cu+αℓ=−61/112≡51/112 (mod 1)、折距 (51,41,20,31,21)/112 最小 20/112=5/28，1/6<5/28<2/11 全部复核通过。

**实例·作为设定实例与"严格改善"演示｜COUNTEREXAMPLE**
d=2/11>1/6=1/N（手推 Q≤12 全部候选可知 5/11 确为该 V 的全局峰），直接违反 d<1/N 前提，故非本设定实例；且 ℓ=−1∉Y_n(d)：v=4 行 r+Δe=23/28>1−d=9/11（差 1/308），f(t)=5/28<d=2/11 是**下降**而非严格改善（另：配对取 i=速度1 为 λ 最大、k=速度4 为 λ 最小，取向与 Q2 规定相反，故 z<0、C<0，仅为镜像标号）。

TF OPEN · WEB OFF · 未上墙、未改台账。
