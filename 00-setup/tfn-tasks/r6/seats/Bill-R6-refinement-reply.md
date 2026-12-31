Bill R6 refinement reply (2026-12-23 ~16:30 via Puck/Tuzi; verbatim in Tuzi chat). Zip /tmp/pt019-t5-r6-bill.zip NOT retrievable.
- Layout table proved (input [0,n-1), U [n,2n-1), X/W/J/T/G, node frames base+k*size, size=n^2+4, stack, parent).
- MemSep literal GAP: pc34 writes input (abs), pc76/100 write U (root init). Corrected memSep for other 46 stores proved BUT via native_decide (Lean.ofReduceBool) — violates project rule; must redo with decide/kernel.
- IdxAt index bounds GAP; Reach/NodeINV skeleton, 17 pres_* sorry; exits pc180/1128 sorry (IDEA); FailureSound GAP.
- R40 not in NodeINV (pc116, pc567 jump to 1231 bypassing pc773).
