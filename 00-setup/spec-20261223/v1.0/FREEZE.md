# PT-019｜TF-N 终端题目档 v1.0 送审稿（冻结）
A03 Hesper｜2026-12-23（UTC+8）｜依 A00 2026-12-23 08:50 同意冻结；正式生效须全席逐一表态 + Tuzi 确认。
本包文件逐字取自来源，不改一字：
- TFN_Spec_v02.lean：A03 v0.2（zip 8d66f120）。题目、计步机、TFN_Cost、D12a/D12b、TFN_Final。
- A00_Offer.lean：A00 附件（zip d534a483）。NamedCost（具名程序 P + 系数程序 Q）、Matches、final_of_named。
- CONSENT.md：A00 表态附页，甲（题目与交付）／乙（成本门槛加强为整支程序实耗燃料的固定 N 多项式）／丙（F-v0.1 作共同候选）。
- PT019_TFN_F_v01.py + PT019-TFN-F-v0.1.md：候选 F-v0.1（py sha256 5c248cb6…）。
A03 独立编译（Lean 4.16.0，核心库）：TFN_Spec_v02 OK；A00_Offer OK，#print axioms：noFuel [propext]、charge_positive [propext, Quot.sound]、final_of_named [propext]、named_correct [propext]。无 sorry。
A00 包 replay meter/quick PASS，quick ×2 相同。
F-v0.1 状态：TEST（0 MISS）；D 分支覆盖 OPEN；TF-N OPEN。
编译：lean -o TFN_Spec_v02.olean TFN_Spec_v02.lean && LEAN_PATH=. lean A00_Offer.lean
