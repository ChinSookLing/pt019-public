# Hesper verify — A00 M6 SOLO R20 (2026-12-17 +08)
- ZIP sha256 84057e34f7d64d35ae7cd3529642eff894b8aea9c3592191ce733c64ab4a6f99; SHA256SUMS 31/31 OK.
- replay.sh ×2 on CPython 3.12.16: run20/check20/audit20/family20/spectrum20 + records20.json identical both runs (~30 s each).
- Independent chk20.py (Fraction, no A00 code): §1 three rows (4/7, 5/14, 1183/2048) safe & parent intervals match; 49·70²=240100, sample d≥240100 OK; §6.1 even family 84 cases (N=6..16) template spectrum empty to d≤4N, t=1/(2u) safe; N=4 variant OK; §6.2 2/15 residues 10,4,10,3, 51/100 safe, both templates empty d≤200; §3.1 {3},{9}.
- Not re-derived: §3.2 coprime-count bound 7√d, §4 block-shrinking termination, §5 LLL descent bounds. Lean Arithmetic20 not compiled.
- Status: IDEA/TEST; no Q (Astra). Non-author review pending.
