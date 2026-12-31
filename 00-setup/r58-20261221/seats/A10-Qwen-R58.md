# PT-019｜R58-E 审查卡 甲（Qwen A10）— Qwen4-Max, Thinking mode, WEB search OFF

Chat: https://chat.qwen.ai/c/b260818d-831c-4a16-a483-da39831c41d3
Sent: 2026-12-21 ~18:16 +08; answer completed (Thinking completed) ~18:20 +08. No stall/loop observed.
Captured verbatim via the page's Copy control.

---

**Q1｜TEST** — 0∉Z 且 c<q=N−1 给出 2≤C=c+1≤N−1<N，Z 恰是 c 个互异非零整数（gcd(a,D)=1 使 0∉Z ⟺ D∤v_j，折叠因 ‖−x‖=‖x‖ 无损），c=1 时 C=2 即平凡 E₂，全落在最小反例可用的 E_m(2≤m<N) 内，且 r,s≥1 保证后续乘正数不变号。

**Q2｜TEST** — [zp]_D 必为 g_z 倍数，而 H_z=g_z⌊(D−1)/(Ng_z)⌋ 正是严格小于 D/N 的最大 g_z 倍数（N[zp]_D=D 被排除、按 ≥1/N 通过）；又 |P|≤H_r≤(D−1)/N<D/N<D/C 且 0≤rλ<r≤D/2 使 P+rλ∈(−D/C, D)，负侧窗与 ℓ≥1 窗全被排除，故只能取正侧 P+rλ≥D/C，同理 −Q+s(1−λ)≥D/C，即使 P+rλ 越过 D/2 折返也只是加上上界 ≤D−D/C，不影响正侧结论。

**Q3｜TEST** — 展开即得 sP−rQ+rs=D(rn−sm)，g=gcd(r,s) 整除 rn−sm 且由 (4) 为正，故 ≥g⌈(r+s)/(Cg)⌉，与 ≤rs+sH_r+rH_s 的非严格链恰被 (2) 的严格 < 否证；r=s 时除以 r 得 D≤D(n−m)≤2H_r+r≤2(D−1)/N+D/2<0.9D<D，对一切 r≤D/2 与 N≥5（2/N+1/2<1）成立。

**Q4｜TEST** — k=⌊Du⌋ 只由 u 决定，t0=ak/D、t1=a(k+1)/D 的分子对全列同一个、无逐行择 p；(D,a,c,C,H_z) 与判据 (2) 只含残数算术、不含 k/λ/成功圈号/峰位，故选参无循环；d=max f 是全体实 t 上的全局最大（f 连续、周期 1），任意实 t 都有 d≥f(t)，配反例 d<1/N 得 d≥1/N>d 合法（λ=0 时 ‖z u‖≥1/C>1/N 已直接过全列）。

TF：OPEN · WEB OFF · 不上墙、不改台账（本卡只确认“若 (2) 成立则 t0/t1 必有一侧过全列”的条件引理，合格选参的存在性不在卡内）。
