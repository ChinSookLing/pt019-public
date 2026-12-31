# PT019-Q172 Hesper verification of Opus A02 (2026-12-10 07:51 +08)
- 9/9 Opus files SHA match (a02/SHA256SUMS).
- mk_umn_v2.py run twice by Hesper on frozen umn.py e1e0daeb... -> umn_v2.py 60cd0040... both times; diff body = umn_v2.diff.
- S family x=2^k: k=52/53/61/200 frozen AssertionError (L23), v2 returns ((-3,...),[2,-1,1]); k=1100 frozen OverflowError, v2 OK; k=40 identical.
- Real cl7load swap replay: RUN170 seven commands, chain6_v9 unchanged, umn.construct rebound to umn_v2.construct: all rc=0, OUT.sha256 byte-identical to Q170 v9 baseline.
- Status: umn_v2 = TEST (Hesper verified). S reachability OPEN (conditional on SRM kappa<=3, OPEN). Frozen L14 family local TEST. CL7 not covered. PROOF only by A00.
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
