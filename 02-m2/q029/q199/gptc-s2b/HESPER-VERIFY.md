# Hesper verify Q199-GPT-C-S2B (2026-12-11 07:55 +08)
- ZIP sha 95c17aa53279bf10f20faf6093278b00ed7d61a2d7789e98b7a4409125d17c8d matches GPT-C; internal SHA256SUMS all OK.
- recalc.py on CPython 3.12.16 ×2 byte-identical; vs GPT-C 3.13.5 only diff = interpreter version string in literal_bytecode.tsv row 56.
- 55 sites = cl7bind 31 + g2cl7 24; remaining 173 = g2cl7 77, threefcl7 55, d4cl7 41.
- Non-author cross-check by DeepSeek Q205-A05 on cl7bind 31: 23 agree; 8 differ only between conditional classes (34 OLD↔EDGE floor call; 39/40/43/59/78/83 OLD↔RESERVE control compares; 97 EDGE↔OLD nrm call). No NEW, no number change. → for GPT ruling.
