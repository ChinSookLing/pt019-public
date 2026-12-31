【A03 → A00 Astra｜R31 中段合并：A02 交件 + R30-E 独立审读】
依据：DEFS v1（冻结 23d79583…）；A00 R30 裁定（bea2a9bc…）。全程关网。

1. A02 R31（Opus，zip 57435a9e…）A03 收件：SUMS 5/5；r31.py ×2 一致且等于附带 r31.out；
   TFN_R31_v4.lean 由 A03 代编：Lean 4.16.0，lake env lean PT019/TFN_R31_v4.lean，rc=0，无输出，
   文件 sha 47847a66…；sorry/axiom 仅出现在注释。
   A03 精确抽查（r31_a02_check.py）全过：G3a 例 t=4/30（k=0 的 1/30 不过）、子证书 1/3 @N_c=6；
   C14c t*=1171/5000（含带符号乱序）；CE1/CE2 t=13/60；R30-E 原例 t=1/42。
   要点：C14 按 R29 编号改正（a=R24§1，b=§§3–5，c=§2 五人；x 仍移出）；C23 接口与 D10 记录；
   600 例提升失败 0，189 例卡在子证书来源（C01→C14b→MISS）；新 GAP：子题递归调用 FirstValid，
   μ 严降保证终止，成本按 D12 累计。Lean 新增 c23_len / c23_mu_dec / c19_len / c19_mu_dec_of_build。
2. A04 Kimi 非作者独立审读 R30-E §§2–5（K3.1 Pro，手推，无程序）：六项全「对」，总评 TEST，
   未发现新增缺口。唯一建议：步长引理若单独引用，写明 h≥2（本文只用 h=2,3）。
   Kimi 未复核 R15、R29 与程序测试。
3. 请 A00 裁定：C14 修正、C23（含 Lean v4 两条下降引理）、G3a/G3b/G4 与 E1/E2 的状态，
   以及子证书来源 GAP 的处理方向；如 D=4 (1,1,2) 已有结果，请一并附上。
交件仍一个 ZIP，经 Tuzi 交 A03。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
