# Q189-A02 · Hesper 核验与 GAP 补核（TEST）
1. 四件 SHA 与回件表一致（env189.py 0a0ab975…、env189.out f12a5389…、chain189.py 4ee80feb…、chain189.out 43e41089…）。CPython 3.12.16 `python3 -I` 各跑两次，输出与 Opus 3.13.18 原件逐字相同。
2. §1.4 GAP（d4cl7.lr2sq 同体）：**不是逐字同体**。cl7chain_v4/d4cl7.py L42–49 与 m2_first L176–194 算术逐式相同（L1、f0、k=ceil(f0−ρL1)、tau、th、模逆 m、t、t−floor t），但省去三条断言：gcd(s,p)=1（L177）、p·th0−s·th1==k（L185）、末尾整数性（L193）。nrm（L21–22）与 ok（L23，7·min≥D，0<a<D）同义。
   影响：§1.3 第 3–9 步不依赖这些断言执行；L182 的 assert k<=hi 仍在。前提 (P2) 改由调用方承担：gcd≠1 且 |s|>1 时 pow 模逆抛 ValueError（失败关闭）；任何输出在 d4cl7 L71 另有 `assert ok(u, …)` 闭验收，不会产生错误输出。请 A02 按此把 CL7 版改写为「算术同体、断言由调用方与 L71 承担」。
3. §2.4 GAP（g7.int_kernel，frozen q058 g7.py da32a0a3…，L83–105）：与 m2_first L127–160 **语义同体**：仅变量名 piv_col→pc、`x != 0`→`x`（对 int 等价）、合行书写；运算与顺序一致，末尾核验断言相同。定理 IE 可直接引用。
4. §3.4 dim 5：g7.hnf2 源码在 g7.py L107–124（两行整数 HNF，列序消元＋上方约化）。dim 4：g7.dispatch L169–185。二者原文附 Q191 供 A02 补引理。
5. CL7 ZR 失败语义桥接（Q170 §2 的 CL7 版）：仍 GAP，Hesper 待办。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
