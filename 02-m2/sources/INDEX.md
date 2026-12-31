# PT-019 · Opus M2 request — source files (m2-sources)

Collected 2026-12-07 ~19:05 +08 by Hesper from the local clone /workspace/work/pt008-archive (read-only; nothing modified).
Branch for all archive items: `snapshot/r003a` (tip `fab12b2932beb7487f1b1fd922899bdbcf007121`). "Commit" = last commit touching that path on snapshot/r003a.
sha256 of every copied file is in `SHA256SUMS` (same directory). Archive paths below are relative to the repo root.

## 1. tfn_sr.py v1.1 (TF-N FSR script: k_sharp(N), r_N) — FOUND
| file | original path | commit | sha256 |
|---|---|---|---|
| tfn_sr.py | `TF/R003a/rounds/MISC/PT008-TF-S88-FSR-OPUS-v1.1.zip` → `PT008-TF-S88-FSR-OPUS-v1.1/code/tfn_sr.py` | 616a1be4edcad140ef80272548a8eca676ff5d67 (2026-12-05, "S88 Opus FSR v1.1 … Hesper rerun: SHA OK") | 548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2 |
| fsr_table_v11.txt | same zip → `out/fsr_table_v11.txt` | same | dcafd874cbfbef15b4569e060e338b7052fb1024c7f2e8a68072f16a7f19f8db |

What it is: Opus S88 Lemma FSR(N,k) script v1.1 (constants, readout, tests). Byte-identical copies (same sha) also exist in /workspace/work/pt008 (e.g. r003a/b1_probe/opus_b1-1/x/PT008-TFN-B1-1-PROBE-CRITERION/tfn_sr_v11.py, r003a/tfn_bounded/s91_opus/chain/…/code/tfn_sr.py, and ~10 `tfn_sr_copy.py`).

