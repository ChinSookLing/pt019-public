A03 hand count of Meter.scanner (FuelH.lean, 17 instructions; same as terminal17.py P):
init  pc0 const 2 1; pc1 const 3 0; pc2 load 4 3 (R4=Mem[0]); pc3 jlt 3 4 5 (0<R4 → 5); pc4 sub 4 3 4 (negate)  → ≤5 steps
row   pc5 jlt 3 1 9 (0<j → 9); pc9 sub 1 1 2 (j−=1); pc10 load 5 1; pc11 jlt 3 5 13; [pc12 sub 5 3 5 negate];
      pc13 jlt 5 4 15 (x<min → 15); pc14 jmp 5  |  pc15 add 4 3 5 (min:=x); pc16 jmp 5   → ≤8 steps per row
      j runs len..1, i.e. rows N−2..0 (row 0 = first row revisited; its cost is inside 8(N−1))
finish pc5 jlt 3 1 9 falls through at j=0; pc6 mul 1 0 4 (R1=N·min); pc7 const 0 1; pc8 halt → 4 steps
total ≤ 5 + 8(N−1) + 4 = 8N+1. Matches GLM item 4 (GLM lacked the tuple: A03 card said it was attached; it was not — card error, A03).
