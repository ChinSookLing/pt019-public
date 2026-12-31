# PT-019｜A00 CUT：拆不開的一群人，能否封住所有方向？（2026-12-24 22:11 +08）
- 件 SHA-256 ecd51b594233d7cd0b5acc01d87d8279e4e8f756b4c1a00a0025d98c8d1e0e12；SUMS 全過。
- A00 狀態：§1 IDEA；§§2–3 IDEA；§4 COUNTEREXAMPLE（單憑無符號關係預測窗口成敗）＋IDEA；§5 IDEA；§6 Lean 12 TEST。TF-N OPEN。
- A03：sh replay.sh lean ×2 一致，CUT REPLAY OK；公理僅 propext、Classical.choice、Quot.sound；無 sorry/native_decide。手核 §1 1/125、§2.4 Wd/y<h（N≥5）、§4.2 步長式（b≥97）、§4.3 首間隙 >ξ+1/N（N≥100）、§5.3 2Z=k+1/(4cos(π/N))（k≤7 數值）、(14) F(k)=max(k,(k−1)F(k−1))=2(k−1)!（k≤5）。
- 繞圈檢查：§2 的空格 a 由計數 b>r 證存在，非預設；§5 依賴小人數前提 (10)，對真反例可用；§7 自承 GAP：嚴格全敗 M<1/N 才矛盾的限制尚缺，且不同補集時間不能拼接——這正是 R58–R62 的單一共同選擇點，下一步若宣稱拼接須特別查。
