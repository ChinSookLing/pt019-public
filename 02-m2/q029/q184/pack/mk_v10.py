"""PT019-Q178 (Hesper, A03, interim chair): build chain6_v10.py from chain6_v9.py (38cfa06a...) by exact asserted replacements.
Only change (D1): the diagnostic pairwise reduction reduced_relations (never on the result path since Q101) runs only when
env PT019_DIAG_PW=1; default off, so its rounds (Q173 CP04 GAP: T_red exponential envelope) are not on the priced path.
usage: python3 -I mk_v10.py V9PATH V10PATH"""
import sys, hashlib
V9_SHA = '38cfa06a242e58c1460ebd4d83d3226fe835fe02181b72a74093d92c5ff38a18'
src = open(sys.argv[1], 'rb').read(); assert hashlib.sha256(src).hexdigest() == V9_SHA
s = src.decode('utf-8')
assert s.startswith('"""PT019-Q170 (Opus, A02) chain6_v9.py')
s = ('"""PT019-Q178 (Hesper, A03) chain6_v10.py = Q170 chain6_v9.py (38cfa06a...) with one change (D1): the diagnostic\n'
     'reduced_relations comparison runs only under env PT019_DIAG_PW=1 (default off); result path unchanged.\n'
     '--- Q170 docstring follows ---\n' + s[3:])
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60]); s = s.replace(old, new)
rep("""        P = reduced_relations(x)                               # diagnostic comparison only (Q095 basis)
        BASIS['pw_same_b1'] += int(P[0] == R[0] or [-c for c in P[0]] == R[0]); BASIS['pw_same_basis'] += int(P == R)
""", """        if os.environ.get('PT019_DIAG_PW') == '1':              # Q178 (D1): diagnostic only, off the priced path by default
            P = reduced_relations(x)                           # diagnostic comparison only (Q095 basis)
            BASIS['pw_same_b1'] += int(P[0] == R[0] or [-c for c in P[0]] == R[0]); BASIS['pw_same_basis'] += int(P == R)
""")
open(sys.argv[2], 'w', encoding='utf-8').write(s)
