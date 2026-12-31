"""PT019-Q130 (Hesper) e0force130.py -- interface test of the dispatch7 d = 0 branch: for dim-0 inputs (all E7-false, so
unreachable on the domain), E7 / not-(d) are FORCED true in memory to drive the branch; it must raise E0Violation (never pass).
Forced runs only: says nothing about the domain (E0(7) itself is Q048-A00 sec. 3)."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl7chain_v3'))
import dispatch7 as DP, g7
U = [eval(l.split('\t')[2]) for l in open(sys.argv[1]).read().splitlines()[1:] if l.split('\t')[3].startswith('DomainError7')]
DP.g7.entry = lambda u: True; DP.g7.d_fails_all = lambda u: True
res = {}
for u in U:
    try: DP.dispatch7(u); k = 'passed (BAD)'
    except DP.E0Violation: k = 'E0Violation'
    except Exception as e: k = 'EXC:' + type(e).__name__
    res[k] = res.get(k, 0) + 1
print(json.dumps(dict(inputs=len(U), outcome=res)))
