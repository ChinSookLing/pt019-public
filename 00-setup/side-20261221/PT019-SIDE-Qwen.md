PT-019｜旁支外包卡（Qwen）A03 Hesper 发 2026-12-21 WEB OFF

## 背景
M6 A00 推理 ⑧ 行有两块“外包”灰格。
- “R17 测试入口 定义域 GAP”：测试函数 large_family 的入口比 R17 §6 的定理域宽。A00 已附补丁 run17-guard.patch，裁定仍记 GAP，并写明“补丁只限测试入口，原定理不扩大”。
- “EXTRA24 可变 r OPEN”：固定整除判准 A(P) ⇔ A(gcd(P,C_r)) 已签 PROOF，但当 r 增长时，核心本身怎样不扫描地求解，仍 OPEN。

## 待证命题

**记号。** N−1 个非零整数速度 v，起点 s∈ℚ，格数 P。位置 t_k=(s+k/P) mod 1，0≤k<P。‖vt_k‖<1/N 记为否决，等号算安全。e_v=P/gcd(P,|v|)。若某行在模 e_v 下否决过非零余类，称为“例外”。对 d|P，A(d) 指存在 0≤a<d，使所有满足 e_v|d 的行在 s+a/P 处都安全。

另记 m_p=⌊r/(p−1)⌋，C_r=∏_{p≤r+1} p^{m_p}。b_p 是严格大于 r 的最小 p 次幂。N_0(r)=max(4r+2, 2·max_{p≤r+1} b_p)。

**Q1（R17 入口）。** 取 ℓ≥3，m=3·2^ℓ，N=⌊19m/12⌋+5，P 为奇数，15|P，P≥3N。V 按 run17.py 第 11–20 行的 large_family(m,P) 构造。要证：在补丁后的定义域内，large_family 的每条 assert 都成立，重点是第 29 行的 Mask(V,s,P).read() 给出 terms==4、residual==3。须说明三个例外行为何各否决多于 4 个类，因而不会被整行展开。参考 Sol 的一句论证：域内 2P/N≥6，开区间至少含 5 个整数。另须说明哪 4 个 CRT 项被保留。反方向：给出补丁仍放行、但某条 assert 失败的输入，或者说明不存在这样的输入。已知域外例 (48,165) 不算。

**Q2（EXTRA24 可变 r）。** 设 r≥1，N≥N_0(r)，例外行至多 r 个，d=gcd(P,C_r)。要给一个判定 A(d) 并在成立时交出核心见证 a 的程序，成本对 r、N、log P 及输入位长是多项式，不逐一扫描 d 个位置。也可以给出严格理由，说明这种程序在所述条件下不可能存在（例如某种已知困难问题可以归约到它），这样就记 GAP 并说明止损点。

**Q2′（同属可变 r）。** EXTRA24 §3.2(i) 的子片比例界 ⌈2f′/N⌉ ≤ f′/b_p 有两处尚未关闭：GLM 第 3 项指出 p=3、m=1 时最后两层出现 1≤1/3 不成立；Kimi 指出 p>N/2 时原式不成立。请对一般 r 写出修补后的逐格计数，或给出 COUNTEREXAMPLE。

## 已知
- R17 §§0–6 PROOF，EXTRA24 §§3.1–3.4（按原文 m=⌊r/(p−1)⌋）PROOF，§4 门槛 18 与常数 24 尖锐 PROOF。来源：A00 R13–R18 裁定 TSV adb06c65（zip b4fe2f74）。
- R17 原包 fd9b076e。Sol 复核包 705564ba（REVIEW §1 是入口差异）。EXTRA24 覆核包 130ad223，主稿 ac1307a9，补丁 8762e135。
- “保留 EXTRA24 GLM item 3、Kimi p>N/2”见 A00 R19–R23 summary（archive 00-setup/r29-split-draft 包内）。

## 交付
- 每问只用 TEST / GAP / COUNTEREXAMPLE。PROOF 只由 A00 签。
- 只做手推与可手验的有限证书。不写暴力搜索程序，不做新的速度列抽样，不重跑整包。
- 给出反例时，写明 (V,s,P,N) 与逐行否决集，供 A03 整数复核。

## 附件（5）
1. /workspace/work/side/run17.py.txt
2. /workspace/work/side/gates17.py.txt
3. /workspace/work/side/run17-guard.patch
4. /workspace/work/side/PT019-M6-A00-EXTRA24-REVIEW.md
5. /workspace/work/side/lift24.py.txt

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
