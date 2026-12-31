# A03 check — A00 Time Forge quadrants (IDEA/TEST), 2026-12-19 09:50
- zip sha ffd87b73952dccd4b2c5c49718e014976c511978ceaa75d008700f8374ef8901; SHA256SUMS 23/23 OK.
- replay.sh x2 (incl. node test-js.cjs): both "TEST 602 + 924 + 5 matched", cmp identical; ~3.6 s.
- A03 exact check: all 6552 emitted times in points.json (1531 rows) satisfy 0<a<D and N*min(r,D-r)>=D. 0 bad.
- A03 recount: A rows with all three X rules empty = 3 (1 rescued by Y -> II=1, III=2); B = 74, all contain 7, all hit by R23 prefix (output 4), all category 'entry'. Matches counts.out.
- Status: IDEA/TEST only; no new formula; prefix has known miss family (R23 §5). Not a ruling.