Values (computed by running the script's own functions, Python Fraction, exact):
- r_N := r_bound(N) = s_bound(N)^2, s_bound(N) = min(1, x − x³/6 + x⁵/120) with x = (355/113)/N (rational upper bound of sin(π/N)).
- k_sharp(N) = least k ≥ 1 with (C(2k,k)/4^k)^(N−2) > r_N^k.
- **k_sharp(6) = 4**
- **s_6 = 1719220579655495 / 3438426229016832** (≈ 0.50000217109415)
- **r_6 = 2955719401510976228292883695025 / 11822774932390911621573339316224** (≈ 0.2500021710988659691920599418473355505745); table prints 0.250002.
- Check at k=4, N=6: (C(8,4)/4^4)^4 = (70/256)^4 ≈ 0.00559026 > r_6^4 ≈ 0.00390639 (fsr_table_v11.txt row N=6).

## 2. LR2-SQ signed text + chair ruling 19 — FOUND
| file | original path | commit | sha256 | what |
|---|---|---|---|---|
| PT008-TFN-S91-LR3C-WIRING-OPUS-v1.1.md | `TF/R003a/rounds/MISC/PT008-TFN-S91-LR3C-WIRING-OPUS-v1.1.md` (identical to the .md inside `PT008-TFN-S91-LR3C-WIRING-v1.1.zip`) | 5f1bf393bdc053d190ac64c5e949c2f1aa1b649c | b1f313e44522cbfd3bc78fc404084556bf420bdce5083bc8389adda981a4e791 | Opus S91 LR3C-WIRING v1.1, the M1 补件; **§2 = Lemma LR2-SQ (rank-2 box lemma)**. This is the text the chair signed in ruling 20. There is no separate standalone "LR2-SQ lemma" file in the archive; §2 of this doc is it. |
| GPT-2230-RULING-19.md | `TF/R003a/rounds/MISC/GPT-2230-RULING-19.md` | 7fba9d7571f25bac87a6aca4910394983e0b95bb | f63d37ec0feb3a39c2bfb5a4864caa4d8f412899436f80e25fc4115ac71c7da8 | Chair ruling 19 (2026-12-05 22:30 +08), verbatim transcription: LR2-SQ PROOF (+ sgn(0)=0, p=0 note), 450-family wiring PROOF limited to frozen list once Opus does M1. |
| GPT-2240-RULING-20.md | `TF/R003a/rounds/MISC/GPT-2240-RULING-20.md` | f39737d91fb42e008ec4f8968278f6b9bffedf8e | 02cc71daff1cff239079d5e8bb1e4e0f500b21bb86eeb8987e56a3172e2efd34 | Chair signature (22:40) of S91 LR3C-WIRING v1.1: "裁定 19 的 M1 补件通过" — the actual signing act. |
| PT008-S91-LR2SQ-KIMI-REVIEW-REPLY-2227.md | `TF/R003a/rounds/MISC/PT008-S91-LR2SQ-KIMI-REVIEW-REPLY-2227.md` | 6b69d7c (short) | f5c626bd915d455b8f36c98a6791f24be922e3bfb6acf257f7b4cbfd6e2f28fc | Kimi independent review of LR2-SQ: PASS (must-fix: distinct-speed membership + 852 duplicate records). |

## 3. B1-14 v1.3 — FOUND
| file | original path | commit | sha256 | what |
|---|---|---|---|---|
| PT008-TFN-B1-14-v13.md | `TF/R003a/rounds/MISC/PT008-TFN-B1-14-v13.md` | 3a886580ebf56ee064d5fc5334d02f722650f8a6 (2026-12-06) | 209a71992129e3f9de63aad86a79177fde52af3ae6caab39b330f399e8047164 | Neon B1-14 final v1.3 (rank-2 exact strip classification, positive margin → LR2-SQ; §1.1–1.5 PROOF per ruling 31, §1.6 height bound per ruling 46). |
| b14_rank2_boundary_v12.py | `TF/R003a/rounds/MISC/b14_rank2_boundary_v12.py` | 551bbe07e214de9b3158c2540bdcc1b4e9648c76 | 45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53 | Companion script named in v1.3 header; sha matches the header's stated 45e0ceb3…. |

## 4. Ruling 54 — FOUND
| file | original path | commit | sha256 | what |
|---|---|---|---|---|
| RULING54-CONJPATH-1202.md | `TF/R003a/rounds/MISC/RULING54-CONJPATH-1202.md` (same bytes as /workspace/work/pt008/chair1206/RULING54-CONJPATH-1202.md) | cfe92d391a5d625aa7236ec89517cf4ba155a521 | ca8c3a1bf1fc43b233b3ebdcb8d5e4b214b34747bcc707e49d86e7ef966b3dbb | Chair reply 2026-12-06 11:59, verbatim. Contains "LR2-SQ 的几何直出一并扩签至任意已有认证安全方块的秩二族" (extended LR2-SQ: rank-2 families with a certified safe box, condition 2ρ‖x‖₁>1; equality layer stays in finite residue). Note: the text itself never prints the number "54"; the label comes from the filename and from OPUS-RESIDUAL-BEYOND-U32-1212.md ("秩 2 B1-14 v1.3／LR2-SQ 扩签（裁定 54）"). The literal phrase "first piece" (首件) does not appear; the extended-LR2-SQ clause is the matching content. |

## 5. U32 bounded check (N=6/7) — FOUND (it is a TEST-labelled bounded existence check, not a PROOF certificate)
Files in `u32/` (archive dir `TF/R003a/TFN/BOUNDED_N8_U24/` and `TF/R003a/TFN/S90_XIAOJI_U32_TREE/`):
| file | original path | commit | sha256 |
|---|---|---|---|
| u32/U32-README.md | `TF/R003a/TFN/BOUNDED_N8_U24/U32/README.md` | ab4b77854cf1c35eb3408168cd9da2722c8f81c2 | 92780a75…7f17 |
| u32/U32-SHA256SUMS | `…/U32/SHA256SUMS` | ab4b778 | c20436f5…eb27 |
| u32/U32-classify_U32_N3-7.out | `…/U32/classify_U32_N3-7.out` | ab4b778 | caa0cf6c…6a9e |
| u32/U32-records_U32_N3-7.txt.gz | `…/U32/records_U32_N3-7.txt.gz` (per-input witness records, 4.2 MB) | ab4b778 | 60d4b6df…77ab |
| u32/classify.c | `TF/R003a/TFN/BOUNDED_N8_U24/classify.c` | 576afd1 (short) | f000a977…6eef |
| u32/oracle.c, u32/oracle_U32.out | `TF/R003a/TFN/BOUNDED_N8_U24/oracle.c`, `oracle_U32.out` | 576afd1 | 33af9145…, 129e5c82… |
| u32/BOUNDED_N8_U24-SHA256SUMS | `TF/R003a/TFN/BOUNDED_N8_U24/SHA256SUMS` | — | 2bcd1aeb… |
| u32/S90-XIAOJI-{RUN.md,counts.txt,misses.txt,tree_u32.cpp,HESPER_CHECK.log,SHA256SUMS.txt} | `TF/R003a/TFN/S90_XIAOJI_U32_TREE/` | f2bae07388511bf2fd6211aa54991fb8de3d979d | see SHA256SUMS |
Not copied (large, N=8 only): `…/U32/records_U32_N8-8.txt.gz` (11.9 MB) and its `N8_split/` parts; `classify_U32_N8.out`.

Actual covered range (from classify.c code + counts):
- Input set: **all strictly increasing integer speed tuples 1 ≤ u_1 < … < u_{N−1} ≤ 32**, N = 3..8 (N counts the resting runner; N−1 moving speeds). Distinct speeds only. **Not restricted to primitive**: non-primitive tuples (gcd>1) are included and classified; gcd=1 is only counted.
- N=6: inputs 201,376 = C(32,5); gcd1 196,751; FSR-handled 775 (strict_fail 0); short 200,601, all hit by S41 pair oracle (closed witness N·min ≥ d at some d = u_i+u_j); miss 0.
- N=7: inputs 906,192 = C(32,6); gcd1 897,973; FSR 1,008; short 905,184 all hit; miss 0.
- k used = k_sharp(N) (5,4,4,4,4,5 for N=3..8), routing as tfn_sr.py v1.1.
- oracle_U32.out: closed witness for every input, N=3..8, total 4,514,840, miss 0.
- 小吉 S90 tree (tree_u32.cpp) covers only the new shell u_max ∈ [25,32] (N=6: 158,872 = C(32,5)−C(24,5); N=7: 771,596), 74 tree misses (N=6: 1, N=7: 26, N=8: 47), all later given closed witnesses by Hesper check / S91 Neon.
- Status/version: README "U32 bounded check (Hesper, classify2 sha 6639ac43…, classify.c sha eaa15e86…) — TEST"; chair 24d640d: seal as bounded existence check after 小吉 check. Ruling 54 keeps "U32 … 按各自范围留作 TEST".
- **Discrepancy to flag**: README names classify.c sha `eaa15e86…`, but the archived classify.c hashes to `f000a977…` (also listed in BOUNDED_N8_U24/SHA256SUMS, which is the U24 run). The exact binary/source sha used for the U32 run ("classify2" 6639ac43…) is not in the archive — NOT FOUND.

## 6. Opus B1-1 probe criterion — FOUND
| file | original path | sha256 | what |
|---|---|---|---|
| PT008-TFN-B1-1-PROBE-CRITERION-OPUS.md | /workspace/projects/a620fb57-25d5-4df2-8290-ec9cfce7aeb5/work/sources-q001/PT008-TFN-B1-1-PROBE-CRITERION-OPUS.md (identical to archive `TF/R003a/rounds/MISC/…`, commit 8aa99ebda24c25cc023ad1dff6d66c7ca1a1aac9) | 30d02a5d1c769fed588b9217872e3cf81f27a7cd54022a4d9b2b4e5f09d1f2f3 | Opus B1-1 probe criterion card. |

## NOT FOUND
- A standalone signed "LR2-SQ lemma" file separate from LR3C-WIRING v1.1 §2 (none exists in any branch).
- The literal words "first piece" in ruling 54.
- The U32 run's classify source/binary with sha eaa15e86… / 6639ac43… (only the U24-era classify.c, sha f000a977…, is archived).
