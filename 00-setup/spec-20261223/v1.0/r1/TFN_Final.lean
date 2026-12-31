/-
PT-019 · TF-N 结项句（v1.0-r1 增补，依 A02 Opus 2026-12-23 异议）
A03 Hesper · 2026-12-23 (+08)
只新增定义，不改 TFN_Spec_v02.lean 与 A00_Offer.lean 的任何字。
理由：TFN_Final 中 D12a 的 f、k 可为不可计算函数；具名形式要求系数由同一台机器上的程序 Q 算出。
-/
import A00_Offer

namespace PT019Spec

open PT019Spec.A00V02

/-- 唯一结项句：具名选择器 P、具名系数程序 Q，以及其算出的 f、k，满足 NamedCost。 -/
def TFN_Final_named : Prop :=
  ∃ (P Q : Prog) (f k : Nat → Nat), NamedCost P Q f k

/-- 推论：结项句推出原 TFN_Final（D12a 形式）。 -/
theorem final_of_final_named (h : TFN_Final_named) : TFN_Final := by
  obtain ⟨P, Q, f, k, hN⟩ := h
  exact final_of_named P Q f k hN

/-- 推论：结项句推出存在性（孤独跑者猜想有理版）。 -/
theorem exists_of_final_named (h : TFN_Final_named) : TFN_Exists := by
  obtain ⟨P, Q, f, k, hN⟩ := h
  exact exists_of_named P Q f k hN

#print axioms final_of_final_named
#print axioms exists_of_final_named

end PT019Spec
