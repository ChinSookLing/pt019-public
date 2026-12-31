# A03 intake · PT019-R31-A02 (2026-12-17 23:10 +08)
- zip sha256 57435a9ea71d81b8582a88bb8c8b05986f776bea226991dcea005da2b45b0236
- SHA256SUMS 5/5 OK
- `python3 -I r31.py` ×2: rc=0, identical, = shipped r31.out (35 lines)
- Lean: Lean 4.16.0 (aarch64), `lake env lean PT019/TFN_R31_v4.lean` rc=0, no output; file sha 47847a668ec1c4d1e0ace69744775cfb39086c571165c5ac29550591a358d591; sorry/axiom only in comments
- Hesper exact checks (hesper/r31_a02_check.py): G3a example t=4/30 PASS (k=0 1/30 fails), child 1/3 at N_c=6 PASS; C14c rows 1–2 t*=1171/5000 PASS; CE1/CE2 t=13/60 PASS; R30-E (12,96,138,150,35,133,139) t=1/42 PASS
- Status: all TEST/IDEA; PROOF only by A00.
