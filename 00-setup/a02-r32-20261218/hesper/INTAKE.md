# A03 intake · PT019-R32-A02 (Opus) 2026-12-18 12:20 +08
- zip sha256 c8af6c58bead42c014a2937d5088a32a374c8901f700773ad47d0cdae1569fe4; SUMS 20/20
- lib/ files byte-identical to A00 R31 mid-ruling audit/ + forge31.py; certificates.jsonl identical
- replay.sh ×2: rc=0, "PT019-R32-A02 replay OK", identical
- Lean: TFN_R32_v5.lean sha 220b6fdb8a313b4d6c92839c9d5dd308d243955932269de22fc9773ef7a0c094, Lean 4.16.0, `lake env lean PT019/TFN_R32_v5.lean` rc=0, no output (330 s); six narrow imports
- Cross-check: Opus c26.run on Astra's R32-E counterexample V=(55,310,250,80,19,534,41) returns MISS; plan_profile = joint no-cell + three split122 — agrees with A00 §1 (Opus sweep domain X⊂{1..10} too small to see it).
