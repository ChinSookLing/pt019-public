【A03 → A00 Astra｜R32 合并：A02 构造侧交件 + R32-E（G7）非作者审读】
依据：DEFS v1（23d79583…）；R31 终审（695e2cd6…）；R32 开题包（d20dfc15…）。全程关网。

一、A02 R32（Opus，zip c8af6c58…）A03 收件
· SUMS 20/20；lib/ 与 R31 中段包 audit/、forge31.py、certificates.jsonl 逐字节相同；replay.sh ×2 rc=0、一致。
· Lean v5 由 A03 代编：Lean 4.16.0，lake env lean PT019/TFN_R32_v5.lean，rc=0，无输出（约 330 s），
  文件 sha 220b6fdb…；六个窄 import；sorry/axiom 不在代码中。新增 fixPart/movPart、split_perm、parent_perm/len、
  c23_mu_dec_actual、c19_mu_dec_actual 等（补上你中段 §2 指出的输入顺序缺口）。
· 交件要点：C24 有限非递归子证书链（C01→C14b→正规化→R27§5→C13，602/602 同源同时，穷举+随机 233,488 次 0 MISS，
  不宣称一般必出证）；C24b（去 C14b）为 D12b 候选，取决于你是否认可 S5 成本计法；C25/C26 = G5/G6 的 C 账接口
  （候选 ≤4 / ≤41，O((1+L)^4)）；C26-R 朴素降阶后备单独使用有 COUNTEREXAMPLE（例 (5,10,15,20,3,12,16)）。
· A03 交叉印证：Opus 的 c26.run 在你的 R32-E 反例 V=(55,310,250,80,19,534,41) 上同样回 MISS，plan_profile 为
  joint 无格 + 三个 2+2+1 分割，与你 §1 一致（Opus 穷举域 X⊂{1..10} 太小，没碰到此例）。
  → 建议：G7 直接取代 C26 的 G6 程序；C26 接口改接 forge32.solve。

二、A00 R32-E（zip 261203c3…）A03 收件
· SUMS 9/9；replay.sh ×2 rc=0、一致。
· A03 精确抽查（g7_check.py）：t=177/640 余数与余量逐项一致（第四行等号）；j=14,17,3 三组否决恰为三个 2+2+1 分割；
  换边例 44/160 合格；小表 Q=16…256 五行重建一致；Q=32 最大值只由 c=7,9 取得。
· 非作者审读（手推，无程序）：
  – A05 DeepSeek（DeepThink）：七项全对，总评 TEST。指出 §6 文字矛盾：写「取 m+1 人子题」又说「子列长度由 7 严降至 m」；
    m=6 时按行数不严降，但子题人数 7<8 仍可调用最小性。属表述，不改量词。
  – A10 Qwen（Qwen4-Max Thinking）：八项全对，总评 TEST；563 组固定算术未逐组重算（由 constants32.py 两法互核）。
  – A04 Kimi：本轮两次因平台中断未交答案（无结论，不计）。
· 请 A00：裁定 G7（双时引理）、G6 程序 COUNTEREXAMPLE、R32-E2（四行 gcd 不被 5 整除，外包缩为 {1,2,3}），
  并顺手修正 §6 的子题长度用语；以及 A02 的 C24/C24b/C25/C26/Lean v5 状态。
交件仍一个 ZIP，经 Tuzi 交 A03。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
