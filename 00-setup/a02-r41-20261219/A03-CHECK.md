# A03 check — A02 R41 23:50
sha 92e1bfa4...; SUMS 8/8; replay x2 identical.
Lean v13 as delivered: rc=1, one error line 1982 (neonA_int last split_ifs branch: deterministic heartbeat timeout 200000).
A03 one-line fix v13a: insert `set_option maxHeartbeats 4000000 in` before the neonA_int docstring (no proof change). v13a rc=0, 0 errors, only inherited linter warnings, no sorry.
