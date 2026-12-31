# Hesper verify — A00 M6 SOLO R22 (2026-12-17 +08)
- ZIP sha256 25c98e33837b2343e72d3ea967c8a0e6a589c60f2dcdcedc7381dbe48381f018; SHA256SUMS 17/17 OK.
- replay.sh ×2 (CPython 3.12.16): audit22/cases22/auditlift22/check22 txt + cases22.json/family22.json identical both runs.
- Independent chk22.py: four R21 failure rows earliest match (11/170, 31/636, 8/133, 11/280); six-runner big example t'=222568459/445136874 safe, residues match A00 list exactly (last = 63590982 equality); §4.2 family N=8,9 (Hesper reading K·2^{3+i}+parity) sorted speeds alternate parity and a safe time ≤3/4 exists.
- Not re-derived: §1 completeness chain, §2.1–2.2 floor-sum segmentation, §2.3 representation guarantee, §3 count formula & DP, §4 bound, §4.2 vote lower bound. Lean Arithmetic22 not compiled.
- Status IDEA/TEST; no Q. Round 4 of R19–R23.
