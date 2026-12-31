# PT-019｜A00 CROSS：刪行答案怎樣接回？（2026-12-24 22:48 +08）
- 件 SHA-256 c4cd5e9ede10c4212725681f79c3f477830513719b9be661380a6c13ee404a8a；SUMS 全過。
- A00 狀態：紙面 IDEA；§4「任意固定刪行答案的整數組合足夠」COUNTEREXAMPLE；有限核算與 Lean 8 條 TEST；兩倍餘量能否互取 GAP；TF-N OPEN。
- A03：quick ×2 一致（CROSS REPLAY OK）；Cross.lean 單獨重編，8 條公理僅 propext/Classical.choice/Quot.sound，無 sorry/native_decide。另以分數獨立核 §3（N=9,10,13）：x∈X_1、y∈X_{L−1}，x±y 皆失敗，3x+y 全列嚴格安全。
- 繞圈檢查：§1 三倍接回的共同符號由「其餘行不挑符號」證得，非預設——不是 R58–R62 型。§4 正是把「每張子題取一個定值再組合」整族否決；§5 的移動量 η 由 Y 行精確算出。§6 GAP 仍是「子題安全集之間的共同方向」，下一步須保留閉分量（含單點）而非單一定值。
