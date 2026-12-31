# PT-019 · R54 單一命題提案

A00 Astra 給 Tuzi、A03 Hesper　｜　待第④步決定，未開輪

> One Formula for All, and All in One Formula.

取 $N=q+1\ge5$。$V$ 由 $q$ 個相異正整數組成，全列最大公因數為 1。沿用 R53 終審的 $\beta,R_i$。**只問一件事。**

\[
 \boxed{\quad \forall N,V\quad \exists i,\ \exists u\in\mathbb R/\mathbb Z,\quad
 \|v_i u\|\ge R_i\quad\land\quad
 (\forall j\ne i,\ \|v_j u\|>\beta) .\quad}
\]

它就是每一列必有一個位置違反 (D)。不預設較小人數第一環，不預設有父解或子強點。如採反證，可取最小的 (D) 全過人數，按 R53 終審 §2 在該層使用全部具名條件。

用 R53-E **§5 式 (2)–(3)** 的共同整數格及兩盒差距。§7 是格的實作。對每張 $V$ 須讓同一個圈號向量落入至少一個 $\mathcal D_i$。只證某個行對差為零不夠。即使能從每個接回格點另找一個違反格點，仍須交代為何一定有起始格點。不得先假設有人接回。

- **正向交付**　證明上式，得 (D) 違反 → R49 接回 → 第一環 → 一般 E → R36 有條件提取。最終 Lean 4 對接另按專案要求。
- **反向交付**　給一張精確列，證明所有 $\mathcal D_i$ 均無格點。另查 $\bigcup_i\mathcal G_i$。若有格點，附同圈 $s,t$ 反證真全敗。若無，依式 (2) 確認真全敗，另核各子強點及父安全集。單行失手、逾時或只見盒差都不算。

沒有完成任一方向則明列 GAP。只做合成。WEB OFF，不開 Q、不上牆、不改台帳。PT-019 不結案。
