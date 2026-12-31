# PT-019 覆蓋表 v1（Fable 主線）· A03 · 2026-12-28 13:05 +08
TF_N(V) = first valid a/d in M_N(V)；本表只列 Fable 路線規則。Astra 路線由 Tuzi 另行處理。
| # | 規則 | 條件（由輸入讀出） | 取時 | 狀態 |
|1| N≤7 全高度 | N≤7 | 既有 | PROOF（A00-R） |
|2| T4 小窗口 | 某 q∈[2,N] 不整除任何一行 | 1/q | Lean + 三席 TEST；未送 A00-R |
|3| T6 半點 | 恰一偶數行 R，奇數行 ≤(N−2)R/2 | 1/2+1/(NR) | Lean + 三席 TEST；未送 A00-R |
|4| T7 停車 | Σ_{v∈U}[2/N+2w/((N−2)v)]<1 | 窗口 |t−1/2|≤(N−2)/(2Nw) 內 D3 掃描 | 紙面 TEST（離散核心 Lean） |
|5| 變體 C | 見 FB-2 §5 | 1/2+[1/(NR),(N−1)/(NR)] | 紙面，常數 GAP（Kimi/Opus） |
|6| R5 | 五行以內無係數≤10^6N^2 的整數關係 | 安全集測度≥1/40 | 紙面 TEST |
|7| SW-1 匯總 | 兩兩互素 | 2–4 | 全蓋，除「重行形狀」 |
未蓋（MTSS 候選）：每個 q≤N 都整除某行，T6、T7 失手，且含五行內短關係。
普查（A03，cov.py）：N=8,B≤20：77,520 張，T4 64,778，T7 5，未蓋 12,737（16%，其中 12,248 含 a+b=c）；N=9,B≤18：未蓋 8,869/43,758；N=10,B≤17：2,241/24,310（2,239 含 a+b=c）；N=11,B≤16：833/8,008。未蓋表全部有解（已知小 N），只是沒有規則接住。
缺口 = 短關係多的表；Fable R5′（IDEA）：三行關係 ≲N²/400 仍有解 → 剩下的就是緊表型（約 N²/4 條 a+b=c）。

## v2 (2026-12-28 13:40) — after FB-4 + A00-R FB-2/3
- A00-R signed FB-2: 15 PROOF (T4, T6 enter M_N under signed conditions; T5 heavy-row structure with coprime/uniqueness conditions). FB-3: 33 TEST pending two-seat math review; G3 counterexample confirmed (A00-R Lean: whole rational window empty for two tables).
- New rule W_k (Fable FB-4, Lean window_pass/window0/window1_classes/window_count): layer k = denominators q in (kN,(k+1)N]; a/q passes D3 iff every row's residue va mod q avoids {0,±1..±k}; input-only reading: exists unit c with row residues avoiding {jc : |j|<=k}. T4 = layer 0.
- A03 independent rerun: N=8 B<=20 gap 12,737 → W1 12,518, W2 219, remaining 0; N=10 B<=17 gap 2,241 → W1 all. Fable: N=9, N=11 boxes also 0. Table (1,2,12,13,14,15,16) N=8 needs layer 2 (8/23). KEY-41 needs layer 3.
- G2 ruling (A03): W_k is a legitimate cube rule (candidates from input, verified by D3, terminates by the a/(u+v) critical-time bound up to 2·maxV). It is NOT a coverage proof: no uniform layer bound; "some layer always succeeds" = WHY.
- R5′ (FB-4, paper TEST): measure >= 7/240 − (422/243)|W|/N − relation cost; only reaches high tables. Fable correction accepted: covered tables also 97.4% contain a+b=c, so "gap = short-relation-rich" was wrong.

## v3 (2026-12-28 15:05) — after FB-5
- Variant C′ (paper TEST; Fable FB-5 §2, answers Kimi): one even row R, F = odd rows > (N−2)R/(2(N−1)), Σ_F min{2(N−1)+(N−2)R/v, 2(N−2)+2(N−2)R/v} < N(N−2). A03 rerun on N=8 B≤20 gap (12,737): catches 0 (gap tables have ≥2 even rows). Shrink 0.
- Kick rule (Fable PL, Lean arc3/kick/phase_lock): x, x±s child solutions with ‖bs‖≥1/N ⇒ one of three solves V. Recursive rule (uses child solution). Fable sample: 4,322 gap tables all kickable with actual child margins; with uniform margin 1/(N(N−1)) 11,838/12,737 locked. Not counted as coverage (guardrail data).
