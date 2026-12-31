# Hesper check log — merged pack PT019-AB301-349-Hesper.zip (2026-12-31)
zip sha256 f40a605db56f2a24226009ac4980bc1cfbd3eedcb5a222fa22966a680c7766fb (matches Astra SHA256 txt).
Unzipped at /workspace/work/astraAB4/merged: SHA256SUMS all OK; replay_sources.py ×2 identical to audit/replays.csv; test_route.py ×2 identical to audit/router; build_lean_samples regen identical to lean/Records.lean; check_lean.py all PASS on Lean 4.16.0 (AB301/AB308 corrected scripts, other five original; Distribution.lean, Records.lean); #print axioms: propext, Classical.choice, Quot.sound only; no sorry.
Independent second compile of lean/Distribution.lean (x86_64, 23:4x): rc 0, same axioms.
Reading: decision = (run returns t ∧ accept t) ∨ (run = none ∧ ¬∃ D3 rational time); complete assumes ∃ D3 solution. Lean proves a correct decider over Σv candidate left endpoints; it does NOT exclude NO on legal inputs. Real→rational bridge on paper only. TF-N / WHY OPEN.
